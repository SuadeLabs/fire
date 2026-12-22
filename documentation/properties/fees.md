---
layout:		property
title:		"fees"
schemas:	[loan, security, account]
---

# fees

**fees** represents the associated amounts due surrounding a loan that need to be considered, for example when calculating current LTV.

Report here fees that have been charged and are still outstanding, but have not been added to the principal. These fees are not part of the [**balance**](https://github.com/suadelabs/fire/blob/master/documentation/properties/balance.md). Once a fee has been added to the principal (capitalised), it is part of the **balance** and should not also be reported in **fees**.

This is a *monetary type* and as [it is impossible to squeeze infinitely many Real numbers into a finite number of bits][floats], we represent monetary types as integer numbers of cents/pence to reduce potential rounding errors. So $10.35 becomes 1035.
Don't forget to divide by 100 (or the relevant minor unit denomination) when presenting information to a user. The relevant minor unit denomination should be determined from the currency's corresponding ['E'][E] value.

References: [Rolling-up of fees, FCA Handbook][fca-fees]

---

[fca-fees]:  https://www.handbook.fca.org.uk/handbook/MCOB/4/6A.html
