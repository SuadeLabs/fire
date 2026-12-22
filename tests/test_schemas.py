import json
import os
import re
from string import digits

import pytest
from jsonschema import Draft7Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry
from referencing.jsonschema import DRAFT7

from . import (
    ALLOWED_PROPERTY_CHARS,
    DOC_NAMES,
    EXAMPLES_DIR,
    EXAMPLE_FILES,
    EXTENSION_SCHEMAS_DIR,
    SCHEMAS_DIR,
    SCHEMA_FILES,
    SCHEMA_URL,
    SCHEMA_NAMES,
    check_schema_fields,
    fire_load,
    fire_stats,
    load_jsons,
    local_registry,
    schema_enum_registry,
    schema_properties,
)


class TestSchemas:
    def test_schemas_and_docs_found(self):
        assert SCHEMA_NAMES
        assert DOC_NAMES

    def test_jsons_are_valid(self):
        load_jsons(SCHEMA_FILES, SCHEMAS_DIR)
        load_jsons(EXAMPLE_FILES, EXAMPLES_DIR)

    @pytest.mark.parametrize("schema", SCHEMA_FILES)
    def test_enum_registry(self, schema):
        enums = schema_enum_registry(schema)
        if schema in (
            "batch.json",
            "example.json",
            "guarantor.json",
            "issuer.json",
            "risk_rating.json",
        ):
            assert not enums
        else:
            assert enums

    @pytest.mark.parametrize("schema", SCHEMA_FILES)
    def test_enums(self, schema):
        """
        Enums should be snake_case (mostly)
        Enums should be less than 24 characters
        """

        def snake_error(schema, enum, value):
            return "{} > {} > {} isn't snake_case!".format(schema, enum, value)

        def len_error(schema, enum, value, length):
            return "{} > {} > {} longer than 22 chars! ({})".format(
                schema, enum, value, length
            )

        exceptions = [
            "country_code",  # ISO 3166
            "currency_code",  # ISO 4217
            "base_currency_code",  # ISO 4217
            "quote_currency_code",  # ISO 4217
            "underlying_index_tenor",  # day convention
            "base_rate",  # Bloomberg tickers,
            "nace_code",  # Nace code format: A.01.10
            "legal_form",  # Nace code format: A.01.10
        ]
        legacy_long_names = [
            "independent_collateral_amount",
            "interest_repayment_frequency",
            "buy_to_let_house_purchase",
            "buy_to_let_further_advance",
            "cancelled_payout_agreed",
            "firm_operating_expenses",
            # DO NOT ADD TO THIS LIST, FIX YOUR ENUM INSTEAD
        ]

        snake_pattern = re.compile("[a-z][a-z0-9]*(_[a-z0-9]*)*")
        enums = schema_enum_registry(schema)
        for enum, values in enums.items():
            match = re.match(snake_pattern, enum)
            assert match is not None, snake_error(schema, enum, "")
            assert 0 == match.start(), snake_error(schema, enum, "")
            assert len(enum) == match.end(), snake_error(schema, enum, "")

            if enum not in legacy_long_names:
                assert len(enum) <= 22, len_error(
                    schema, enum, "", len(enum)
                )  # noqa: E501

            if enum in exceptions:
                continue
            for v in values:
                match = re.match(snake_pattern, v)
                assert match is not None, snake_error(schema, enum, v)
                assert 0 == match.start(), snake_error(schema, enum, v)
                assert len(v) == match.end(), snake_error(schema, enum, v)

                if v not in legacy_long_names:
                    assert len(v) <= 22, len_error(schema, enum, v, len(v))

    @pytest.mark.parametrize("schema_name", SCHEMA_FILES)
    def test_schema_properties_are_alphabetical(self, schema_name):
        """
        JSON may not care about order, but we do. For the schemas to be
        human readable, it helps when properties are in alphabetical order.

        We ignore inheritance, because we just care about how each individual schema "looks"
        """
        properties = list(schema_properties(schema_name, with_inheritance=False))

        if "id" in properties:
            assert properties.pop(0) == "id"
            assert properties.pop(0) == "date"

        assert properties == sorted(properties)

        for property in properties:
            assert ALLOWED_PROPERTY_CHARS.issuperset(property)
            assert property
            assert property[0] not in digits + "_"
            assert property[-1] != "_"
            assert "__" not in property

    @pytest.mark.parametrize("schema_name", SCHEMA_FILES)
    def test_schema_enums_are_alphabetical(self, schema_name):
        """
        Oh yeah, Enums, too.

        Except if the order has a mathematical relationship (eg. frequencies)
        """
        exceptions = {
            "underlying_index_tenor",
            "margin_frequency",
            "repayment_frequency",
            "interest_repayment_frequency",
            "moodys_lt",
            "moodys_st",
            "snp_lt",
            "snp_st",
            "fitch_st",
            "fitch_lt",
            "dbrs_lt",
            "dbrs_st",
            "kbra_lt",
            "kbra_st",
        }
        enums = schema_enum_registry(schema_name)
        for enum in enums:
            if enum in exceptions:
                continue
            # print(sorted([str(e) for e in enums[enum]]))
            assert enums[enum] == sorted(enums[enum])

    @pytest.mark.parametrize("schema_name", SCHEMA_FILES)
    def test_required_fields(self, schema_name):
        check_schema_fields(SCHEMAS_DIR, schema_name)


class TestExamples:
    with open(os.path.join(SCHEMAS_DIR, "example.json")) as ff:
        example_schema = json.load(ff)

    registry = Registry().with_resources(
        (SCHEMA_URL + name, DRAFT7.create_resource(fire_load(name)))
        for name in SCHEMA_FILES
    )
    # FORMAT_CHECKER makes "format": "date-time" an actual check (it needs
    # rfc3339-validator installed); without it jsonschema ignores formats.
    validator = Draft7Validator(
        example_schema,
        registry=registry,
        format_checker=Draft7Validator.FORMAT_CHECKER,
    )

    # Fields whose value must equal the `id` of a record of another entity.
    # Curated rather than inferred from the *_id suffix: most *_id fields
    # (deal_id, facility_id, parent_id, ...) don't point at a FIRE record.
    ID_REFERENCES = {
        "customer_id": "customer",
        "loan_id": "loan",
        "guarantor_id": "guarantor",
        "issuer_id": "issuer",
        "security_id": "security",
        "derivative_id": "derivative",
        "underlying_issuer_id": "issuer",
        "underlying_security_id": "security",
        "underlying_derivative_id": "derivative",
        "mna_id": "agreement",
        "csa_id": "agreement",
    }
    ID_LIST_REFERENCES = {
        "account_ids": "account",
        "loan_ids": "loan",
        "security_ids": "security",
        "derivative_ids": "derivative",
        "joint_customer_ids": "customer",
    }

    @staticmethod
    def unknown_fields(example):
        """(entity, index, field) for every top-level record field that isn't
        defined by the entity's schema (including inherited and extension fields).
        FIRE schemas allow additional properties, so validation alone misses these.
        """
        found = []
        for entity, records in example["data"].items():
            known = set(schema_properties(f"{entity}.json"))
            # Not every entity has a jurisdiction extension; a missing file
            # just means there are no extension fields to allow.
            if os.path.exists(os.path.join(EXTENSION_SCHEMAS_DIR, f"{entity}.json")):
                extension = fire_load(
                    f"{entity}.json", schemas_dir=EXTENSION_SCHEMAS_DIR
                )
                known |= set(extension.get("properties", {}))
            for index, record in enumerate(records):
                found += [(entity, index, f) for f in sorted(set(record) - known)]
        return found

    @classmethod
    def dangling_references(cls, example):
        """(entity, index, field, id) for every reference to an id that no
        record of the expected entity in the same example has.

        Linear in the number of records: ids are indexed once into sets, then
        each record is checked against a fixed, small set of reference fields.
        """
        ids = {
            entity: {record["id"] for record in records if "id" in record}
            for entity, records in example["data"].items()
        }
        found = []
        for entity, records in example["data"].items():
            for index, record in enumerate(records):
                for field, target in cls.ID_REFERENCES.items():
                    if field in record and record[field] not in ids.get(target, ()):
                        found.append((entity, index, field, record[field]))
                for field, target in cls.ID_LIST_REFERENCES.items():
                    known = ids.get(target, ())
                    found += [
                        (entity, index, field, value)
                        for value in record.get(field, [])
                        if value not in known
                    ]
        return found

    @pytest.mark.parametrize("example_name", EXAMPLE_FILES)
    def test_validating_all_examples(self, example_name):
        """
        Examples should match the example schema found in /schemas/example.json,
        with every record valid against the local FIRE schemas
        """
        with open(os.path.join(EXAMPLES_DIR, example_name)) as ff:
            ex = json.load(ff)

        self.validator.validate(instance=ex)

    @pytest.mark.parametrize("example_name", EXAMPLE_FILES)
    def test_examples_use_only_defined_fields(self, example_name):
        with open(os.path.join(EXAMPLES_DIR, example_name)) as ff:
            ex = json.load(ff)

        assert self.unknown_fields(ex) == []

    @pytest.mark.parametrize("example_name", EXAMPLE_FILES)
    def test_example_references_resolve(self, example_name):
        """
        Every customer_id, issuer_id, security_id, ... in an example should
        point at a record that the same example defines.
        """
        with open(os.path.join(EXAMPLES_DIR, example_name)) as ff:
            ex = json.load(ff)

        assert self.dangling_references(ex) == []

    @pytest.mark.parametrize("example_name", EXAMPLE_FILES)
    def test_ex_titles_match_filenames(self, example_name):
        with open(os.path.join(EXAMPLES_DIR, example_name)) as ff:
            ex = json.load(ff)

        assert ex["title"] + ".json" == example_name

    def test_ex_titles_are_unique(self):
        titles = set()
        for example_name in EXAMPLE_FILES:
            with open(os.path.join(EXAMPLES_DIR, example_name)) as ff:
                ex = json.load(ff)

            assert ex["title"] not in titles

            titles.add(ex["title"])

    def test_readme_includes_match_examples(self):
        with open(os.path.join(EXAMPLES_DIR, "README.md")) as ff:
            readme = ff.read()

        included = re.findall(r"\{\{#include\s+([^\s:}]+)", readme)
        assert sorted(included) == sorted(EXAMPLE_FILES)

    def test_bad_examples(self):
        """
        Examples can be bad in lots of ways, here we test the most
        common cases...

        Feel free to add more.
        """
        no_data = {"title": "check", "comment": "check"}
        with pytest.raises(ValidationError):
            self.validator.validate(no_data)

        empty_data = {"title": "check", "comment": "check", "data": {}}
        with pytest.raises(ValidationError):
            self.validator.validate(empty_data)

        no_title = {
            "description": "check",
            "comment": "check",
            "data": {"account": [{"id": "123", "date": "2020-02-02T00:00:00Z"}]},
        }
        with pytest.raises(ValidationError):
            self.validator.validate(no_title)

        bad_data_type = {
            "title": "check",
            "comment": "check",
            "data": {"blah": [{"id": "123", "date": "2020-02-02T00:00:00Z"}]},
        }
        with pytest.raises(ValidationError):
            self.validator.validate(bad_data_type)

        bad_nested_data = {
            "title": "check",
            "comment": "check",
            "data": {"account": [{"id": 123, "date": "2020-02-02T00:00:00Z"}]},
        }
        with pytest.raises(ValidationError):
            self.validator.validate(bad_nested_data)

        bad_nested_enum_value = {
            "title": "check",
            "comment": "check",
            "data": {
                "account": [
                    {"id": "123", "date": "2020-02-02T00:00:00Z", "type": "coorent"}
                ]
            },
        }
        with pytest.raises(ValidationError):
            self.validator.validate(bad_nested_enum_value)

        nested_null_value = {
            "title": "check",
            "comment": "check",
            "data": {
                "account": [{"id": "123", "date": "2020-02-02T00:00:00Z", "type": None}]
            },
        }
        with pytest.raises(ValidationError):
            self.validator.validate(nested_null_value)

        some_bad_data = {
            "title": "check",
            "comment": "check",
            "data": {
                "account": [
                    {"id": "123", "date": "2020-02-02T00:00:00Z", "type": "current"},
                    {"id": "123", "date": "2020-02-02T00:00:00Z", "type": None},
                ]
            },
        }
        with pytest.raises(ValidationError):
            self.validator.validate(some_bad_data)

        empty_data = {"title": "check", "comment": "check", "data": {"account": []}}
        with pytest.raises(ValidationError):
            self.validator.validate(empty_data)

        for bad_date in ("2020-02-02", "2020-02-02T00:00:00", "2020-02-02 00:00:00"):
            bad_date_format = {
                "title": "check",
                "comment": "check",
                "data": {"account": [{"id": "123", "date": bad_date}]},
            }
            with pytest.raises(ValidationError, match="date-time"):
                self.validator.validate(bad_date_format)

    def test_unknown_fields_are_found(self):
        ex = {
            "data": {
                "customer": [{"id": "C1", "date": "2020-02-02T00:00:00Z"}],
                "loan": [
                    {"id": "L1", "date": "2020-02-02T00:00:00Z", "balanse": 1},
                ],
            }
        }
        # customer.id is inherited from entity.json via allOf, so isn't unknown.
        assert self.unknown_fields(ex) == [("loan", 0, "balanse")]

    def test_dangling_references_are_found(self):
        ex = {
            "data": {
                "customer": [{"id": "C1", "date": "2020-02-02T00:00:00Z"}],
                "agreement": [{"id": "A1", "date": "2020-02-02T00:00:00Z"}],
                "loan": [
                    {
                        "id": "L1",
                        "date": "2020-02-02T00:00:00Z",
                        "customer_id": "C1",
                        "mna_id": "A1",
                        "joint_customer_ids": ["C1", "C3"],
                    },
                    {
                        "id": "L2",
                        "date": "2020-02-02T00:00:00Z",
                        "customer_id": "C2",
                        "csa_id": "A2",
                    },
                ],
                "collateral": [
                    {
                        "id": "COL1",
                        "date": "2020-02-02T00:00:00Z",
                        "loan_ids": ["L1", "L3"],
                        "security_ids": ["S1"],
                    }
                ],
            }
        }
        assert self.dangling_references(ex) == [
            ("loan", 0, "joint_customer_ids", "C3"),
            ("loan", 1, "customer_id", "C2"),
            ("loan", 1, "csa_id", "A2"),
            ("collateral", 0, "loan_ids", "L3"),
            ("collateral", 0, "security_ids", "S1"),
        ]


class TestCurveSchema:
    with open(os.path.join(SCHEMAS_DIR, "curve.json")) as ff:
        curve_schema = json.load(ff)

    validator = Draft7Validator(curve_schema, registry=local_registry())

    def test_valid_risk_rating_curve(self):
        """Test a valid risk rating curve with string values"""
        valid_risk_rating_curve = {
            "id": "risk_curve_1",
            "date": "2024-03-20T00:00:00Z",
            "type": "risk_rating",
            "values": [
                {"reference": "1m", "value": "AAA"},
                {"reference": "3m", "value": "AA"},
                {"reference": "6m", "value": "A"},
            ],
        }
        self.validator.validate(instance=valid_risk_rating_curve)

    def test_valid_rate_curve(self):
        """Test a valid rate curve with number values"""
        valid_rate_curve = {
            "id": "rate_curve_1",
            "date": "2024-03-20T00:00:00Z",
            "type": "rate",
            "values": [
                {"reference": "1m", "value": 0.01},
                {"reference": "3m", "value": 0.015},
                {"reference": "6m", "value": 0.02},
            ],
        }
        self.validator.validate(instance=valid_rate_curve)

    def test_unknown_curve_type(self):
        # Unknown curve type: numbers are default for backwards compatibility
        unknown_curve = {
            "id": "rate_curve_1",
            "date": "2024-03-20T00:00:00Z",
            "values": [{"reference": "1m", "value": 0.01}],
        }
        self.validator.validate(instance=unknown_curve)

        unknown_curve["values"] = [{"reference": "1m", "value": "AAA"}]
        with pytest.raises(
            ValidationError, match="is not valid under any of the given schemas"
        ):
            self.validator.validate(instance=unknown_curve)

    def test_currency_code_resolves_from_local_schemas(self):
        """currency_code is a $ref into common.json; it must resolve from this
        checkout (via local_registry) and still reject an invalid code."""
        curve = {
            "id": "rate_curve_1",
            "date": "2024-03-20T00:00:00Z",
            "type": "rate",
            "currency_code": "GBP",
            "values": [{"reference": "1m", "value": 0.01}],
        }
        self.validator.validate(instance=curve)

        curve["currency_code"] = "not_a_currency"
        with pytest.raises(ValidationError, match="not_a_currency"):
            self.validator.validate(instance=curve)

    def test_invalid_mixed_value_types(self):
        """Test an invalid curve with mixed string and number values"""
        invalid_mixed_curve = {
            "id": "mixed_curve_1",
            "date": "2024-03-20T00:00:00Z",
            "type": "rate",
            "values": [
                {"reference": "1m", "value": 0.01},
                {"reference": "3m", "value": "AAA"},
                {"reference": "6m", "value": 0.02},
            ],
        }
        with pytest.raises(
            ValidationError, match="is not valid under any of the given schemas"
        ):
            self.validator.validate(instance=invalid_mixed_curve)


class TestRunStats:
    def test_property_count(self):
        stats = fire_stats()
        print(f"\n\n    ======== FIRE STATISTICS =======\n\n{stats}\n\n")
        assert stats
