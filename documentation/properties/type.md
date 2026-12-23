---
layout: property
title: "type"
schemas:  [account, agreement, collateral, customer, derivative, entity, guarantor, issuer, loan_cash_flow, loan_transaction, loan, security, curve]
---

# type

---

# customer, issuer, guarantor, entity

Customer, issuer, guarantor and entity schemas share a lot of common type attributes so they are grouped together here. Also, due to the complexity of this property, the variety of reporting granularity and the larger issue of data quality at firms, the fields are not all mutually exclusive and should be thought of more as a tree rather than unique items:

```bash
├── individual
│   ├── partnership
│   └── natural_person
├── corporate
│   ├── charity
│   │   └── community_charity
│   ├── housing_coop
│   ├── property_spe
│   ├── sme
│   │   └── medium_sme
│   │   └── micro_sme
│   │   └── small_sme
│   │   └── supported_sme
│   └── social_housing_entity
├── financial
│   ├── credit_institution
│   │   ├── dsib
│   │   ├── dsifi
│   │   ├── national_bank
│   │   ├── non_member_bank
│   │   ├── state_member_bank
│   │   ├── merchant_bank
│   │   ├── building_society
│   │   ├── state_owned_bank
│   │   ├── promotional_lender
│   │   │   ├── promo_fed_reserve
│   │   │   └── promo_fed_home_loan
│   ├── investment_firm
│   │   ├── fund
│   │   │   ├── unincorp_inv_fund
│   │   ├── private_fund
│   │   │   ├── hedge_fund
│   │   │   └── private_equity_fund
│   │   ├── mmkt_fund
│   │   └── real_estate_fund
│   ├── pension_fund
│   ├── credit_union
│   │   ├── federal_credit_union
│   │   └── state_credit_union
│   ├── ciu
│   ├── sspe
│   ├── pic
│   ├── insurer
│   ├── financial_holding
│   ├── pmi
│   ├── unregulated_financial
│   └── other_financial
├── ccp
│   ├── ccp_credit_inst
│   ├── qccp
│   │   └── qccp_credit_inst
├── central_bank
├── mdb
├── deposit_broker
├── pse
│   ├── local_authority
│   ├── regional_govt
│   ├── central_govt
│   ├── public_corporation
│   ├── social_security_fund
│   ├── statutory_board
│   └── other_pse
├── sovereign
├── intl_org
├── export_credit_agency
├── unincorporated_biz
└── other
```

### individual

Individual is a UK specific definition which is slightly broader than a natural person and defined in the [FCA Handbook Glossary][fca-indiv] under individual:

> (a) a natural person; or
> (b) a partnership consisting of two or three persons not all of whom are bodies corporate; or
> (c) an unincorporated body of persons which does not consist entirely of bodies corporate and is not a partnership.

### natural_person

Natural person refers to a human being, as you would expect. It is further defined in the [Data Protection Directive][dpd]:

> Article 2(a):
> (a) ... an identifiable person is one who can be identified, directly or indirectly, in particular by reference to an identification number or to one or more factors specific to his physical, physiological, mental, economic, cultural or social identity

### partnership

As defined in the [FCA Handbook](https://www.handbook.fca.org.uk/handbook/glossary/G843.html):

> (in accordance with section 417(1) of the Act (Definitions)) any partnership, including a partnership constituted under the law of a country or territory outside the United Kingdom, but not including a limited liability partnership.

### housing_coop

As defined in Appendix 2: PRA Rulebook: CRR Firms: (CRR) Article 124E

> An association or a cooperative of natural persons that exists with the sole purpose of granting its members the use of a primary residence in the property securing the loans.

### property_spe

As defined in Appendix 2: PRA Rulebook: CRR Firms: (CRR) Article 124E

> An entity created specifically to finance and/or operate immovable property

### sme

The definition of an SME is based on a set of criteria, while in theory it is possible for this to be a dynamic field based on other relevant data provided (employee count, turnover etc.), often times the data is unavailable or not current and hence firm may wish to identify SMEs directly.
In this scenario, an SME type will be assumed to comply with the [EU SME Recommendation][sme], further explained in [What is an SME?][sme-what] broadly as:

| Company category | Staff headcount | Turnover (or) | Balance sheet total |
| ---------------- | --------------- | ------------- | ------------------- |
| Medium-sized     | < 250           | ≤ € 50 m      | ≤ € 43 m            |
| Small            | < 50            | ≤ € 10 m      | ≤ € 10 m            |
| Micro            | < 10            | ≤ € 2 m       | ≤ € 2 m             |

### supported_sme

An SME with special treatment under the capital adequacy rules, invoking a special multiplier for RWAs

### medium_sme

A Medium Sized Enterprise is any entity engaged in an economic activity, irrespective of its
legal form (corporation, partnership, sole trader etc.), which employs fewer than 250
persons and whose annual turnover is greater than €10 million and less than or equal to
€50 million or whose annual balance sheet is greater than €10 million and less than or
equal to €43 million.

### micro_sme

A micro SME is one which does not meet the thresholds to be classified as a small SME.

### small_sme

Small enterprises are those engaged in an economic activity, irrespective of their legal form (corporation, partnership, sole trader etc.), which employs fewer than 50 persons and whose annual turnover or annual balance sheet is less than or equal to €10 million. If there are any instances where border-line cases exist using these definitions of small and medium sized enterprises, the employee number threshold is to take precedence.

### social_housing_entity

As defined in Appendix 2: PRA Rulebook: CRR Firms: (CRR) Article 124E

> A public housing company or not-for-profit association regulated in the UK that exists to serve social purposes and to offer tenants long-term housing (a social housing exposure).

### other

Other means it is known to **not** be one of the other types. If type is unknown it should just be left blank.

### ccp

As defined in Article 2(1) of [EMIR][emir] and the [FCA Handbook](https://www.handbook.fca.org.uk/handbook/glossary/G2979.html):

> "CCP" means a legal person that interposes itself between the counterparties to the contracts traded on one or more financial markets, becoming the buyer to every seller and the seller to every buyer

From the [US FDIC Regulatory Capital Rules](https://www.fdic.gov/regulations/laws/federal/2013/2013-09-10_final-rule-interim.pdf):

> Central counterparty (CCP) means a counterparty (for example, a clearing house) that facilitates trades between counterparties in one or more financial markets by either guaranteeing trades or novating contracts.

### ccp_credit_inst

A central counterparty as defined in Article 2(1) of [EMIR][emir] that is also a credit institution as defined in Article 4(1)(1) of the [CRR][crr], but is not a qualifying CCP under Article 4(1)(88) of the CRR.

### qccp

Article 4 (88) of the [CRR][crr]:

> Qualifying central counterparty (QCCP) means a central counterparty that has been either authorised in accordance with Article 14 of Regulation (EU) No 648/2012 or recognised in accordance with Article 25 of that Regulation

### qccp_credit_inst

A qualifying central counterparty as defined in Article 4(1)(88) of the [CRR][crr], i.e. authorised under Article 14 or recognised under Article 25 of [EMIR][emir], that is also a credit institution as defined in Article 4(1)(1) of the CRR.

#### Choosing between the CCP values

Use **ccp** and **qccp** for central counterparties that are not credit institutions. Use **ccp_credit_inst** or **qccp_credit_inst** when the central counterparty is also a credit institution under Article 4(1)(1) of the CRR. For an entity in the EU, inclusion in the ECB's list of monetary financial institutions (MFIs) is common evidence of this; outside the EU, a full or restricted banking licence.

The split matters because regulatory frameworks classify central counterparties differently:

- **FINREP**: Annex V, Part 1, paragraph 42 of the [ITS on supervisory reporting][its-reporting] defines credit institutions by reference to Article 4(1)(1) of the CRR and classifies clearing houses as other financial corporations. [EBA Q&A 2025_7316][eba-qa-2025-7316] confirms that a qualifying CCP meeting the credit institution definition is reported as a credit institution. As the definition does not depend on qualifying status, **ccp** and **qccp** fall under other financial corporations, while **ccp_credit_inst** and **qccp_credit_inst** fall under credit institutions.
- **Monetary and financial statistics**: central counterparties are generally classified as other financial intermediaries, while those that are credit institutions are classified as MFIs.
- **Standardised approach to credit risk**: Article 107(2) of the [CRR][crr] classifies exposures to central counterparties by qualifying status, not by credit institution status. Exposures other than trade exposures and default fund contributions are treated as exposures to an institution for a qualifying CCP (**qccp**, **qccp_credit_inst**) and as exposures to a corporate for a non-qualifying CCP (**ccp**, **ccp_credit_inst**). Trade exposures and default fund contributions follow Part Three, Title II, Chapter 6, Section 9 of the CRR for all four values.

### financial

Article 411 of the [CRR][crr]:

> financial customer means a customer that performs one or more of the activities listed in Annex I to Directive 2013/36/EU as its main business, or is one of the following:
> (a) a credit institution;
> (b) an investment firm;
> (c) an SSPE;
> (d) a CIU;
> (e) a non-open ended investment scheme;
> (f) an insurance undertaking;
> (g) a financial holding company or mixed-financial holding company;
> (h) a credit union.
> 'financial sector entity' means any of the following:
> (a) an institution;
> (b) a financial institution;
> (c) an ancillary services undertaking included in the consolidated financial situation of an institution;
> (d) an insurance undertaking;
> (e) a third-country insurance undertaking;
> (f) a reinsurance undertaking;
> (g) a third-country reinsurance undertaking;
> (h) an insurance holding company;
> (i) a mixed-activity holding company
> (j) a mixed-activity insurance holding company as defined in point (g) of Article 212(1) of Directive 2009/138/EC;
> (k) an undertaking excluded from the scope of Directive 2009/138/EC in accordance with Article 4 of that Directive;
> (l) a third-country undertaking with a main business comparable to any of the entities referred to in points (a) to (k);
> (m) a building society

### unregulated_financial

In the Basel guidelines for Credit Risk under exposures to securties firms and financial institutions, [CRE 20.40](https://www.bis.org/basel_framework/chapter/CRE/20.htm?tldate=20220101&inforce=20230101&published=20201126#:~:text=provided%20that%20these,their%20own%20jurisdictions.) it allows for these exposures to be treated like exposures to banks on the basis that they fall under the same regulated regime (and similar supervisory requirements) that banks in that jurisdiction are subject to.
So 'unregulated*financial' is to clearly define those firms \_that do not* meet these regulatory requirements.

As defined by OSFI chapter 4, P56 and chapter 5, P68:

> Unregulated financial institutions are institutions that are not supervised by a regulator, and therefore NOT subject to prudential standards or any level of supervision equivalent to those applied to banks under the Basel III framework (including, in particular, capital and liquidity requirements).

Unregulated financial institutions would be not be qualified for "bank" treatment under standardized and/or subject to 1.25 correlation factor under IRB.

### mdb

Multilateral Development Banks are defined in the [CRR][crr] Article 117 as:

> The Inter-American Investment Corporation, the Black Sea Trade and Development Bank, the Central American Bank for Economic Integration and the CAF-Development Bank of Latin America shall be considered multilateral development banks.
> ...
> (a) the International Bank for Reconstruction and Development;
> (b) the International Finance Corporation;
> (c) the Inter-American Development Bank;
> (d) the Asian Development Bank;
> (e) the African Development Bank;
> (f) the Council of Europe Development Bank;
> (g) the Nordic Investment Bank;
> (h) the Caribbean Development Bank;
> (i) the European Bank for Reconstruction and Development;
> (j) the European Investment Bank;
> (k) the European Investment Fund;
> (l) the Multilateral Investment Guarantee Agency;
> (m) the International Finance Facility for Immunisation;
> (n) the Islamic Development Bank.

### intl_org

International Organisations are defined in [CRR][crr] Article 118:

> (a) the Union;
>
> (b) the International Monetary Fund;
>
> (c) the Bank for International Settlements;
>
> (d) the European Financial Stability Facility;
>
> (e) the European Stability Mechanism;
>
> (f) an international financial institution established by two or more Member States, which has the purpose to mobilise funding and provide financial assistance to the benefit of its members that are experiencing or threatened by severe financing problems.

### export_credit_agency

An official export credit agency facilitates international exports, and must be one of the entities listed in this document, maintained by the oecd: https://www.oecd.org/trade/topics/export-credits/documents/links-of-official-export-credit-agencies.pdf

### corporate

An organisation with government approval to conduct business (or other activities).

### sovereign

As defined in the [FCA handbook](https://www.handbook.fca.org.uk/handbook/glossary/G2971.html), a sovereign is:

> (a) the EU; or
> (b) a Member State including a government department, an agency, or a special purpose vehicle of the Member State; or
> (c) in the case of a federal Member State, a member of the federation; or
> (d) a special purpose vehicle for several Member States; or
> (e) an international financial institution established by two or more Member States which has the purpose of mobilising funding and provide financial assistance to the benefit of its members that are experiencing or threatened by severe financing problems; or
> (f) the European Investment Bank.

### central_bank

A **central bank** is often a nationalised institution in charge of the production and distribution of money and credit in the system it resides over. It is usually responsible for monetary policy and the regulation of member banks.

### regional_govt

A **regional government** is a government entity that only has control on a specific geographic area.

### central_govt

A **central government** is the government of a nation-state. While some countries may have **regional governments** that operate autonomously, the **central goverment** is the governing system that is concerned with issues that affect the entire nation.

### local_authority

### pse

A public sector entity is defined in the [FCA handbook](https://www.handbook.fca.org.uk/handbook/glossary/G2242.html) as any of the following:

> (a) non-commercial administrative bodies responsible to central governments, regional governments or local authorities; or
> (b) authorities that exercise the same responsibilities as regional and local authorities; or
> (c) non commercial undertakings owned by central governments that have explicit guarantee arrangements; or
> (d) self administered bodies governed by law that are under public supervision.

### other_pse

### statutory_board

> A specific distinction for Singaporean public sector entities. The statutory boards of the Singapore Government are organisations that have been given autonomy to perform an operational function by legal statutes passed as Acts in parliament. The statutes define the purpose, rights and powers of the authority. They usually report to one specific ministry.
> A more comprehensive list can be found here:
> [Singaporean Statutory Boards][sg-stat-boards]

### public_corporation

In the UK, public corporations are corporate bodies, sometimes with plc or Ltd in their title. Ownership by government
may be total, as in the case of those corporations established by Act of Parliament, or through majority share-holdings.
Public control is over broad aspects of policy; public corporations are free to manage their day to day operations independently.
Trust ports in Northern Ireland and ports belonging to public corporations continue to be classed as 'public corporations', as do certain airport companies, which were set up by local authorities under the terms of the 1986 Airports Act.
A list of these entities can be found at www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/datasets/publicsectorclassificationguide.

### social_security_fund

Social security funds are social insurance programmes covering the community as a whole or large sections of the community that are imposed and controlled by a government unit. They generally involve compulsory contributions by employees or employers or both, and the terms on which benefits are paid to recipients are determined by a government unit.
Social security funds have to be distinguished from other social insurance programmes which are determined by mutual agreement between individual employers and their employees.
Note: This item corresponds to HF.1.2 in the ICHA-HF classification of health care financing (see SHA, chapters 6 and 11).
Source Publication: OECD Health Data 2001: A Comparative Analysis of 30 Countries, OECD, Paris, 2001, data sources, definitions and methods.
Cross References: Social security funds - SNA

### credit_institution

Credit institution is defined in Article 4 of [CRR][crr]:

> (1) 'credit institution' means an undertaking the business of which is to take deposits or other repayable funds from the public and to grant credits for its own account

### dsib

D-SIB: Domestic Systemically Important Banks whose distress or failure have the potential to cause considerable disruption to the domestic financial system and the wider economy.
For the Canadian jurisdiction, D-SIBs are federally regulated banks designated by OSFI, and face higher capital requirements to mitigate the risks posed to the domestic stability.
Reference: https://www.osfi-bsif.gc.ca/en/supervision/financial-institutions/banks/systemically-important-banks

### dsifi

D-SIFI: Domestic Systemically Important Financial Institution are provincially regulated deposit-taking institution, that a Canadian provincial regulator has designated as critical to the stability of the financial system.
Unlike D-SIBs, there is no centralised list for D-SIFIs. Designations are communicated through provincial public notices or supervisory frameworks.

### national_bank

A commercial bank whose charter is approved by the Office of the Comptroller of the Currency (OCC) rather than by a state banking agency. National banks are required to be members of the Federal Reserve System and belong to the Federal Deposit Insurance Corporation. Refer to [FFIEC Institution Types](https://www.ffiec.gov/npw/Help/InstitutionTypes).

### non_member_bank

Commercial banks that are state-chartered and not members of the Federal Reserve System. Include all insured commercial banks and industrial banks. Refer to [FFIEC Institution Types](https://www.ffiec.gov/npw/Help/InstitutionTypes).

### state_member_bank

All commercial banks that are state-chartered and members of the Federal Reserve System. Refer to [FFIEC Institution Types](https://www.ffiec.gov/npw/Help/InstitutionTypes).

### promotional_lender

A promotional lender is defined by the EU [here][lcr] Article 10.1(e):

> (ii) any credit institution whose purpose is to advance the public policy objectives of the Union or of the central or regional government or local authority in a Member State predominantly through the provision of promotional loans on a non-competitive, not for profit basis, provided that at least 90 % of the loans that it grants are directly or indirectly guaranteed by the central or regional government or local authority and that any exposure to that regional government or local authority, as applicable, is treated as an exposure to the central government of the Member State in accordance with Article 115(2) of Regulation (EU) No 575/2013;

This would also include any national legislated government programmes. For example, in OSFI BCAR template schedule 40.120 and Chapter 4, P77, equity issued related by any level of government related to programmes that provide significant subsidies for the investment to the institution and involve government oversight and restrictions on the equity investments.

### promo_fed_reserve

Equity issued, guaranteed or related to the US Federal Reserve Bank that obtain favour risk weight treatment. Reference OSFI BCAR template schedule 40.120.

### promo_fed_home_loan

Equity issued, guaranteed or related to US Federal Home Loan Bank that obtain favour risk weight treatment. Reference OSFI BCAR template schedule 40.120.

### merchant_bank

**merchant bank** means:

> a merchant bank approved under section 28 of the Monetary Authority of Singapore Act (Cap. 186);

### state_owned_bank

Financial institutions where there is majority ownership or control by a government or state.

### investment_firm

_Investment firm_ is defined under the Markets in Financial Instruments Directive (MiFID) Article 4(1):

> any legal person whose regular occupation or business is the provision of one or more investment services to third parties and/or the performance of one or more investment activities on a professional basis.

> Member States may include in the definition of investment firms undertakings which are not legal persons, provided that:
> (a) their legal status ensures a level of protection for third parties' interests equivalent to that afforded by legal persons; and
> (b) they are subject to equivalent prudential supervision appropriate to their legal form.
> However, where a natural person provides services involving the holding of third party funds or transferable securities, that person may be considered to be an investment firm for the purposes of this Directive and of Regulation (EU) No 600/2014 only if, without prejudice to the other requirements imposed in this Directive, in Regulation (EU) No 600/2014, and in Directive 2013/36/EU, that person complies with the following conditions:
> (a) the ownership rights of third parties in instruments and funds must be safeguarded, especially in the event of the insolvency of the firm or of its proprietors, seizure, set-off or any other action by creditors of the firm or of its proprietors;
> (b) the firm must be subject to rules designed to monitor the firm's solvency and that of its proprietors;
> (c) the firm's annual accounts must be audited by one or more persons empowered, under national law, to audit accounts;
> (d) where the firm has only one proprietor, that person must make provision for the protection of investors in the event of the firm's cessation of business following the proprietor's death or incapacity or any other such event.

> Organisational requirements under Article 16 of MiFID 2
> An investment firm should:
> a) maintain and operate an effective organisational and administrative arrangements to taking all reasonable steps designed to prevent conflicts of interest affecting the interests of its clients;
> b) Maintain, operate and review a process for the approval of financial instruments before marketed or distributed to clients, including target market, relevant risks and distribution strategy;
> c) review regularly the financial instruments offered;
> d) make available appropriate information on the financial instrument and the product approval process, including target market;
> e) have in place adequate arrangements to obtain the above information if offers financial instruments that they do not manufacture;
> f) take reasonable steps to ensure continuity and regularity in the performance of investment services and activities (appropriate and proportionate system, resources and procedures);
> g) ensure it takes reasonable steps to avoid undue operational risk in the case of outsourcing of critical functions (internal control and ability to monitor the firms compliance with all obligations needs to remain at the firm);
> h) have sound administrative and accounting procedures, internal control mechanisms, effective procedures for risk assessment and effective control and safeguard arrangements for information processing systems;
> i) have sound security mechanisms to guarantee the security and authentication of the means of transfer of information, minimise risk of data corruption and unauthorized access and to prevent information leakage maintaining the confidentiality of the data at all times;
> j) arrange for records to be kept of all services, activities and transactions undertaken which are sufficient to enable the competent authority to fulfil its supervisory tasks to ascertain the investment firm has complied with all relevant obligations;
> k) records shall include the recording of telephone conversations or electronic communications relate to transactions concluded when dealing on own account and the provision of client order services that relate to the receptions transmission and execution of client orders.

Investment firm is defined in the [FCA Handbook](https://www.handbook.fca.org.uk/handbook/glossary/G596.html) as:

> (1) any person whose regular occupation or business is the provision of one or more investment services to third parties and/or the performance of one or more investment activities on a professional basis.
> [Note: article 4(1)(1) of MiFID]
> (2) (in REC) a MiFID investment firm, or a person who would be a MiFID investment firm if it had its head office in the EEA.
> (3) (in IFPRU and BIPRU 12) has the meaning in article 4(1)(2) of the EU CRR.
> (4) (in GENPRU (except GENPRU 3) and BIPRU (except BIPRU 12) any of the following:
> (a) a firm in (3); and
> (b) a BIPRU firm.
> (5) (in SYSC 19A(IFPRU Remuneration Code)) a firm in (3).
> (6) (in SYSC 19D (Dual-regulated firms Remuneration Code)) a firm in (3) that is a UK designated investment firm.

### unincorp_inv_fund
_Unincorporated investment funds_ comprising investment portfolios owned by a group of participants and whose management is undertaken by other financial corporations

### ciu

A collective investment undertaking is defined by the EU [here][lcr] Article 4(1)(7):

> 'collective investment undertaking' or 'CIU' means a UCITS as defined in Article 1(2) of Directive 2009/65/EC of the European Parliament and of the Council of 13 July 2009 on the coordination of laws, regulations and administrative provisions relating to undertakings for collective investment in transferable securities (UCITS) (21), including, unless otherwise provided, third-country entities which carry out similar activities, which are subject to supervision pursuant to Union law or to the law of a third country which applies supervisory and regulatory requirements at least equivalent to those applied in the Union, an AIF as defined in Article 4(1)(a) of Directive 2011/61/EU of the European Parliament and of the Council of 8 June 2011 on Alternative Investment Fund Managers (22), or a non-EU AIF as defined in Article 4(1)(aa) of that Directive;

### fund

A general term for collective investment vehicles and management companies. For example, those defined under the [US Investment Company Act 1940][inv-co-act] but not qualifying as an EU CIU. There does not appear to be a cross-jurisdictional, unified classification of types of funds

### private_fund

A private fund is a pooled investment vehicle excluded from the definition of an investment company in the [US Investment Company Act 1940][inv-co-act]
[Private Fund](<https://www.sec.gov/education/glossary/jargon-z#PEF:~:text=Private%20Equity%20Funds-,Private%20Fund,applicable%20registration%20requirements%20(for%20example,%20as%20an%20exempt%20reporting%20adviser).,-Want%20to%20learn>)

### private_equity_fund

A private equity fund is a type of private fund distinguished by its objective to take mainly controlling interests in business to actively increase their value. See SEC glossary: [Private Equity Fund glossary](https://www.sec.gov/education/glossary/jargon-z#PEF:~:text=is%20the%20SEC%3F-,Private%20Equity%20Fund,specialize%20in%20making%20minority%20investments%20in%20fast%2Dgrowing%20businesses%20or%20startups,-.%C2%A0%C2%A0%C2%A0)

### hedge_fund

A hedge fund is a type of private fund that generally invests in a diverse range of securities and typically has more flexible investment strategies than mutual funds. Many hedge funds seek to profit by using leverage (borrowing to increase investment exposure as well as risk), short-selling, and other speculative investment practices. [SEC glossary](https://www.sec.gov/education/glossary/jargon-z#PEF:~:text=Hedge%20Fund,speculative%20investment%20practices.)

See also: [SEC Hedge fund bulletin][hedge-fund2]

### real_estate_fund

Real estate funds or [REITS](https://www.investor.gov/introduction-investing/investing-basics/investment-products/real-estate-investment-trusts-reits).

### pension_fund

A pension fund is defined in the [EU Pension Fund Statistical Reporting Requirements Regulation][https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32018R0231#:~:text=%E2%80%98pension%20fund%20(PF,death%20and%20disability.]

### mmkt_fund

Money Market Funds are well defined under the EU legislation for [Money Market Funds][mmfr] (MMFR):

> This Regulation applies to collective investment undertakings that:
> (a) require authorisation as UCITS or are authorised as UCITS under Directive 2009/65/EC or are AIFs under Directive 2011/61/EU;
> (b) invest in short-term assets; and
> (c) have distinct or cumulative objectives offering returns in line with money market rates or preserving the value of the investment.

In other jurisdictions, money market funds are identifiable based on their investments into 'money market instruments' which are typically short-term (< 1 year) and/or undergo regular yield adjustments in line with money markets conditions once per year.

From Directive 2009/65/EC:

> Money market instruments comprise transferable instru­ments which are normally dealt in on the money market rather than on the regulated markets, for example treasury and local authority bills, certificates of deposit, commer­cial papers, medium-term notes and bankers' acceptances.

### local_firm (inactive)

Local firm is defined by the EU [here][lcr] Article 4(1)(4):

> 'local firm' means a firm dealing for its own account on markets in financial futures or options or other derivatives and on cash markets for the sole purpose of hedging positions on derivatives markets, or dealing for the accounts of other members of those markets and being guaranteed by clearing members of the same markets, where responsibility for ensuring the performance of contracts entered into by such a firm is assumed by clearing members of the same markets

### sspe

A securitisation special purpose entity is defined in the [FCA Handbook](https://www.handbook.fca.org.uk/handbook/glossary/G2277.html) as:

> (1) (in accordance with Article 4(44) of the Banking Consolidation Directive (Definitions) and for the purposes of BIPRU) a corporation, trust or other entity, other than a credit institution, organised for carrying on a securitisation or securitisations (within the meaning of paragraph (2) of the definition of securitisation), the activities of which are limited to those appropriate to accomplishing that objective, the structure of which is intended to isolate the obligations of the SSPE from those of the originator, and the holders of the beneficial interests in which have the right to pledge or exchange those interests without restriction.
>
> (2) (in MIPRU) a corporation, trust or other entity that has the following characteristics:
> (a) it is organised for carrying on a securitisation or securitisations (within the meaning of paragraph (2) of the definition of securitisation);
> (b) its activities are limited to those appropriate to accomplishing such securitisation or securitisations; and
> (c) its structure is intended to isolate its obligations from those of the originator.

### insurer

The [FCA Handbook](https://www.handbook.fca.org.uk/handbook/glossary/G569.html?date=2015-12-31) defines an **insurer** as:

> a firm with permission to effect or carry out contracts of insurance (other than a UK ISPV ).
> Where [insurance](https://www.handbook.fca.org.uk/handbook/glossary/G218.html?date=2015-12-31) consists of:
> (1) (in relation to a specified investment) the investment, specified in article 75 of the Regulated Activities Order (Contracts of insurance), which is rights under a contract of insurance in (2).
>
> (2) (in relation to a contract) (in accordance with article 3(1) of the Regulated Activities Order (Interpretation)) any contract of insurance which is a long-term insurance contract or a general insurance contract, including:
>
> (a) fidelity bonds, performance bonds, administration bonds, bail bonds, customs bonds or similar contracts of guarantee, where these are:
>
> (i) effected or carried out by a person not carrying on a banking business;
>
> (ii) not effected merely incidentally to some other business carried on by the person effecting them; and
>
> (iii) effected in return for the payment of one or more premiums;
>
> (b) tontines;
>
> (c) capital redemption contracts or pension fund management contracts, where these are effected or carried out by a person who:
>
> (i) does not carry on a banking business; and
>
> (ii) otherwise carries on the regulated activity of effecting or carrying out contracts of insurance;
>
> (d) contracts to pay annuities on human life;
>
> (e) contracts of a kind referred to in article 2(2)(e) of the Consolidated Life Directive (Collective insurance etc); and
>
> (f) contracts of a kind referred to in article 2(3) of the Consolidated Life Directive (Social insurance);
>
> but not including a funeral plan contract (or a contract which would be a funeral plan contract but for the exclusion in article 60 of the Regulated Activities Order (Plans covered by insurance or trust arrangements)); in this definition, "annuities on human life" does not include superannuation allowances and annuities payable out of any fund applicable solely to the relief and maintenance of persons engaged, or who have been engaged, in any particular profession, trade or employment, or of the dependants of such persons.

### financial_holding

A financial holding copmany is defined by the EU [here][lcr] Article 4(1)(20):

> (20) 'financial holding company' means a financial institution, the subsidiaries of which are exclusively or mainly institutions or financial institutions, at least one of such subsidiaries being an institution, and which is not a mixed financial holding company;

### pmi

Private Mortgage Insurer is financial institution that provides insurance to residential mortgages that may get part of guaranteed amount backed by federal government. Under OSFI rules, PMI guaranteed amounts may get split between a backstop and a deductiable portion.

Reference: OSFI Chapter 4, P272-274; Chapter 5, P146-148

### other_financial

Any other type to be classified as financial but not one of the other types witin financial.

### pic

A financial holding copmany is defined by the EU [here](http://eur-lex.europa.eu/eli/reg_del/2015/61/oj) Article 3:

> 'personal investment company' ('PIC') means an undertaking or a trust whose owner or beneficial owner, respectively, is a natural person or a group of closely related natural persons, which was set up with the sole purpose of managing the wealth of the owners and which does not carry out any other commercial, industrial or professional activity. The purpose of the PIC may include other ancillary activities such as segregating the owners' assets from corporate assets, facilitating the transmission of assets within a family or preventing a split of the assets after the death of a member of the family, provided these are connected to the main purpose of managing the owners' wealth;

### credit_union

A **credit union** is defined by the [FCA](https://www.fca.org.uk/firms/credit-unions) as:

> A credit union is a financial co-operative owned by its members.
> The services that credit unions can offer include:
>
> - deposit-taking
> - savings
> - lending
>
> These services are regulated activities.
> However, it should be noted that **credit_union** is regarded as non-financial for NSFR reporting, as per Article 428am [CRR][crr].

### federal_credit_union

A federally affiliated financial cooperative association organized for the purpose of promoting thrift among its members and creating a source of credit for provident or productive purposes. Refer to [FFIEC Institution Types](https://www.ffiec.gov/npw/Help/InstitutionTypes).

### state_credit_union

A state affiliated financial cooperative association organized for the purpose of promoting thrift among its members and creating a source of credit for provident or productive purposes. Refer to [FFIEC Institution Types](https://www.ffiec.gov/npw/Help/InstitutionTypes).

### deposit_broker

A **deposit broker** can be an individual or a firm that facilitates the placement of deposits with insured depository institutions. Deposit brokers offer investors an assortment of fixed-term investment products, which earn low-risk returns.

### building_society

A financial institution that offers a variety of savings accounts to attract deposits, mainly from the general public, and which specializes in the provision of long-term mortgage loans used to purchase property. They have entered into arrangements with other financial institutions that have enabled them to provide their depositors with limited banking facilities (the use of cheque books and credit cards, for instance) and other financial services, a development that has been given added impetus by the BUILDING SOCIETIES ACT 1986.

### unincorporated_biz

Unincorporated business other than unlimited liability partnerships. Sole traders would fall in this category.

### charity

A non-profit institution.

### community_charity

Charity serving communities and individuals. Includes non-profit institutions serving households.

# Loan

```bash
├── mortgage
│   ├── reverse_mortgage
│   │   └── q_reverse_mortgage
│   ├── mortgage_charter
│   ├── mortgage_cra
│   ├── mortgage_fha_project
│   ├── mortgage_fha_res
│   ├── mortgage_hud235
│   ├── mortgage_no_pmi
│   ├── mortgage_pmi
│   └── mortgage_va
├── commercial_property
├── personal
├── auto
│   ├── new_auto
│   └── used_auto
├── commercial
├── credit_card
│   ├── charge_card
│   └── corporate_card
├── financial_lease
├── heloc
│   └── heloc_lockout
├── heloan
├── trade_finance
│   ├── export
│   └── import
├── credit_facility
├── liquidity_facility
├── multiccy_facility
├── nostro
├── education
├── overdraft
└── other
```

### trade_finance

From [CRR][crr] definitions (80):

> Trade finance means financing, including guarantees, connected to the exchange of goods and services through financial products of fixed short-term maturity, generally of less than one year, without automatic rollover

### export

 Financing of goods and services (purchases, barter and/or gifts) from residents to non-residents.

### import

 Financing of goods and services (purchases, barter and/or gifts) from nonresidents to residents.

### auto

As outlined in [LCR][lcr] Article 13(2)(g)(iv):

> loans or leases for the financing of motor vehicles or trailers (see Article 3 of Directive 2007/46/EC).
> agricultural or forestry tractors (see Directive 2003/37/EC)
> tracked vehicles (see Directive 2007/46/EC)
> Such loans or leases may include ancillary insurance and service products or additional vehicle parts, and in the case of leases, the residual value of leased vehicles.

### new_auto

A **new_auto** loan is a type of auto loan provided for the purchase of a brand new vehicle, typically purchased directly from a manufacturer or authorized dealer. The loan is based on the vehicle's full market value at the time of purchase, and the vehicle has no previous owners.

### used_auto

A **used_auto** loan is a type of auto loan provided specifically for the purchase of a pre-owned vehicle. It involves financing for vehicles that are not considered new (i.e. have had prior owners). The loan is subject to terms and conditions based on the vehicle's age, condition, and market value.

### personal

As outlined in [LCR][lcr] Article 13(2)(g)(v):

> loans and credit facilities to individuals resident in a Member State for personal, family or household consumption purposes.

### cd

A **cd** is a non-negotiable, or not transferable, certificate of deposit. E.g. FDIC guaranteed CDs. See also [FINRA definition][https://www.finra.org/sites/default/files/InterpretationsFOR/p522384_0.pdf].
For negotiable CDs, in particular in the context of trade finance, see the Security schema, which may be more applicable for your use case.

### commercial

As outlined in [LCR][lcr] Article 13(2)(g)(iii):

> commercial loans, leases and credit facilities to undertakings established in a Member State to finance capital expenditures or business operations other than the acquisition or development of commercial real estate

### commercial_property

This includes commercial loans or mortgages that do not fall under **commercial** due to their real estate connection and do not classify as **mortgage** either due to the customer not being an individual or the occupation of the property not being residential.

### liquidity_facility

A **liquidity_facility** means the securitisation position arising from a contractual agreement to provide funding to ensure timeliness of cash flows to investors, as outlined in Article 242(3) in [CRR][crr].

### multiccy_facility

A credit facility under which the borrower may draw funds in more than one agreed currency, subject to the facility’s terms and limits. The facility currency options are distinct from the currency of an individual drawing.

### margin

**Margin** is defined in [LCR][lcr] Article 3(12):

> margin loans means collateralised loans extended to customers for the purpose of taking leveraged trading positions.

### mortgage

A **mortgage** is a residential loan to a individuals secured with a one-to-one correspondence to land or property.

As outlined in [LCR][lcr] Article 13(2)(g)(i)

> loans secured with a first-ranking mortgage granted to individuals for the acquisition of their main residence

### q_reverse_mortgage

A **q_reverse_mortgage** is a qualified reverse mortgage which adheres to the stipulations defined in OSFI BCAR Chapter 4 P 116, and therefore qualifies for preferential risk weight treatment

### reverse_mortgage

A **reverse_mortgage** is a non-recourse loan secured by property that has no defined term and no monthly repayment of principal and interest.

As outlined in OSFI BCAR Chapter 4, P 116

### mortgage_charter

From the [UK Gov](https://www.gov.uk/government/publications/mortgage-charter/mortgage-charter#:~:text=A%20new%20deal,contacting%20their%20lender), the **mortgage_charter** is an agreement between UK lenders and the UK Government to help regulated residential mortgage borrowers manage their mortgage during the period of heightened interest rates. This is done by restructuring their mortgages to interest only (for a short period) or extending the maturity of their loans.

### credit_card

A **credit_card** is credit facility typically secured by a deposit account or equity in the borrower's property.

### charge_card

A **charge_card** is a type of credit card that requires the owner to pay the statement balance in full, usually monthly. See common differences with a standard credit card [here](https://www.capitalone.com/learn-grow/money-management/charge-cards-credit-cards/)

### corporate_card

**corporate_card** is an employer-sponsored credit card for use by a company's employee. The employee is liable to repay the balance in full and the employer is not ultimately responsible for the repayment of credit losses.

### credit_facility
From Annex I of the [CRR][crr], credit facilities are:
> agreements to lend, purchase securities, provide guarantees or acceptance facilities

### heloc

From the CFPB's ["What you should know about home equity lines of credit"][cpfb-heloc-you-should-know]:

> A home equity line of credit is a form of revolving credit in which your home serves as collateral. Because a home often is a consumer's most valuable asset, many homeowners use home equity credit lines only for major items, such as education, home improvements, or medical bills, and choose not to use them for day-to-day expenses.

See also: [HELOC on Investopedia][investopedia-heloc] for a more practical reference

### nostro

Nostro loans are the firm's accounts at other financial institutions which are in effect loans to other firms. Nostros are used in the context of correspondent banking operations which are described by the [ECB](https://www.ecb.europa.eu/paym/t2/shared/pdf/target2_glossary.pdf):

> Correspondent banking: an arrangement under which one credit institution provides payment and other services to another credit institution. Payments through correspondents are often executed through reciprocal accounts (nostro and loro accounts) to which standing credit lines may be attached. Correspondent banking services are primarily provided across international boundaries but are also known as agency relationships in some domestic contexts.
> A loro (vostro) account is the term used by a correspondent to describe an account held on behalf of a foreign credit institution; the foreign credit institution would in turn regard this account as its nostro account.

### financial_lease

From the [UK Gov](https://www.gov.uk/hmrc-internal-manuals/business-leasing-manual/blm00040), a finance lease is an arrangement under which one person (the lessor) provides the money to buy an asset which is used by another (the lessee) in return for an interest charge. The lessor has security because they own the asset. The terms of the leasing arrangements aim to give the lessor an interest like turn and no more or less – however good or bad the asset proves to be for the end user. See also: [Wikipedia: Finance Lease](https://en.wikipedia.org/wiki/Finance_lease)

### education

From [Investopedia][investopedia-education-loan]:

> An education loan is a sum of money borrowed to finance post-secondary education or higher education-related expenses. Education loans are intended to cover the cost of tuition, books and supplies, and living expenses while the borrower is in the process of pursuing a degree. Payments are often deferred while students are in college and, depending on the lender, for an additional six-month period after earning a degree.

### overdraft
From the EU Directive on Credit Agreements, Art.3(d)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32008L0048#:~:text=means%20of%20instalments%3B-,(d),funds%20which%20exceed%20the%20current%20balance%20in%20the%20consumer%27s%20current%20account%3B,-(e)):
> An Overdraft is a short-term facility allowing account holders to take money from their account when there is no money in it.

This can be up to an agreed limit (arranged overdraft) or beyond the agreed limit at the bank’s discretion (unarranged overdraft).
Mapping note: Standard overdrafts should simply be mapped as accounts with type="current" and with a negative "balance". This usage of loan type="overdraft" is intended for stand-alone overdraft facilities or cases where the overdraft may also be collateralised (e.g. with real estate).

### other

Other refers to a type of security not covered by the above. If you find yourself using this often, please [contribute][contributing].

### heloan

A home equity loan allows you to borrow money using the equity in your home as collateral. Equity is the amount your property is currently worth, minus the amount of any existing mortgage on your property. You receive the money from a home equity loan as a lump sum. Refer to [CFPB's explanation of home equity loans](https://www.consumerfinance.gov/ask-cfpb/what-is-a-home-equity-loan-en-106/).

### heloc_lockout

Any line of credit that contains a "lock-out" feature whereby a portion of the outstanding principal balance on a line may be locked into an amortizing or interest only loan with separate terms.

### mortgage_cra

Community reinvestment act mortgages. Refer to [Federal Reserve's CRA information](https://www.federalreserve.gov/consumerscommunities/cra_about.htm).

### mortgage_fha_project

A mortgage insured by the US Federal Housing Administration (FHA) under a project-based housing programme, such as multifamily rental housing insurance. See [HUD’s multifamily programme descriptions, “Rental Housing: Section 207”][fha-projects].

### mortgage_fha_res

Mortgages insured by the Federal Housing Administration.

### mortgage_hud235

A mortgage under the legacy HUD Section 235 programme, which combined mortgage insurance with assistance payments to support homeownership for lower-income families. See [National Housing Act, Section 235, codified at 12 USC 1715z(a) and (i)][hud235].

### mortgage_no_pmi

Conventional mortgage without Private Mortgage Insurance.

### mortgage_pmi

Conventional mortgage with Private Mortgage Insurance.

### mortgage_va

Mortgages insured by the Department of Veterans Affairs.

# Security

```bash
├── equity
│   ├── dividend
│   ├── reit_pref
│   ├── share
│   │   ├── common
│   │   ├── cpp
│   │   ├── cpp_tarp_pref
│   │   ├── cs_usg
│   │   ├── cs_warrant
│   │   ├── mcp
│   │   ├── mcp_usg
│   │   ├── pref_share
│   │   └── treasury
│   ├── share_agg
│   ├── speculative_unlisted
│   ├── trups
│   ├── trups_usg_pref
│   ├── main_index_equity
│   ├── nccp
│   └── ncpp_convertible
├── debt
│   ├── bond
│   ├── covered_bond
│   ├── convertible_bond
│   ├── frn
│   ├── commercial_paper
│   ├── cd
│   ├── struct_note
│   ├── spv_mortgages
│   ├── spv_other
│   ├── mtn
│   │   └── emtn
│   ├── pibs
│   ├── ars
│   ├── abs
│       ├── abs_lease
│       │   └── abs_auto
│       ├── abs_cc
│       ├── abs_consumer
│       ├── abs_corp
│       ├── abs_student
│       ├── abs_sme
│       │   ├── abs_sme_corp
│       │   └── abs_sme_retail
│       ├── abs_trade_rec
│       ├── abs_wholesale
│       ├── abs_other
│       ├── cdo
│       │   └── clo
│       └── mbs
│           ├── rmbs
│           │   └── rmbs_income
│           ├── rmbs_trans
│           ├── cmbs
│           │   └── cmbs_income
│           └── nha_mbs
├── guarantee
│   ├── financial_guarantee
│   │   └── financial_sloc
│   └── performance_guarantee
│       ├── warranty
│       ├── performance_bond
│       └── performance_sloc
├── letter_of_credit
│   ├── documentary
│   └── standby
│       ├── financial
│       └── performance
├── bill_of_exchange
│   └── acceptance
├── cb_reserve
│   └── cb_restricted_reserve
├── cb_facility
├── cash_ratio_deposit
├── cash
├── ciu
│   ├── ciu_cash_cb
│   ├── ciu_secs_excl_cov
│   ├── ciu_cov_bond
│   ├── ciu_corp_bond
│   ├── ciu_public_sec
│   ├── ciu_rmbs_auto
│   ├── ciu_abs_oth
│   └── ciu_shares
├── index
├── loan_pool
├── securitisation
│   └── re_securitisation
└── other
```

### cash

A **cash** or cash-equivalent security such as a securitisation of cash deposits. Within [Finrep Annex V part (2)(1)(1.1)(1)](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Draft%20Technical%20Standards/2020/ITS/ITS%20on%20supervisory%20reporting%20changes%20related%20to%20CRR2%20and%20Backstop%20Regulation/Annexes/886555/Annex%205%20%28FINREP%29.pdf):

> "Cash on hand" includes holdings of national and foreign banknotes and coins in circulation that are commonly used to make payments.

### common

Common stock (ordinary shares), a child of **equity**, **share**. See the [SEC’s stock guide, “What kinds of stocks are there?”][equity-sec-stocks]. Classification as Common Equity Tier 1 capital additionally requires the applicable regulatory criteria; see [CRR Articles 26 and 28][equity-crr-cet1].

### cpp_tarp_pref

This is CPP TARP Preferred - cumulative preferred stock issued under the capital purchase program (CPP) of the troubled asset relief program (TARP), which is a child of _equity_, _share_

See the [US Treasury’s 2008 Capital Purchase Program description][equity-tarp-cpp], which describes the preferred shares and accompanying warrants. Here CPP means the programme; in **cpp** below it means cumulative perpetual preferred.

### cpp

This is cumulative perpetual preferred (CPP) - perpetual preferred shares with cumulative dividends, which is a child of _equity_, _share_

For the distinction between cumulative and non-cumulative dividends, see the [Federal Reserve’s historical capital rules, section II.A.1.c.ii(1)–(3)][equity-fed-preferred].

### mcp

This is mandatory convertible preferred (mcp) - preferred equity instruments that mandatorily convert into common equity, which is a child of _equity_, _share_

For a government-held example, see the [Treasury’s description of its mandatory convertible preferred stock in Ally][equity-treasury-ally]. The conversion terms are specified in the instrument’s contract.

### mcp_usg

This is MCP USG Preferred - Government-purchased Mandatory Convertible Preferred stock, which is a child of _equity_, _share_

See the [Treasury’s Ally investment disclosure, including the “USG Capital Outstanding in Ally” table][equity-treasury-ally].

### ncpp

This is NCPP Redeemable – Non-Cumulative Perpetual Preferred security that may be redeemed by the issuer at its discretion

See the [Federal Reserve’s historical capital rules, section II.A.1.c.ii(1)–(3)][equity-fed-preferred] for perpetual maturity, issuer redemption and non-cumulative dividend features. Redemption remains subject to the instrument’s terms and applicable regulatory approvals.

### reit_pref

This is REIT Preferred - Preferred stock issued by a Real Estate Investment Trust subsidiary

See the [Federal Reserve’s historical FR Y-14A instructions, Schedule HC-R Memoranda, line item 130][equity-reit-preferred], which identifies REIT preferred securities as a preferred-stock category.

### trups_usg_pref

USG Preferred TRUPS - Trust Preferred Securities purchased by the U.S. Government, which is a child of _equity_

For an example of government-held TruPS, see the [Treasury’s Ally investment disclosure and capital table][equity-treasury-ally].

### ncpp_convertible

Non-cumulative perpetual preferred stock that can be converted into common equity, grouped under **equity** in FIRE. For non-cumulative and perpetual features, see the [Federal Reserve’s historical capital rules, section II.A.1.c.ii][equity-fed-preferred]; for conversion into ordinary shares, see [IAS 33, paragraph 7(a)][equity-ias33].

### cs_usg

Common stock held by the U.S. Government through an investment programme, including shares received by converting an earlier preferred-stock investment. See the [Treasury’s conversion of Ally preferred shares into common stock][equity-treasury-ally].

### cs_warrant

This is CS Warrants - Warrants to purchase common stock issued alongside TARP or other capital instruments, which is a child of _equity_, _share_

See the [US Treasury’s CPP description][equity-tarp-cpp], which explains warrants to purchase common stock issued alongside its preferred-stock investments.

### equity

This is a "catch all" term for equity instruments such as _share_, _share_agg_ to be used when further granularity is not available or not needed.

For the underlying accounting definition of an equity instrument as a residual interest after deducting liabilities, see [IAS 32, paragraph 11][equity-ias32]. The FIRE grouping does not by itself determine accounting or regulatory capital eligibility.

### dividend

A distribution of a company's post-tax profits made to its shareholders. Dividends are usually paid in cash but can also be satisfied by the transfer of non-cash assets or by shares in the company itself.
[dividend]: https://uk.practicallaw.thomsonreuters.com/1-107-6135?transitionType=Default&contextData=(sc.Default)&firstPage=true

### share, share_agg

Denotes if the security is a share (stock) or represents an aggregate for a portfolio or package of shares.

See the [SEC’s stock guide, “What are stocks?”][equity-sec-stocks] for the ownership interest represented by shares. **share_agg** is FIRE’s grouping for multiple share positions.

### pref_share

The [FCA](https://www.handbook.fca.org.uk/handbook/glossary/G1587.html) defines a **preference share** as:

> A share conferring preference as to income or return of capital which does not form part of the equity share capital of a company

See also the [SEC’s explanation of preferred stockholders’ dividend and liquidation priority][equity-sec-stocks].

### speculative_unlisted

An equity investment in an unlisted company held for short-term resale, with trading intent, or as a venture-capital or similar investment seeking substantial capital gains. Long-term customer relationships and debt-equity swaps for corporate restructuring are excluded from this category. See [Basel Framework CRE20.58][equity-speculative].

### treasury

According to IAS 32.33, if an entity reacquires its own equity instruments, those instruments shall be considered **treasury shares**, and shall be deducted from equity.

See [IAS 32, paragraph 33, “Treasury shares”][equity-ias32].

### trups

Trust preferred securities issued through a trust sponsored by a banking organisation, typically backed by the sponsor’s junior subordinated debt and allowing deferred distributions. See the [Federal Reserve’s historical capital rules, section II.A.1.c.iv(1)–(3)][equity-fed-trups]. These distinguish the trust securities from the underlying debt’s maturity; FIRE groups the instruments under **equity**.

### main_index_equity

The main_index_equity identifies equities that are constituents of a main index for the purposes of applying a volatility adjustment in line with [Article 224](https://www.eba.europa.eu/regulation-and-policy/single-rulebook/interactive-single-rulebook/16006).

The corresponding legislative text is available on [EUR-Lex: CRR Article 224(1), Table 3][equity-main-index].

The **ciu_*** categories below identify fund holdings by their underlying assets.
Liquidity eligibility also depends on [Article 15(1) of Delegated Regulation (EU) 2015/61][equity-ciu-assets]; the enum alone does not establish eligibility.

### ciu_cash_cb

Shares or units in a collective investment undertaking (CIU) whose underlying assets are coins, banknotes and/or central bank exposures. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_secs_excl_cov

Shares or units in a collective investment undertaking (CIU) whose underlying assets are debt securities other than covered bonds. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_cov_bond

Shares or units in a collective investment undertaking (CIU) whose underlying assets are covered bonds. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_corp_bond

Shares or units in a collective investment undertaking (CIU) whose underlying assets are corporate debt securities. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_public_sec

Shares or units in a collective investment undertaking (CIU) whose underlying assets are claims on, or guaranteed by, central governments, central banks, regional governments, local authorities or public sector entities. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_rmbs_auto

Shares or units in a collective investment undertaking (CIU) whose underlying assets are residential mortgage or auto-loan asset-backed securities. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_abs_oth

Shares or units in a collective investment undertaking (CIU) whose underlying assets are other asset-backed securities, such as those backed by commercial or individual lending. See [Article 15(2) and (4)][equity-ciu-assets].

### ciu_shares

Shares or units in a collective investment undertaking (CIU) whose underlying assets are shares included in a major stock index. See [Article 15(2) and (4)][equity-ciu-assets].

### debt
This is a "catch all" term for debt of any kind, _bond_, _bond_amortising_, _covered_bond_, _abs_, _residential_mbs_, _non_residential_mbs_, _frn_, _govt_gteed_frn_, to be used when further granularity is not available or not needed.

### bond
A **bond** is a type of loan whereby an investor lends money to an entity for a defined period of time at a fixed or floating interest rate.

### covered_bond
From the [LCR][lcr] Introduction (8):

> Covered bonds are debt instruments issued by credit institutions and secured by a cover pool of assets which typically consist of mortgage loans or public sector debt to which investors have a preferential claim in the event of default. Their secured nature and certain additional safety features, such as the requirement on the issuer to replace non-performing assets in the cover pool and maintain the cover pool at a value exceeding the par value of the bonds ('asset coverage requirement'), have contributed to make covered bonds relatively low-risk, yield-bearing instruments with a key funding role in mortgage markets of most Member States. In certain Member States outstanding covered bond issuance exceeds the pool of outstanding government bonds. Certain covered bonds of credit quality step 1, in particular, exhibited an excellent liquidity performance during the period from 1 January 2008 to 30 June 2012 analysed by the EBA in its report. Nevertheless the EBA recommended treating these covered bonds as level 2A assets to align with BCBS standards. However, in the light of the considerations made above about their credit quality, liquidity performance and role in the funding markets of the Union, it is appropriate for these credit quality step 1 covered bonds to be treated as level 1 assets. In order to avoid excessive concentration risks and unlike other level 1 assets, the holdings of credit quality step 1 covered bonds in the liquidity buffer should be subject to a 70 % cap of the overall buffer, a minimum 7 % haircut and to the diversification requirement.

### convertible_bond
Generally, a **convertible_bond** is a security which gives the investor the right to convert the security into shares at an agreed price on an agreed basis.

From the [European system of national and regional accounts][2013-549]

> bonds, which may, at the option of the holder, be converted into the equity of the issuer, at which point they are classified as shares;

### mtn
Medium-term note

### emtn
A Euro medium-term note is a medium-term (less than 5 years), flexible debt instrument that is traded and issued outside of the US and Canada. A medium-term note is the same but is traded in the US and Canada.

### commercial_paper
Commercial paper is an unsecured promissory note with a fixed maturity of, typically, not more than 270 days.

### cd
A certificate of deposit is also a promissory note, however can only be issued by a bank. It has a fixed maturity and specified fixed interest rate.

### bill_of_exchange
From [UK Legislation](https://www.legislation.gov.uk/ukpga/Vict/45-46/61), a bill of exchange is an unconditional order in writing, addressed by one person to another, signed by the person giving it, requiring the person to whom it is addressed to pay on demand or at a fixed or determinable future time a sum certain in money to or to the order of a specified person, or to bearer.

### cb_facility
A central bank funding or liquidity facility through which an eligible institution can borrow funds under the central bank’s terms. Examples are described in the [Bank of England’s Sterling Monetary Framework][central-bank-facilities].

### struct_note

Structure notes shall comprise contracts with embedded derivatives that are not covered bonds, asset backed securities, or classified as convertible compound financial instruments. They are a type of fixed-term investment where the amount you earn depends on the performance of a specific market (such as the FTSE 100) or specific assets (such as shares in individual companies).(https://www.fca.org.uk/consumers/structured-products)

### spv_mortgages
A special purpose vehicle containing mortgages as underlying collateral assets

### spv_other
<!-- needs definition -->

### ars
An auction rate security (ARS) is a long term security with a variable interest rate that is periodically reset through an auction process.
(https://www.federalreserve.gov/apps/mdrm/data-dictionary/search/item?keyword=P084%20&show_short_title=False&show_conf=False&rep_status=All&rep_state=Opened&rep_period=Before&date_start=20190808&date_end=20190808)

### abs
An asset-backed security is a security whose income payments and hence value are derived from and collateralised (or "backed") by a specified pool of underlying assets. The pool of assets is typically a group of small and illiquid assets which are unable to be sold individually. Pooling the assets into financial instruments allows them to be sold to general investors, a process called securitisation. This allows the risk of investing in the underlying assets to be diversified because each security will represent a fraction of the total value of the diverse pool of underlying assets. The pools of underlying assets can include common payments from credit cards, auto loans, and mortgage loans, to esoteric cash flows from aircraft leases, royalty payments and movie revenues.

The receivables or assets underlying the securitisation must be credit claims or receivables with defined terms relating to rental payments or principal and interest payment. Any referenced interest payments should be based on commonly encountered market interest rates and may include terms for caps and floors, but should not reference complex formulae or exotic derivatives.
A non-exhaustive list of [examples][ecbexamples] of underlying assets that may comply with the above principles, (subject to meeting all other criteria) could include:

- residential mortgages,
- certain commercial real estate mortgages,
- loans to SMEs,
- automobile loans/leases,
- consumer finance loans,
- credit card receivables, and
- leasing receivables.

### abs_lease
Asset-backed securities backed by leases.

### abs_auto
Auto loans and leases encompass a wide group of cars, motorcycles and other vehicles more fromally defined [here](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A32015R0061#:~:text=auto%20loans%20and,of%20title%20provision):

### abs_cc
Asset-backed securities backed by credit card receivables.

### abs_corp
Asset-backed securities backed by corporate loans.

### abs_trade_rec
Asset-backed securities backed by trade receivables.

### abs_sme
Asset-backed securities backed by SME loans.

### abs_sme_corp
Asset-backed securities backed by SME loans considered as corporate.

### abs_sme_retail
Asset-backed securities backed by SME loans considered as retail.

### abs_student
Asset-backed securities backed by student loans.

### abs_consumer
Asset-backed securities backed by consumer credit.

### abs_wholesale
Asset-backed securities backed by wholesale credit.

### abs_other
Any other asset-backed securitisation not encompassed by one of the other classifications.

### cdo
Collateralized debt obligations: Asset-backed securities backed by a portfolio of fixed income assets.

### clo
Collateralized loan obligations : Asset-backed securities backed by a portfolio of loans.  In general, CLOs are backed by a variety of loans, including whole commercial loans, revolving credit facilities, letters of credit, and bankers’ acceptances.

### mbs
Asset-backed securities specifically backed by mortgages.

### mtn
Medium-term notes

### pibs
[Building Societies Association](https://www.bsa.org.uk/information/consumer-factsheets/general-information/what-are-pibs) defines Permanent interest bearing shares (PIBS) as fixed-interest securities issued by building societies, and quoted on the stock market. They are bond like instruments in that they pay interest, but they have no maturity date - PIBS typically exist as long as their issuer does.

### performance_bond
A bond securing the fulfilment of a contractor’s obligations under a contract. See [US Federal Acquisition Regulation, 28.001][performance-bonds]. In this hierarchy it is a form of performance guarantee.

### rmbs
A residential mortgage-backed security (a subclass of an ABS/MBS).

### rmbs_income
A residential mortgage-backed security secured by a pool of mortages that are deemed to be income producing. Income producing mortages are defined as loans whose prospects for servicing them materially depend on the cash flows generated by the properties securing the loans rather than on the underlying capacity of the borrower to service the debt from other sources.

Reference: [OSFI BCAR, section 4.1.11](<https://www.osfi-bsif.gc.ca/Eng/fi-if/rg-ro/gdn-ort/gl-ld/Pages/CAR22_chpt4.aspx#:~:text=Income%20producing%20residential%20real%20estate%3A%20exposures%20where%20the%20criteria%20in%20paragraph%20100%20are%20met%2C%20but%20those%20in%20paragraph%20110%20(land%20acquisition%2C%20development%20and%20construction)%20are%20not%20applicable.>)

### rmbs_trans
This type value is in order to indicate whether the security is subject to transitional provisions for securitisations backed by residential loans:
[LCR][lcr] Article 37:

> 1.  By derogation from Article 13, securitisations issued before 1 October 2015, where the underlying exposures are residential loans as referred to in point (g)(i) of Article 13(2), shall qualify as Level 2B assets if they meet all the requirements set out in Article 13 other than the loan-to-value or loan-to-income requirements set out in that point (g)(i) of Article 13(2).

> 2.  By derogation from Article 13, securitisations issued after 1 October 2015, where the underlying exposures are residential loans as referred to in point (g)(i) of Article 13(2) that do not meet the average loan-to-value or the loan-to-income requirements set out in that point, shall qualify as Level 2B assets until 1 October 2025, provided that the underlying exposures include residential loans that were not subject to a national law regulating loan-to-income limits at the time they were granted and such residential loans were granted at any time prior to 1 October 2015.

### cmbs
A commercial mortgage-backed security (a subclass of an abs).

### cmbs_income
A commercial mortgage-backed security secured by a pool of mortages that are deemed to be income producing. Income producing mortages are defined as loans whose prospects for servicing them materially depend on the cash flows generated by the properties securing the loans rather than on the underlying capacity of the borrower to service the debt from other sources.

Reference: [OSFI BCAR, section 4.1.12](<https://www.osfi-bsif.gc.ca/Eng/fi-if/rg-ro/gdn-ort/gl-ld/Pages/CAR22_chpt4.aspx#:~:text=Income%20producing%20commercial%20real%20estate%3A%20exposures%20where%20the%20criteria%20in%20paragraph%20108%20are%20met%2C%20but%20those%20in%20paragraph%20110%20(land%20acquisition%2C%20development%20and%20construction)%20are%20not%20applicable.>)

### nha_mbs
National Housing Act (NHA) MBS that are guaranteed by the Canada Mortgage and Housing Corporation (CMHC), will receive a risk weight of 0% in recognition of the fact that obligations incurred by CMHC are legal obligations of the Government of Canada.

Reference: [OSFI BCAR Chapter 4, P120](<https://www.osfi-bsif.gc.ca/Eng/fi-if/rg-ro/gdn-ort/gl-ld/Pages/CAR22_chpt4.aspx#:~:text=National%20Housing%20Act%20(NHA)%20MBS%20that%20are%20guaranteed%20by%20the%20Canada%20Mortgage%20and%20Housing%20Corporation%20(CMHC)%2C%20will%20receive%20a%20risk%20weight%20of%200%25%20in%20recognition%20of%20the%20fact%20that%20obligations%20incurred%20by%20CMHC%20are%20legal%20obligations%20of%20the%20Government%20of%20Canada.>)

### frn
A floating-rate note is defined in the [Money Market Statistics Regulation][mm-stat] in Annex II as:

> A debt instrument for which the periodic interest payments are calculated on the basis of the value, i.e. through fixing of an underlying reference rate such as Euribor on predefined dates known as fixing dates, and which has a maturity of not more than one year.
> note: "one year" is defined as transactions with a maturity date of not more than 397 days after the trade date

### govt_gteed_frn
A government guaranteed floating-rate note.

### cb_reserve
As defined in [LCR Regulations Article 10 on Liquid Assets][lcr]:

> reserves held by the credit institution in a central bank referred to in points (i) and (ii) provided that the credit institution is permitted to withdraw such reserves at any time during stress periods and the conditions for such withdrawal have been specified in an agreement between the relevant competent authority and the ECB or the central bank;

> include balances receivable on demand at central banks.

### cb_restricted_reserve

> Central Bank reserves that are not liquid and not withdrawable. See Article 7 (2) and Article 10 (1)(b)(iii) of the LCR. (Commission Delegated Regulation (EU) 2015/61 to supplement Regulation (EU) No 575/2013)

### cash_ratio_deposit
The [BofE](https://www.bankofengland.co.uk/statistics/notice/2024/statistical-notice-2024-08) defines this as:

> The Levy will be applied on a proportional basis, which means that the Bank will allocate the policy costs to be recovered by the Levy in proportion to an eligible institution's liability base. Eligible liabilities are defined in the Glossary. This will be a continuation of how the CRD scheme operated. The policy rationale for using the eligible liability base is the link between the size of a financial institution's liabilities and its potential impact on the Bank's financial stability and monetary policy functions.

### guarantee
From EU [Supervisory Reporting][sup-rep] part 2(9):

> 'Financial guarantees' are contracts that require the issuer to make specified payments to reimburse the holder of a loss it incurs, because a specified debtor fails to make payment when due in accordance with the original or modified terms of a debt instrument. Under IFRS or compatible National GAAP, these contracts meet the IAS 39.9 and IFRS 4.A definition of financial guarantee contracts. The following items of Annex I of the CRR shall be classified as 'financial guarantees':
> (a) Guarantees having the character of credit substitute.
> (b) Credit derivatives that meet the definition of financial guarantee.
> (c) Irrevocable standby letters of credit having the character of credit substitutes.

### trade_credit_insurance
From the [EBA's][eba-nsfr-report] report on the NSFR, section 6.2.1 outlines what **trade credit insurance** is:

> A seller providing trade credit is exposed to the credit risk of the buyer. Trade credit insurance provides the seller with protection against the risk of non-payment by the buyer. The nonpayment may be due to the insolvency of the buyer or, in an international trade, due to political risks that prevent payment.

### letter_of_credit
From the [EBA's][eba-nsfr-report] report on the NSFR, section 6.2.2, a **letter of credit** is:

> When goods are traded, the seller and the buyer need to agree on the process of how to pay for the goods. While the buyer may be reluctant to prepay for the traded goods, the seller may also be unwilling to ship the goods before payment is made. In this situation, a bank can intermediate between the trading partners by providing an import letter of credit (L/C) to the buyer of the goods, which guarantees payment to the seller.
> A L/C is a contingent liability and payment is only made by the bank to the seller from funds in the buyer's account when the documentation of shipping is presented.

### documentary
A documentary letter of credit under which the issuer pays against presentation of documents complying with the credit’s terms, commonly shipping documents in trade finance. See the [Federal Reserve explanation of commercial letters of credit][documentary-credit].

### standby
A standby letter of credit that supports an obligation of the applicant and can be drawn upon when the specified payment or performance failure occurs. See [12 CFR 337.2(a)][standby-credit].

### financial
A financial standby letter of credit supporting a financial obligation, such as repayment of borrowed money. See [12 CFR 3.2, “Financial standby letter of credit”][credit-definitions].

### performance
A performance standby letter of credit supporting a non-financial or commercial obligation, payable to the beneficiary if the applicant fails to perform. See [12 CFR 3.2, “Performance standby letter of credit”][credit-definitions].

### loan_pool
From Title 13, Chapter I, Part 120, Subpart J, Section 120.1708 https://www.ecfr.gov/current/title-13/chapter-I/part-120/subpart-J/section-120.1708

SBA guarantees to a Pool Investor the timely payment of principal and interest installments and any prepayment or other recovery of principal to which the Pool Investor is entitled. If an Obligor misses a scheduled payment pursuant to the terms of the Pool Note underlying a Loan Interest backing a Pool Certificate, SBA, through the CSA, will make advances to maintain the schedule of interest and principal payments to the Pool Investor. If SBA makes such payments, it is subrogated fully to the rights satisfied by such payment.

Also see: https://catran.sba.gov/ftadistapps/ftawiki/pdf/p.cfm?a=SBA%20Guaranteed%20Loan%20Pool%20Cert%2E%20Program%20Guidelines%2Epdf

### acceptance
From EU [Supervisory Reporting][sup-rep] part 2(5)(60)(b):

> "Acceptances" are obligations by an institution to pay on maturity the face value of a bill of exchange, normally covering the sale of goods. Consequently, they are classified as "trade receivables" on the balance sheet

### financial_guarantee
From EU [Supervisory Reporting][sup-rep] part 2(9):

> 'Financial guarantees' are contracts that require the issuer to make specified payments to reimburse the holder of a loss it incurs, because a specified debtor fails to make payment when due in accordance with the original or modified terms of a debt instrument. Under IFRS or compatible National GAAP, these contracts meet the IAS 39.9 and IFRS 4.A definition of financial guarantee contracts. The following items of Annex I of the CRR shall be classified as 'financial guarantees':
> (a) Guarantees having the character of credit substitute.
> (b) Credit derivatives that meet the definition of financial guarantee.
> (c) Irrevocable standby letters of credit having the character of credit substitutes.

### financial_sloc
Financial standby letter of credit

### performance_sloc
Performance standby letter of credit

### performance_guarantee
An undertaking supporting performance of a contractual obligation, rather than repayment of a debt. FIRE groups performance standby letters of credit, performance bonds and warranties under this category. See [12 CFR 3.2, “Performance standby letter of credit (or performance bond)”][credit-definitions].

### securitisation
Securitisation transaction (see https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02017R2402-20210409#art_8:~:text=(1)%C2%A0,%E2%80%98securitisation%E2%80%99)

### re_securitisation
Securitisation transaction where at least one of the securitised exposures is a securitisation position (sub-type of securitisation)
https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02017R2402-20210409#art_8:~:text=(4)%C2%A0,%E2%80%98resecuritisation

### share
A share of equity issued by a company (stock)

### share_agg
A FIRE grouping representing multiple shares or share positions in one security record, rather than an individual share position. See the collateral-swap example in [**sft_type**][sft-type-example], which uses this type for a portfolio of shares.

### spv_other
Debt securities issued by a special purpose vehicle (SPV) that are not classified as **spv_mortgages**. This identifies the securities issued by the vehicle; the earlier **spv_mortgages, spv_other** definition describes the vehicle itself.

### urp
An unfunded risk participation: an arrangement in which a participant assumes an agreed share of credit risk without advancing its share of the underlying financing at inception, and pays if the contractual loss or default conditions occur. See [IFC’s unfunded risk participation facility example][unfunded-participation].

### warranty
A contractual undertaking concerning the quality, condition or performance of supplied goods or services, with remedies if the undertaking is not met. See [FAR 2.101, “Warranty”][warranty-definition]. FIRE groups this under **performance_guarantee**.

### other
Other refers to a type of security not covered by the above. If you find yourself using this often, please [contribute][contributing].

### index_linked
Index-linked securities are securities whose notional amount and interest amount are linked on the intial and final values of an index, generally an inflation index.

### index
Index securities are reference records recording the details of an index using the index_composition field.


# Account

```bash
├── bonds
├── call
├── cd
├── credit_card
├── current
│   └── current_io
├── debit_card (pending)
├── debt_securities_issued
├── financial_lease
├── internet_only
├── ira
├── isa
│   ├── isa_time_deposit
│   │   └── isa_time_deposit_io
│   ├── isa_current
│   │   └── isa_current_io
│   └── isa_io
├── loans_and_advances
├── money_market
├── non_product
│   ├── accruals
│   ├── amortisation
│   ├── deferred
│   │   └── deferred_tax
│   │       └── valuation_allowance
│   ├── depreciation
│   ├── expense
│   ├── income
│   ├── intangible
│   ├── non_deferred
│   ├── prepayments
│   ├── provision
│   ├── reserve
│   ├── suspense
│   └── tangible
├── prepaid_card
├── retail_bonds
├── savings
│   └── savings_io
├── time_deposit
│   └── time_deposit_io
├── third_party_savings
├── vostro
├── other
└── other_financial_liab
```

### call

A call account is defined in the [Money Market Statistics Regulation][mm-stat] in Annex II as:

> A debt instrument in which the issuer has a call option, i.e. an option to redeem the instrument early, with a final repayment date of not more than one year from the date of issuance.

### cd

A deposit account purely holding certificates of deposit (see _cd_ _Security_ **type**)

### debt_securities_issued

An account which holds **debt securities issued**

### prepaid_card

From the [Interchange Fees for Card-based Payments Regulation][card-fees] Article 2(35):

> prepaid card means a category of payment instrument on which electronic money, as defined in point 2 of Article 2 of Directive 2009/110/EC, is stored. This can also include cash-loaded smart cards or electronic money schemes, for which pre-payment has been received.

### debit_card

From the [Interchange Fees for Card-based Payments Regulation][card-fees] Article 2(33) and (4):

> debit card means a category of payment instrument that enables the payer to initiate a debit card transaction excluding those with prepaid cards;
> debit card transaction means a card-based payment transaction, including those with prepaid cards that is not a credit card transaction;

### credit_card

A credit card is typically an off-balance sheet, contingent funding obligation whereby a customer has a certian credit limit and may borrow funds at any point, up to that limit, similar to a card-based credit facility.

The [Interchange Fees for Card-based Payments Regulation][card-fees] states that:

> There are two main types of credit cards available on the market. With deferred debit cards, the total amount of transactions is debited from the cardholder account at a pre-agreed specific date, usually once a month, without interest to be paid. With other credit cards, the cardholder can use a credit facility in order to reimburse part of the amounts due at a later date than specified, together with interest or other costs.

A credit card is then defined in Article 2 (34) and (5) as:

> credit card means a category of payment instrument that enables the payer to initiate a credit card transaction;
> credit card transaction means a card-based payment transaction where the amount of the transaction is debited in full or in part at a pre agreed specific calendar month date to the payer, in line with a prearranged credit facility, with or without interest;

### financial_lease

A finance lease is an arrangement under which one person (the lessor) provides the money to buy an asset which is used by another (the lessee) in return for an interest charge. A lease liability, in this case, is the present value of the future obligations under the lease agreement. (see Loan - financial_lease above)

### current
(e.g. checking or demand accounts)
Any transactional account.

### current_io
A current account that is offered and only accessible via the internet.

### bonds
Any account containing notes, bonds or other securities instruments.

### loans_and_advances
An account which holds **loans and advances**

### other_financial_liab
An account which holds **other financial liabilities**

### retail_bonds
As referenced in the [LCR][lcr] Regulation Article 28 (6) as any account:

> containing notes, bonds and other securities issued which are sold exclusively in the retail market and held in a retail account. Limitations shall be placed such that those instruments cannot be bought and held by parties other than retail customers.

### internet_only
An internet-only account is one that is offered and only accessible via the internet. The [FCA][fca-internet] defines the internet in their handbook as:

> a unique medium for communicating financial promotions as it provides easy access to a very wide audience. At the same time, it provides very little control over who is able to access the financial promotion.

The distinction here linked to financial promotions suggests that internet-only accounts are sold and managed through a higher risk channel and therefore should be regulated spearately to other accounts.

### isa
An ISA is an individual savings account which is a scheme of investment satisfying the conditions prescribed in the UK's [ISA Regulations][uk-isa].

### isa_io
An isa account that is offered and only accessible via the internet.

### isa_time_deposit
An [**isa**][uk-isa] which is also a **time_deposit** account.

### isa_time_deposit_io
An isa time deposit account that is offered and only accessible via the internet.

### isa_current
An [**isa**][uk-isa] current account.

### isa_current_io
An [**isa**][uk-isa] current account that is offered and only accessible via the internet.

### ira
A trust created or organized in the United States for the exclusive benefit of an individual or his beneficiaries. See [US Code Title 26, S.408][ira]

### money_market
A money market account is an interest-bearing account that typically pays a higher interest rate than a savings account, and which provides the account holder with limited check-writing ability.

Money market accounts are accounts where the customer's money has been invested in the "money markets" either directly in money market instruments or money market funds which are described in the [2013 Proposal for the Regulation of Money Market Funds][mmf-prpposal] as providing a key component of corporate banking:

> On the demand side, MMFs offer a short-term cash management tool that provides a high degree of liquidity, diversification, stability of value combined with a market-based yield. MMFs are mainly used by corporations seeking to invest their excess cash for a short time frame, for example until a major expenditure, such as the payroll, is due.

Money market deposits are mentioned in association with definitions of cash in that they represent _claims for the repayment of money_.

### vostro
Nostro and vostro (loro) accounts are used in the context of correspondent banking operations which are described in [ECB guidelines on monetary policy instruments][ecb-guidelines] from 2003:

> Correspondent banking: an arrangement under which one credit institution provides payment and other services to another credit institution. Payments through correspondents are often executed through reciprocal accounts (nostro and loro accounts) to which standing credit lines may be attached. Correspondent banking services are primarily provided across international boundaries but are also known as agency relationships in some domestic contexts.
> A loro account is the term used by a correspondent to describe an account held on behalf of a foreign credit institution; the foreign credit institution would in turn regard this account as its nostro account.

### savings

An account subject to the European Council [Directive on taxation of savings][eur-savings-tax]. A savings account essentially does not allow the customer to use funds in the account as a "medium of exchange" such as writing checks or for making ATM withdrawals. Hence, funds are typically not callable immediately and/or incur a withdrawal penalty such as loss of interest.
In the US, [Regulation D][reg-d] uses the characteristics of the 'reservation of right' and 'convenient' withdrawals to describe savings accounts:

> In order to classify an account as a 'savings deposit,' the institution must in its account agreement with the customer reserve the right at any time to require seven days' advance written notice of an intended withdrawal. In practice, this right is never exercised, but the institution must nevertheless reserve that right in the account agreement. In addition, for an account to be
> classified as a 'savings deposit,' the depositor may make no more than six 'convenient' transfers or withdrawals per month from the account.

### savings_io

A saving account that is offered and only accessible via the internet.

### time_deposit

A fixed-term deposit with a specific [**end_date**][end-date].
The [US Regulation D][reg-d] describes time deposits as having the following characteristics:

> Time deposit accounts have the following characteristics:
>
> - must have a maturity of at least seven days from
>   the date of deposit
> - may require at least seven days' prior written
>   notice of intent to withdraw funds
> - must be subject to early withdrawal penalties if
>   funds are withdrawn within six days of the date of
>   deposit or within six days of the date of the
>   immediately preceding partial withdrawal
> - may be interest-bearing
> - may be evidenced by a negotiable or nonnegotiable,
>   transferable or nontransferable certificate,
>   instrument, passbook, book entry, or
>   other similar instrument
> - include club accounts (such as Christmas club or
>   vacation club accounts)
> - no eligibility requirements

### time_deposit_io

A time deposit account that is offered and only accessible via the internet.

### third_party_savings

Subset of savings accounts for which the interest is paid in a separate account held at a third party bank.

### deposit

Deposit or depository account is defined in the [Directive regarding the mandatory exchange of tax information][exch-tax-info] section 8:

> The term "Depository Account" includes any commercial, checking, savings, time, or thrift account, or an account that is evidenced by a certificgitcheckoutate of deposit, thrift certificate, investment certificate, certificate of indebtedness, or other similar instrument maintained by a Financial Institution in the ordinary course of a banking or similar business. A Depository Account also includes an amount held by an insurance company pursuant to a guaranteed investment contract or similar agreement to pay or credit interest thereon.

### non_product

This is an overarching term used to define any non-product accounts that may exist on the balance sheet, ledger or other income/P&L accounts.

### accruals

accruals are liabilities to pay for goods or services that have been received or supplied but have not been paid, invoiced or formally agreed with the supplier, including amounts due to employees (for example, amounts relating to accrued vacation pay). https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2022/issued/part-a/ias-37-provisions-contingent-liabilities-and-contingent-assets.pdf

### amortisation

An account which holds the **amortisation amount** of intangible assets measured at cost model. IAS 38.74 defines cost model measurement of intangible assets as follow:

> After initial recognition intangible assets should be carried at cost less accumulated **amortisation** and impairment losses

### depreciation

An account representing the change in value attributable (over a period) to assets where depreciation must be accounted for.

### deferred

A **deferred** account is an account in which the recognition of certain revenue or expenses on the income statement is delayed for a certain period of time. For example, a deferred tax asset, which is reported in F1.01 of FINREP, is defined by IAS 12.5 as follows:

> the amounts of income taxes recoverable in future periods in respect of:
> (a) deductible temporary differences;
> (b) the carryforward of unused tax losses; and
> (c) the carryforward of unused tax credits.

### deferred_tax

Deferred tax liabilities are the amounts of income taxes payable in future periods in respect of taxable temporary differences.
Deferred tax assets are the amounts of income taxes recoverable in future periods in respect of:

(a) deductible temporary differences;
(b) the carry forward of unused tax losses; and
(c) the carry forward of unused tax credits.
[deferred_tax]: https://www.ifrs.org/issued-standards/list-of-standards/ias-12-income-taxes/

### non_deferred

Undeferred is used to avoid confusion with a customer current account. This is in reference to a current asset or current liability eg. (current tax liability) where it is recognised typically within the next 12 months.

### intangible

An account which holds intangible assets. IAS 38 defines an **intangible asset** as:

> an identifiable non-monetary asset without physical substance.

### tangible

An account that holds tangible assets. From the definition of an **intangible asset**, we can infer that tangible assets refers to an asset has physical substance, for example, property or machinery.

### suspense

Transactions will be considered to be in [**suspense**][suspense] if there is some doubt at the time of reporting regarding how the transaction should be classified and reported, for example, which ledger should it be posted to.

MAS Notice 610 and Notice 1003 refers to **suspense** accounts as all outstanding unreconciled amounts that are kept in suspense.

[suspense]: https://www.investopedia.com/terms/s/suspenseaccount.asp

### prepayments

A prepaid expense is an expenditure paid for in one accounting period, but for which the underlying asset will not be consumed until a future period. https://www.accountingtools.com/articles/prepaid-expenses-accounting

### provision

IAS 37.10 defines a **provision** as:

> a liability of uncertain timing or amount

### income

An account representing monies received (over a period).

### expense

An account representing monies spent (over a period).

### reserve

An account holding reserves. [Reserves][reserve] are created from profit or from capital gains and are retained by an entity for a specific or more general purpose. Reserves are essentially anything on the equity side of the balance sheet that is not capital.

[reserve]: https://en.wikipedia.org/wiki/Reserve_(accounting)

### valuation_allowance

An account that holds valuation allowances related to deferred tax assets (DTAs) arising from temporary differences.

### other

Any other account type that cannot be classified as one of the other types.

# derivative

```bash
├── vanilla_swap
├── mtm_swap
├── cds
│   └── ccds
├── ois
├── xccy
├── nds
├── option
│   ├── swaption
│   └── cap_floor
├── forward
│   ├── future
│   └── ndf
├── fra
├── spot
└── variance_swap
```

### option

### cap_floor

Options with multiple exercise and payment periods, generally used in relation to interest rate indices, but also in other asset classes

### swaption

Options which give the buyer the right to enter into an interest rate swap with the option seller, with either a physical settlement or a cash-settlement.

### ois

Overnight Index Swap

### cds

A [**credit default swap**][cds] means a derivative contract in which one party pays a fee to another party in return for a payment or other benefit in the case of a credit event relating to a reference entity and of any other default, relating to that derivative contract, which has a similar economic effect;

[cds]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32012R0236

### ccds

A [**contingent credit default swap**][ccds] (CCDS) is a variation of a credit default swap (CDS) where an additional triggering event is required.

[ccds]: https://www.investopedia.com/terms/c/contingent-credit-default-swap.asp

### spot

Spot Exchange

### ndf

A [**non-deliverable forward**][ndf] is a cash-settled, and usually short-term, forward contract. The notional amount is never exchanged, hence the name "non-deliverable." Two parties agree to take opposite sides of a transaction for a set amount of money - at a contracted rate, in the case of a currency NDF. This means that counterparties settle the difference between contracted NDF price and the prevailing spot price. The profit or loss is calculated on the notional amount of the agreement by taking the difference between the agreed-upon rate and the spot rate at the time of settlement.
NDFs are also known as forward contracts for differences (FCD).

[ndf]: https://www.investopedia.com/terms/n/ndf.asp

### nds

A [**non-deliverable swap**][nds] is a variation on a currency swap between major and minor currencies that is restricted or not convertible. This means that there is no actual delivery of the two currencies involved in the swap, unlike a typical currency swap where there is physical exchange of currency flows. Instead, periodic settlement of a NDS is done on a cash basis, generally in U.S. dollars.

The settlement value is based on the difference between the exchange rate specified in the swap contract and the spot rate, with one party paying the other the difference. A non-deliverable swap can be viewed as a series of non-deliverable forwards bundled together.

[nds]: https://www.investopedia.com/terms/n/nondeliverableswap.asp

### fra

A [**forward rate agreement**][fra] is an interest rate forward contract in which the rate to be paid or received on a specific obligation for a set period of time, beginning at some time in the future, is determined at contract initiation.

[fra]: https://data.bis.org/help/glossary?item=Forward+rate+agreement+%28FRA%29

### variance_swap

A variance swap is an instrument which allows investors to trade future realized (or historical) volatility against current implied volatility.

### forward

A forward is a non-standardized contract between two parties to buy or sell an asset at a specified future time at a price agreed on at the time of conclusion of the contract, making it a type of derivative instrument. The party agreeing to buy the underlying asset in the future assumes a long position, and the party agreeing to sell the asset in the future assumes a short position. The price agreed upon is called the delivery price, which is equal to the forward price at the time the contract is entered into.
The price of the underlying instrument, in whatever form, is paid before control of the instrument changes.

### future

A futures contract (sometimes called futures) is a standardized legal agreement to buy or sell something at a predetermined price at a specified time in the future, between parties not known to each other. The asset transacted is usually a commodity or financial instrument. The predetermined price the parties agree to buy and sell the asset for is known as the forward price. The specified time in the future—which is when delivery and payment occur—is known as the delivery date. Because it is a function of an underlying asset, a futures contract is a derivative product.

Contracts are negotiated at futures exchanges, which act as a marketplace between buyers and sellers. The buyer of a contract is said to be the long position holder and the selling party is said to be the short position holder.

### mtm_swap

### vanilla_swap

### xccy

A derivative contract, agreed between two counterparties, which specifies the nature of an exchange of payments benchmarked against two interest rate indexes denominated in two different currencies. It also specifies an initial exchange of notional currency in each different currency and the terms of that repayment of notional currency over the life of the swap.

The most common XCS, and that traded in interbank markets, is a mark-to-market (MTM) XCS, whereby notional exchanges are regularly made throughout the life of the swap according to FX rate fluctuations. This is done to maintain a swap whose MTM value remains neutral and does not become either a large asset or liability (due to FX rate fluctuations) throughout its life.

# collateral

```bash
├── residential_property
│   ├── co_op
│   ├── condo
│   ├── manufactured_house
│   ├── multifamily
│   │   ├── one_unit
│   │   ├── two_units
│   │   ├── three_units
│   │   └── four_units
│   ├── planned_unit_dev
│   ├── resi_mixed_use
│   ├── single_family
│   ├── townhouse
│   └── res_property_hr
├── farm
├── commercial_property
│   ├── healthcare
│   ├── hospitality
│   ├── industrial
│   ├── office
│   ├── retail
│   ├── warehouse
│   └── commercial_property_hr
├── immovable_property
├── guarantee
├── debenture
├── blanket_lien
├── life_policy
├── cash
├── security
├── trade_receivables
├── auto
│   ├── auto_other
│   ├── car
│   ├── convertible
│   ├── luxury
│   ├── sport
│   ├── suv
│   ├── truck
│   └── van
└── other
```

The collateral type defines the form of the collateral, such as property or other assets used to secure an obligation.

The [EC Collateral Directive][arrangement] states:

> The assets can be provided: either by transfer of full ownership from a collateral provider to a collateral taker; or by the transfer of possession from a collateral provider to a collateral taker under a security right (e.g. pledge, charge or lien), where the full ownership of the assets remains with the collateral provider.

### residential_property

Immovable property whose occupation is primarily for residential use. Specific regulatory definitions can be found below:

From EBA [Closing Real Estate Data Gaps](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32017Y0131%2801%29) Section 2 (1)(1)(38):

'Residential real estate' (RRE) means any immovable property located in the domestic territory, available for dwelling purposes, acquired, built or renovated by a private household and that is not qualified as a CRE property. If a property has a mixed use, it should be considered as different properties (based for example on the surface areas dedicated to each use) whenever it is feasible to make such breakdown; otherwise, the property can be classified according to its dominant use.

### co_op

A cooperative housing unit where residents own shares in a corporation that owns the building, rather than owning the actual unit. The corporation owns the building and each shareholder has the right to occupy a specific unit through a proprietary lease or occupancy agreement.

### condo

A condominium unit where the owner has exclusive ownership of the individual unit and shared ownership of common areas and facilities with other unit owners. The owner has a deed to their specific unit and pays fees for maintenance of common areas.

### manufactured_house

A factory-built home that is constructed to the federal Manufactured Home Construction and Safety Standards (HUD Code) and is permanently affixed to a foundation. These homes are built in a controlled factory environment and transported to the site in one or more sections.

### multifamily

Property composed of multiple residential dwellings.

### one_unit

A residential property containing exactly one dwelling unit. This includes single-family homes and other properties with one residential unit.

### two_units

A residential property containing exactly two dwelling units. This includes duplexes where each unit is typically occupied by a separate household.

### three_units

A residential property containing exactly three dwelling units. This includes triplexes where each unit is typically occupied by a separate household.

### four_units

A residential property containing exactly four dwelling units. This includes fourplexes where each unit is typically occupied by a separate household.

### planned_unit_dev

A planned unit development (PUD) is a type of residential development that combines different types of housing units and land uses within a single development. PUDs typically include a mix of single-family homes, townhouses, and condominiums, along with common areas and amenities.

### resi_mixed_use

A property that combines residential and non-residential uses, where the residential portion represents more than 50% of the total space. This includes properties with ground-floor commercial spaces and residential units above.

### single_family

A residential property designed for and occupied by a single family. This includes detached houses and other single-family dwellings.

### townhouse

A type of residential property that shares one or more walls with adjacent properties but has its own entrance and typically spans multiple floors. Townhouses are usually arranged in rows and may be part of a larger development.

### res_property_hr

Residential property collateral that does not provide the lender with an adequate level of security and may attract a higher risk weight, i.e. collateral that does not meet the necessary conditions on Article 124 (3) of CRR 575/2013.
As per Article 124 (3) of CRR 575/2013: In order to be eligible for the treatment laid down in Article 125(1), point (a), or Article 126(1), point (a), an exposure secured by an immovable property shall fulfil all of the following conditions:
(a) the immovable property securing the exposure meets any of the following conditions:
(i) the immovable property has been fully completed;
(ii) the immovable property is forest or agricultural land;
(iii) the lending is to a natural person and the immovable property is either a residential property under construction or it is land upon which a residential property is planned to be constructed where that plan has been legally approved by all relevant authorities, as applicable, concerned and where any of the following conditions is met:
– the property does not have more than four residential housing units and will be the primary residence of the obligor and the lending to the natural person is not indirectly financing ADC exposures;
– a central government, regional government or local authority or a public sector entity, exposures to which are treated in accordance with Articles 115(2) and 116(4), respectively, has the legal powers and ability to ensure that the property under construction will be finished within a reasonable time frame and is required to or has committed in a legally binding manner to do so where the construction would otherwise not be finished within a reasonable time frame. Alternatively, there is an equivalent legal mechanism to ensure that the property under construction is completed within a resonable timeframe;
(b) the exposure is secured by a first lien held by the institution on the immovable property, or the institution holds the first lien and any sequentially lower ranking lien on that property;
(c) the property value is not materially dependent upon the credit quality of the obligor;
(d) all the information required at origination of the exposure and for monitoring purposes is properly documented, including information on the ability of the obligor to repay and on the valuation of the property;
(e) the requirements set out in Article 208 are met and the valuation rules set out in Article 229(1) are complied with.
For the purposes of point (c), institutions may exclude situations where purely macro-economic factors affect both the value of the property and the performance of the obligor.

### commercial_property

Immovable property whose occupation is primarily for non-residential use (e.g. used for business activities and profit generation). Specific regulatory definitions can be found below:

From EBA [Closing Real Estate Data Gaps](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32017Y0131%2801%29) Section 2 (1)(1)(4):

'Commercial real estate' (CRE) means any income-producing real estate, either existing or under development, and excludes:

    (a) social housing;
    (b) property owned by end-users;
    (c) buy-to-let housing.

If a property has a mixed CRE and RRE use, it should be considered as different properties (based for example on the surface areas dedicated to each use) whenever it is feasible to make such breakdown; otherwise, the property can be classified according to its dominant use;

From [OSFI Financial Reporting Instructions: Data Definitions for BH](https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns/filing-financial-returns/financial-reporting-instructions?title=BH&field_industry_target_id=All&field_publication_type_target_id=All&field_return_target_id=All):

Completed retail, office/commercial, industrial, mixed use (with less than 50% residential), warehouse and special purpose properties with > 50% of the space leased/rented to tenants not related to the owner or affiliates.  Includes long term care facilities.

### commercial_property_hr

Commercial property collateral that does not provide the lender with an adequate level of security and may attract a higher risk weight, i.e. one or more of the conditions laid out in Article 126 (2) of CRR 275/2013 is not met. Also applies to collateral that does not meet the necessary conditions on Article 124 (3) of CRR 575/2013.
As per Article 126 (2) of CRR 275/2013:

> Institutions shall consider an exposure or any part of an exposure as fully and completely secured only if all the following conditions are met:
>
> > (a) the value of the property shall not materially depend upon the credit quality of the borrower. Institutions may exclude situations where purely macro-economic factors affect both the value of the property and the performance of the borrower from their determination of the materiality of such dependence;
> >
> > > (b) the risk of the borrower shall not materially depend upon the performance of the underlying property or project, but on the underlying capacity of the borrower to repay the debt from other sources, and as a consequence, the repayment of the facility shall not materially depend on any cash flow generated by the underlying property serving as collateral;
> > > (c) the requirements set out in Article 208 and the valuation rules set out in Article 229(1) are met; and
> > > (d) the 50 % risk weight unless otherwise provided under Article 124(2) shall be assigned to the part of the loan that does not exceed 50 % of the market value of the property or 60 % of the mortgage lending value unless otherwise provided under Article 124(2) of the property in question in those Member States that have laid down rigorous criteria for the assessment of the mortgage lending value in statutory or regulatory provisions.

For the purposes of this definition of commercial_property_hr, if the collateral does not meet condition (d) (e.g. has a loan-to-value ratio higher than 60%) but meets conditions (a) to (c), the collateral is not considered to be commercial_property_hr (which is allocated for those exposures with a RW of 100%) but is still classified as ordinary commercial_property collateral.
As per Article 124 (3) of CRR 575/2013: In order to be eligible for the treatment laid down in Article 125(1), point (a), or Article 126(1), point (a), an exposure secured by an immovable property shall fulfil all of the following conditions:
(a) the immovable property securing the exposure meets any of the following conditions:
(i) the immovable property has been fully completed;
(ii) the immovable property is forest or agricultural land;
(iii) the lending is to a natural person and the immovable property is either a residential property under construction or it is land upon which a residential property is planned to be constructed where that plan has been legally approved by all relevant authorities, as applicable, concerned and where any of the following conditions is met:
– the property does not have more than four residential housing units and will be the primary residence of the obligor and the lending to the natural person is not indirectly financing ADC exposures;
– a central government, regional government or local authority or a public sector entity, exposures to which are treated in accordance with Articles 115(2) and 116(4), respectively, has the legal powers and ability to ensure that the property under construction will be finished within a reasonable time frame and is required to or has committed in a legally binding manner to do so where the construction would otherwise not be finished within a reasonable time frame. Alternatively, there is an equivalent legal mechanism to ensure that the property under construction is completed within a resonable timeframe;
(b) the exposure is secured by a first lien held by the institution on the immovable property, or the institution holds the first lien and any sequentially lower ranking lien on that property;
(c) the property value is not materially dependent upon the credit quality of the obligor;
(d) all the information required at origination of the exposure and for monitoring purposes is properly documented, including information on the ability of the obligor to repay and on the valuation of the property;
(e) the requirements set out in Article 208 are met and the valuation rules set out in Article 229(1) are complied with.
For the purposes of point (c), institutions may exclude situations where purely macro-economic factors affect both the value of the property and the performance of the obligor.

### healthcare

Property used for medical or health-related services, including hospitals, medical campuses, assisted-living facilities, memory care facilities, and skilled-nursing or long-term care homes.

### hospitality

Property providing short-term accommodation or leisure services, including hotels, resorts, and gaming or entertainment facilities.

### industrial

Property used for manufacturing, assembly, research and development, or light industrial activities. Excludes properties primarily used for warehousing or logistics.

### office

Property used for administrative, professional, or medical office purposes.

### retail

Property used for the sale of goods or services to the public, including shopping centers, malls, high-street retail, and standalone stores.

### warehouse

Property used for storage, logistics, or distribution of goods.

### multifamily

Property composed of five or more residential dwellings.
[US Census Bureau definition][us-census-multifamily]:

> buildings with five units or more

[OSFI Financial Reporting Instructions: Data Definitions for BH](https://www.osfi-bsif.gc.ca/en/data-forms/reporting-returns/filing-financial-returns/financial-reporting-instructions?title=BH&field_industry_target_id=All&field_publication_type_target_id=All&field_return_target_id=All):

> Completed rental apartment buildings (> 4 units). Includes mixed use properties where residential space represents more than 50% of total space.

### immovable_property

As per Artcile 124(1) [CRR][crr], this identifies **immovable property**
collateral that cannot be classified as residential or commercial property.

### farm

Agricultural land and associated farm buildings pledged as security for an exposure. This is a property collateral category; it does not by itself identify livestock, crops or machinery pledged separately.

### guarantee

Credit protection provided by a third party undertaking to meet the debtor’s obligations if the debtor fails to do so. This is unfunded protection rather than a pledged physical asset. For regulatory eligibility requirements, see [CRR, Articles 213 and 215][collateral-guarantees].

### debenture

A debenture used to secure an exposure through a charge over a company’s assets, which may include fixed and floating charges. See [HMRC’s guidance on debentures][debenture-security]. This collateral usage refers to the security interest, rather than an unsecured debt instrument.

### blanket_lien

Collateral arrangement in which the lender holds a lien of equal seniority across substantially all of the borrower's unencumbered assets, providing recourse to those assets in the event of default.

### life_policy

From Article 212(2) [CRR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32013R0575), life insurance policies pledged as collateral will be considered if it meets certain criteria outlined in the article. These conditions include ,**but not limited to**, the credit institutions openly being assigned as the beneficiary and the life insurance company being notified of the pledge to the lending institution. Providing the conditions outlined in the article are met, the life insurance is eligble for use as collateral and the lender has a claim to some or all of the death benefit until the loan is repaid.

### cash
Cash deposited or pledged to secure an exposure. For cash on deposit with the lending institution as eligible financial collateral, see [CRR, Article 197(1)(a)][cash-collateral].

### security

This identifies that the piece of collateral used is a security, as mapped via the security schema and linked to the collateral schema using the collateral's `security_id` property.

### trade_receivables
Reference:  Trade receivables as defined in paragraph 85(c) of part 2 of Annex V to the
amended Implementing Regulation (EU) No 680/2014.
> Trade receivables includes loans granted on the basis of bills or other documents that give the right to receive the proceeds of transactions for the sale of goods or provision of services (i.e. on the basis of “trade credit” as defined in Annex A to Regulation (EU) No 549/2013)
This type of instrument includes all factoring and similar transactions, such as acceptances, outright purchase of trade receivables, forfaiting, discounting of invoices, bills of exchange, commercial papers and other claims, on the condition that the credit institution buys the trade receivables (both with and without recourse to the debtor).
Notably, accounts receivable stemming from sales of non-banking products by credit institutions are not trade receivables if the creditor has not bought them from a third party.

### auto

This identifies a motor vehicle (such as an automobile, truck, or other types of vehicles) that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### auto_other

This identifies any other motor vehicle not covered in other attributes that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### car

This identifies a standard passenger vehicle (sedan, coupe, hatchback) that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### convertible

This identifies a vehicle with a retractable roof for open-air or enclosed driving that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### luxury

This identifies a premium vehicle that offers high-end features, superior materials, advanced technology, and enhanced comfort that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### sport

This identifies a high-performance automobile typically designed with enhanced speed, acceleration, handling, and sporty aesthetics that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### suv

This identifies a sport utility vehicle combining on-road comfort and off-road capability that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### truck

This identifies a motor vehicle designed for transporting cargo that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### van

This identifies a box-like motor vehicle for passengers or cargo, including minivans and full-size vans that is pledged by a borrower as collateral to secure a loan. If the borrower defaults on the loan, the lender has the legal right to seize the vehicle and sell it to recover the outstanding debt.

### other

Collateral that does not fall within any of the collateral types above. Use a more specific type where the nature of the collateral is known and a corresponding category exists.

# Agreement

```bash
├── ema
├── gmra
│   ├── icma_1992
│   ├── icma_1995
│   ├── icma_2000
│   ├── icma_2011
│   └── other_gmra
├── gmsla
├── isda
│   ├── isda_1985
│   ├── isda_1986
│   ├── isda_1987
│   ├── isda_1992
│   ├── isda_2002
│   ├── drv
│   ├── fbf
│   │   └── afb
│   └── other_isda
├── right_to_set_off
└── other
```

### ema

The Euro Master Agreement - a master agreement for both domestic and cross-border transactions. The EMA should initially cover repurchase agreements as well as securities lending transactions.
https://www.ebf.eu/home/european-master-agreement-ema/

### gmra

From the [ICMA website][icma-web]:
Global Master Repurchase Agreement. Covers SFTs like repos, reverse repos, stock lending etc.
Since the early 1990s ICMA has devoted considerable resources to developing a standard master agreement for repo transactions in conjunction with the Securities Industry and Financial Markets Association (SIFMA). The first version of the GMRA was published in 1992 and followed by substantially revised versions in 1995, 2000 and 2011.

ICMA obtains and annually updates opinions from numerous jurisdictions worldwide on the GMRA 1995, 2000 and 2011 versions.

**The ERCC recently took a decision to discontinue coverage of the GMRA 1995 in the ICMA GMRA legal opinions from 2019 onwards. For further information contact legalhelpdesk@icmagroup.org**

### icma_1992

The 1992 version of the GMRA agreement.

### icma_1995

The 1995 version of the GMRA agreement.

### icma_2000

The 2000 version of the GMRA agreement.

### icma_2011

The 2011 version of the GMRA agreement.

### other_gmra

Any other repurchase agreement.

### gmsla

Global Master for Securities Lending Agreements
https://www.icmagroup.org/events/icma-workshop-repo-and-securities-lending-under-the-gmra-and-gmsla/

### isda

From [Investopedia][isda-investo]:

> An ISDA Master Agreement is the standard document regularly used to govern over-the-counter derivatives transactions. The agreement, which is published by the International Swaps and Derivatives Association (ISDA), outlines the terms to be applied to a derivatives transaction between two parties, typically a derivatives dealer and a counterparty. The ISDA Master Agreement itself is standard, but it is accompanied by a customized schedule and sometimes a credit support annex, both of which are signed by the two parties in a given transaction.

More info can be found from [ISDA][isda] itself.

### isda_1985

The 1985 version of the ISDA agreement.

### isda_1986

The 1986 version of the ISDA agreement.

### isda_1987

The 1987 version of the ISDA agreement.

### isda_1992

The 1992 version of the ISDA agreement.

### isda_2002

The 2002 version of the ISDA agreement.

### drv

German variation of ISDA - rahmenvertrag
https://www.mayerbrown.com/en/perspectives-events/blogs/2020/11/documenting-benchmark-transition-under-the-german-master-agreement-for-financial-derivatives-transactions

### fbf

Federation Bancaire Francaise - French variation of ISDA
https://www.fbf.fr/en/fbf-master-agreement-relating-to-transactions-on-forward-financial-instruments-published-on-february-5-2020-last-update-on-june-16-2020/

### afb

Association Francaise de Banques - ancestor of the FBF
https://theotcspace.com/knowledge_item/afb-agreement-federation-bancaire-francais-afba-fbf/

### other_isda

Any other ISDA agreement.

### right_to_set_off

This represents a legal agreement allowing deposits and loans with the same counterparty to be netted when reported on the balance assuming the entity intends to settle on a net basis.

### other

Any other agreement. If you use this a lot, get in touch, maybe we need more types!

---

# curve

The curve type represents different types of curves used for various financial calculations and risk assessments.

```bash
├── behavioural
├── rate
├── risk_rating
└── volatility
```

### behavioral
A curve representing behavioral patterns or characteristics, typically used for modeling customer behavior or other non-financial metrics.

### rate
A curve representing interest rates or other financial rates over time, commonly used for yield curves or forward rate curves.

### risk_rating
A curve representing credit risk ratings or scores over time, used for tracking changes in creditworthiness or risk assessment metrics. This type of curve is particularly useful for monitoring credit risk evolution and can include both numerical scores and categorical ratings.

### volatility
A curve representing volatility measures over time, typically used for options pricing and risk management.

---


# loan_cash_flow

### interest

A repayment that covers only the interest section of the loan, the principal borrowed amount in this case is left unchanged

### principal

A repayment that reduces the principal amount borrowed and does not include any interest component

# loan_transaction

```bash
├── acquisition
├── advance
├── capital_repayment
├── capitalisation
├── commitment
├── due
├── further_advance
├── interest
├── interest_repayment
├── other
├── received
├── recovery
├── sale
│   └── securitisation
└── write_off
    └── write_off_bankruptcy
```

### acquisition

The purchase of a loan from another lender

### advance

A loan amount sent to the borrower from the lender

### capital_repayment

A repayment that reduces the principal amount borrowed

### capitalisation

From F3.1 of [MLAR](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/crd-iv/mlar-notes-may-2022.pdf):

> By 'capitalisation' we mean a formal arrangement agreed with the borrower to add all or part of a borrower's arrears to the amount of outstanding principal (i.e. advance of principal including further advances less capital repayments received during the period of the loan) and then treating that amount of overall debt as the enlarged principal. This enlarged principal is then used as the basis for calculating future monthly payments over the remaining term of the loan.

### commitment

New commitments on accounts originated (or purchased) in the given month for the segment as of month-end. (based on the [FED Reporting Instructions for Capital Assesments][fed-capital-assesments]).

### due

From F6.1i of [MLAR](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/crd-iv/mlar-notes-may-2022.pdf):

> 'Payments due' means amounts due under normal commercial
> terms (and not the lesser amounts which may have been agreed
> as part of any temporary arrangement) fully to service the loans:
> that is the balances outstanding including insurance, fees and fines etc.

### further_advance

From the Annex of the PS22/19 FCA policy [statement](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/policy-statement/2019/ps2219.pdf):

> A "further advance" means a further loan to an existing borrower of
> the firm and which is secured on the same property/collateral, whether under a new loan contract, or by variation to an existing loan
> contract.

### interest

Interest due in line with loan conditions

### interest_repayment

A repayment that covers only the interest section of the loan, the principal borrowed amount in this case is left unchanged

### other

Any other loan transaction type

### received

From F6.1ii of [MLAR](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/crd-iv/mlar-notes-may-2022.pdf):

> Payments recieved should be limited to regular repayment of
> interest, capital and other sundry charges to the loan account,
> and should exclude abnormal repayments (e.g. sale proceeds
> of property in possession, and large lump sum repayment of
> part or all of the outstanding balance). The reasoning behind
> this is that excess payments on one or more arrears cases
> would otherwise have the effect of compensating for
> underpayment on other arrears cases and, as a result, give an
> overstated performance measure. Therefore, in compiling
> aggregate payment received figures (as part of the payment
> performance ratio) the contribution from an individual loan in
> arrears should be limited to no more than the 'payment due'
> amount.

### recovery

Loans in the segment that were previously charged-off, including recoveries on acquired loans/portfolios (based on the [FED Reporting Instructions for Capital Assesments][fed-capital-assesments]).

### sale

Sale of the loan

### securitisation

(Child of Sale) - The transfer of a loan to a SPV as part of a securitisation transaction

### write_off

From D1 of [MLAR](https://www.bankofengland.co.uk/-/media/boe/files/prudential-regulation/crd-iv/mlar-notes-may-2022.pdf):

This is the amount written off loan balances (and off provisions charged to the income and expenditure account) and is to be on a basis consistent with amounts shown in the firm's published accounts as 'written off' within the analysis of changes in loss provision.

The amount written off may arise for example from:

> sale of a property/collateral in possession where there is a shortfall; or
> a decision to write down the debt on a loan still on
> the books. This may arise where the firm has taken the view
> that it is certain that a loss will arise and that it is prudent to write down
> the debt rather than carry the full debt and an
> offsetting provision. Examples might include certain fraud cases, or where
>
> - arrangements have been reached with the borrower to reduce the debt repayable.

### write_off_bankruptcy

Loans in the segment that were charged-off due to bankruptcy during the reporting month (based on the [FED Reporting Instructions for Capital Assesments][fed-capital-assesments]).

---

[crr]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32013R0575
[card-fees]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=uriserv%3AOJ.L_.2015.123.01.0001.01.ENG
[emir]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32012R0648
[its-reporting]: https://eur-lex.europa.eu/eli/reg_impl/2021/451/oj
[eba-qa-2025-7316]: https://www.eba.europa.eu/single-rule-book-qa/qna/view/publicId/2025_7316
[lcr]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32015R0061
[mlar]: http://www.bankofengland.co.uk/pra/documents/regulatorydata/mlar/sup_chapter16_annex19bg_20120401.pdf
[sftr]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015R2365
[contributing]: https://github.com/suadelabs/fire/blob/master/CONTRIBUTING.md
[dpd]: http://eur-lex.europa.eu/LexUriServ/LexUriServ.do?uri=CELEX:31995L0046:en:HTML
[fca-indiv]: https://www.handbook.fca.org.uk/handbook/glossary/G3173.html
[fca-internet]: https://www.handbook.fca.org.uk/handbook/PERG/8/22.html
[mm-stat]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32014R1333
[mmf-prpposal]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A52013PC0615
[ecb-eurosystem-procedures]: https://www.ecb.europa.eu/ecb/legal/pdf/l_06920040308en00010085.pdf
[eur-savings-tax]: http://eur-lex.europa.eu/legal-content/EN/TXT/?qid=1477869014542&uri=CELEX:32003L0048
[exch-tax-info]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A32014L0107
[sme]: http://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003H0361
[sme-what]: http://ec.europa.eu/growth/smes/business-friendly-environment/sme-definition/index_en.htm
[deposit-broker-qa]: http://www.eba.europa.eu/single-rule-book-qa?p_p_id=questions_and_answers_WAR_questions_and_answersportlet&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&p_p_col_id=column-1&p_p_col_pos=1&p_p_col_count=2&_questions_and_answers_WAR_questions_and_answersportlet_jspPage=%2Fhtml%2Fquestions%2Fviewquestion.jsp&_questions_and_answers_WAR_questions_and_answersportlet_viewTab=1&_questions_and_answers_WAR_questions_and_answersportlet_questionId=1382163&_questions_and_answers_WAR_questions_and_answersportlet_statusSearch=1
[arrangement]: https://finance.ec.europa.eu/capital-markets-union-and-financial-markets/financial-markets/post-trade-services/financial-collateral-arrangements_en
[uk-isa]: http://www.legislation.gov.uk/uksi/1998/1870/contents/made
[end-date]: https://github.com/suadelabs/fire/blob/master/documentation/properties/end_date.md
[reg-d]: http://www.federalreserve.gov/boarddocs/supmanual/cch/int_depos.pdf
[eba-nsfr-report]: https://www.eba.europa.eu/publications-and-media/press-releases/eba-publishes-analysis-specific-aspects-net-stable-funding
[fca-covered-bond]: https://www.handbook.fca.org.uk/handbook/glossary/G2083.html
[ucits]: http://eur-lex.europa.eu/LexUriServ/LexUriServ.do?uri=OJ:L:2009:302:0032:0096:en:PDF
[eu-covered-bonds-info]: http://ec.europa.eu/finance/investment/legal_texts/index_en.htm
[sup-rep]: http://publications.europa.eu/resource/cellar/37c79802-fe90-11e3-831f-01aa75ed71a1.0006.03/DOC_1
[2013-549]: https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32013R0549
[sg-stat-boards]: https://www.sgdi.gov.sg/statutory-boards
[mmfr]: https://eur-lex.europa.eu/eli/reg/2017/1131/oj
[us-census-multifamily]: https://www.census.gov/construction/nrc/index.html
[icma-web]: http://dev.icmagroup.org/Regulatory-Policy-and-Market-Practice/repo-and-collateral-markets/legal-documentation/global-master-repurchase-agreement-gmra/
[isda-investo]: https://www.investopedia.com/terms/i/isda-master-agreement.asp
[isda]: https://isda.org
[ira]: https://www.law.cornell.edu/uscode/text/26/408
[cpfb-heloc-you-should-know]: https://files.consumerfinance.gov/f/201401_cfpb_booklet_heloc.pdf
[investopedia-heloc]: https://www.investopedia.com/mortgage/heloc/
[inv-co-act]: https://en.wikipedia.org/wiki/Investment_Company_Act_of_1940
[reits]: https://www.sec.gov/files/reits.pdf
[hedge-fund]: https://www.sec.gov/spotlight/hedgefunds/hedge-vaughn.htm
[hedge-fund2]: https://www.google.com/url?esrc=s&q=&rct=j&sa=U&url=https://www.sec.gov/files/ib_hedgefunds.pdf&ved=2ahUKEwjSgp-x-dn9AhVhoFwKHYbQDrMQFnoECAgQAg&usg=AOvVaw3y7wSB8gmaTml65eMxKBpD
[ecbexamples]: https://www.ecb.europa.eu/pub/pdf/other/ecb-boe_case_better_functioning_securitisation_marketen.pdf
[investopedia-education-loan]: https://www.investopedia.com/terms/e/education-loan.asp
[fed-capital-assesments]: https://www.federalreserve.gov/reportforms/forms/FR_Y-14Q20150331_i.pdf#page=22

[fha-projects]: https://www.hud.gov/program_offices/housing/mfh/progdesc
[hud235]: https://www.federalregister.gov/documents/2015/04/03/2015-07597/federal-housing-administration-fha-removal-of-section-235-home-ownership-program-regulations
[central-bank-facilities]: https://www.bankofengland.co.uk/sterling-monetary-framework/report-2019-21
[performance-bonds]: https://www.acquisition.gov/far/28.001#:~:text=Performance%20bond
[documentary-credit]: https://www.federalreserve.gov/econres/notes/feds-notes/trade-finance-activities-of-u-s-banks-what-the-data-can-tell-us-20260508.html
[standby-credit]: https://www.law.cornell.edu/cfr/text/12/337.2#a
[credit-definitions]: https://www.law.cornell.edu/cfr/text/12/3.2#:~:text=standby%20letter%20of%20credit
[sft-type-example]: https://github.com/SuadeLabs/fire/blob/master/documentation/properties/sft_type.md
[unfunded-participation]: https://disclosures.ifc.org/project-detail/SII/50370/gpc-urp
[warranty-definition]: https://www.acquisition.gov/far/2.101#:~:text=Warranty%20means
[collateral-guarantees]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0575#:~:text=Additional%20requirements%20for%20guarantees
[cash-collateral]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0575#:~:text=Cash%20on%20deposit
[debenture-security]: https://www.gov.uk/hmrc-internal-manuals/debt-management-and-banking/dmbm655260

[equity-sec-stocks]: https://www.investor.gov/introduction-investing/investing-basics/investment-products/stocks#:~:text=What%20kinds%20of%20stocks%20are%20there
[equity-crr-cet1]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0575#:~:text=Article%2028
[equity-tarp-cpp]: https://home.treasury.gov/news/press-releases/hp1207#:~:text=senior%20preferred%20shares
[equity-fed-preferred]: https://www.federalreserve.gov/frrs/regulations/iidefinition-of-qualifying-capital-for-the-risk-based-capital-ratio.htm#:~:text=Noncumulative%20and%20cumulative%20features
[equity-treasury-ally]: https://home.treasury.gov/news/press-releases/tg1014#:~:text=Mandatory%20Convertible%20Preferred
[equity-reit-preferred]: https://www.federalreserve.gov/apps/reportingforms/Download/DownloadAttachment?guid=cac26886-1dad-49d3-9799-dc937cee8907
[equity-ias32]: https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2022/issued/part-a/ias-32-financial-instruments-presentation.pdf?bypass=on
[equity-speculative]: https://www.bis.org/committees/bcbs/basel-framework/standard/cre/20/inforce/2023-01-01/published/2022-12-08#:~:text=20.58
[equity-fed-trups]: https://www.federalreserve.gov/frrs/regulations/iidefinition-of-qualifying-capital-for-the-risk-based-capital-ratio.htm#:~:text=Trust%20preferred%20securities%20are%20defined
[equity-main-index]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0575#:~:text=Article%20224
[equity-ciu-assets]: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32015R0061#:~:text=Article%2015
[equity-ias33]: https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2024/issued/part-a/ias-33-earnings-per-share.pdf?bypass=on
