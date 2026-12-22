---
layout:     property
title:      "balance"
schemas:    [account, derivative_cash_flow, derivative, loan, security]
---

# balance

---

The **balance** represents the contractual amount outstanding, deliverable or available at the given [**date**][date] as agreed in the terms of the financial product. The balance is sometimes referred to as the [face value][face] or [par value][par] of the product. 

More precisely, from an [IFRS 9][ifrs9] accounting point of view, the balance corresponds to the *gross carrying amount*, which is the *carrying amount* including *accrued interest* but before *impairment* and any *hedge accounting* has been taken into consideration in accordance with Appendix A:
> The amortised cost of a financial asset, before adjusting for
any loss allowance.

Effective interest rate (EIR) and other accounting adjustments are the exception: they are reported in [**other_accounting_adj**][oaa] and are not part of the balance.

#### What the balance includes

For the account, loan and security schemas:

| Component | In **balance**? | Also reported in |
|---|---|---|
| Principal outstanding | Yes | |
| Accrued interest | Yes | [**accrued_interest_balance**][aib] (loan) or [**accrued_interest**][ai] (account, security) |
| Interest that is due but unpaid | Yes | |
| Fees added to the principal (capitalised) | Yes | |
| Fees charged separately and not yet paid | No | [**fees**][fees] |
| Deferred fees | No | [**deferred_fees**][df] (loan) |
| Impairment / loss allowance | No, the balance is gross of impairment | [**impairment_amount**][imp] |
| Amounts written off | No, the balance is net of write-offs | [**cum_write_offs**][cwo] |
| EIR and other accounting adjustments | No | [**other_accounting_adj**][oaa] |

The accrued interest attribute identifies how much of the balance is accrued interest. It is not an additional amount, so the balance excluding accrued interest is **balance** minus **accrued_interest_balance** (or **accrued_interest**).

#### Example

A loan of 100,000.00 has an arrangement fee of 999.00 that is added to the loan. At the reporting date no principal has been repaid, 350.00 of interest has accrued and the loss allowance is 500.00:

| Attribute | Value | Calculation |
|---|---|---|
| **balance** | 10134900 | 100,000.00 + 999.00 + 350.00 |
| **accrued_interest_balance** | 35000 | already included in the balance |
| **impairment_amount** | 50000 | not deducted from the balance |

If the borrower instead owes the 999.00 fee separately, the **balance** is 10035000 and **fees** is 99900.

This is a *monetary type* and as [it is impossible to squeeze infinitely many Real numbers into a finite number of bits][floats], we represent monetary types as integer numbers of cents/pence to reduce potential rounding errors. So $10.35 becomes 1035.
Don't forget to divide by 100 (or the relevant minor unit denomination) when presenting information to a user. The relevant minor unit denomination should be determined from the currency's corresponding ['E'][E] value.


---

[date]: https://github.com/suadelabs/fire/blob/master/documentation/properties/date.md
[face]: https://en.wikipedia.org/wiki/Face_value
[par]: https://en.wikipedia.org/wiki/Par_value
[floats]: https://en.wikipedia.org/wiki/Floating_point#Accuracy_problems
[E]: https://en.wikipedia.org/wiki/ISO_4217#Active_codes
[ai]: https://github.com/suadelabs/fire/blob/master/documentation/properties/accrued_interest.md
[aib]: https://github.com/suadelabs/fire/blob/master/documentation/properties/accrued_interest_balance.md
[fees]: https://github.com/suadelabs/fire/blob/master/documentation/properties/fees.md
[df]: https://github.com/suadelabs/fire/blob/master/documentation/properties/deferred_fees.md
[imp]: https://github.com/suadelabs/fire/blob/master/documentation/properties/impairment_amount.md
[cwo]: https://github.com/suadelabs/fire/blob/master/documentation/properties/cum_write_offs.md
[oaa]: https://github.com/suadelabs/fire/blob/master/documentation/properties/other_accounting_adj.md
[ifrs9]: https://www.iasplus.com/en-gb/standards/ifrs-en-gb/ifrs9
