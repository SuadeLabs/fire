---
layout: readme
title: FIRE data examples
---

The following are examples of financial products, balance-sheet positions, and profit-and-loss accounts represented in the FIRE data format.

- [Individual element examples](#individual-element-examples)
  - [Account examples](#account-examples)
    - [Account netted asset all sectors](#account-netted-asset-all-sectors)
    - [Account netted liability all sectors](#account-netted-liability-all-sectors)
    - [Account plain all sectors](#account-plain-all-sectors)
    - [Admin expenses](#admin-expenses)
    - [Amortisation account](#amortisation-account)
    - [Current account](#current-account)
    - [Deferred tax asset account](#deferred-tax-asset-account)
    - [Defined benefit reserve accounts](#defined-benefit-reserve-accounts)
    - [Deposit and hedge ledger accounts](#deposit-and-hedge-ledger-accounts)
    - [Deposit customer types](#deposit-customer-types)
    - [Depreciation IT cost account](#depreciation-it-cost-account)
    - [Dividend income no type account](#dividend-income-no-type-account)
    - [Equity and reserve accounts](#equity-and-reserve-accounts)
    - [Financial corporation deposit](#financial-corporation-deposit)
    - [Intangible assets](#intangible-assets)
    - [Investment property account](#investment-property-account)
    - [Liability AC other financial](#liability-ac-other-financial)
    - [Liability other financial](#liability-other-financial)
    - [Liability other off balance sheet accounts](#liability-other-off-balance-sheet-accounts)
    - [Liability other staff accounts](#liability-other-staff-accounts)
    - [Liability provisions legal and tax](#liability-provisions-legal-and-tax)
    - [Liability provisions pensions](#liability-provisions-pensions)
    - [Liability tax deferred](#liability-tax-deferred)
    - [Netted liability accounts](#netted-liability-accounts)
    - [Netted overdraft and tax asset accounts](#netted-overdraft-and-tax-asset-accounts)
    - [Non operational deposits](#non-operational-deposits)
    - [Off balance sheet overdraft](#off-balance-sheet-overdraft)
    - [Other asset account](#other-asset-account)
    - [Overdraft account](#overdraft-account)
    - [Overdraft account accounting treatments](#overdraft-account-accounting-treatments)
    - [P&L admin expenses other than staff](#pl-admin-expenses-other-than-staff)
    - [P&L amortisation depreciation](#pl-amortisation-depreciation)
    - [P&L derecognition](#pl-derecognition)
    - [P&L derecognition amortised cost liabilities](#pl-derecognition-amortised-cost-liabilities)
    - [P&L dividend income](#pl-dividend-income)
    - [P&L fee expense](#pl-fee-expense)
    - [P&L fee income](#pl-fee-income)
    - [P&L FX dealing revenue](#pl-fx-dealing-revenue)
    - [P&L hedge accounting gains losses](#pl-hedge-accounting-gains-losses)
    - [P&L hedge accounting interest](#pl-hedge-accounting-interest)
    - [P&L held for sale](#pl-held-for-sale)
    - [P&L held for trading interest](#pl-held-for-trading-interest)
    - [P&L impairment](#pl-impairment)
    - [P&L impairment investment property](#pl-impairment-investment-property)
    - [P&L impairment PPE](#pl-impairment-ppe)
    - [P&L interest expense](#pl-interest-expense)
    - [P&L interest expense assets](#pl-interest-expense-assets)
    - [P&L interest income accounts](#pl-interest-income-accounts)
    - [P&L interest income liabilities](#pl-interest-income-liabilities)
    - [P&L interest income other assets](#pl-interest-income-other-assets)
    - [P&L negative goodwill](#pl-negative-goodwill)
    - [P&L non financial dealing revenue](#pl-non-financial-dealing-revenue)
    - [P&L other operating](#pl-other-operating)
    - [P&L provisions other](#pl-provisions-other)
    - [P&L remeasurement](#pl-remeasurement)
    - [P&L resolution funds](#pl-resolution-funds)
    - [P&L staff expenses](#pl-staff-expenses)
    - [P&L tax continuing operations](#pl-tax-continuing-operations)
    - [PPE and held for sale accounts](#ppe-and-held-for-sale-accounts)
    - [Prepayments staff account](#prepayments-staff-account)
    - [Provisions accounts](#provisions-accounts)
    - [Retail stable deposit](#retail-stable-deposit)
    - [Retained earnings](#retained-earnings)
    - [Savings account with 30-day notice](#savings-account-with-30-day-notice)
    - [Tax accounts](#tax-accounts)
  - [Loan examples](#loan-examples)
    - [Buy to let construct loans](#buy-to-let-construct-loans)
    - [Collateralised loans](#collateralised-loans)
    - [Commercial mortgage](#commercial-mortgage)
    - [Liability netted loans](#liability-netted-loans)
    - [Liability other loan and security](#liability-other-loan-and-security)
    - [Buy-to-let credit facility](#buy-to-let-credit-facility)
    - [Loan accounting treatments](#loan-accounting-treatments)
    - [Loan maturity types](#loan-maturity-types)
    - [Loan netted agreements](#loan-netted-agreements)
    - [Loan netted asset all sectors](#loan-netted-asset-all-sectors)
    - [Loan plain all sectors](#loan-plain-all-sectors)
    - [Non-trading corporate loan](#non-trading-corporate-loan)
    - [Nostro loan counterparties](#nostro-loan-counterparties)
    - [SA credit protection financial collateral](#sa-credit-protection-financial-collateral)
    - [SA credit protection guarantees](#sa-credit-protection-guarantees)
    - [SA CRR3 exposures](#sa-crr3-exposures)
    - [SA CRR3 off balance sheet CCF by risk weight](#sa-crr3-off-balance-sheet-ccf-by-risk-weight)
    - [SA CRR3 risk weight loans](#sa-crr3-risk-weight-loans)
    - [SA CRR3 SME and central bank credit protection](#sa-crr3-sme-and-central-bank-credit-protection)
    - [SA exposure class defaulted loans](#sa-exposure-class-defaulted-loans)
    - [SA exposure class loans](#sa-exposure-class-loans)
    - [SA off balance sheet CCF](#sa-off-balance-sheet-ccf)
    - [Undrawn committed loan](#undrawn-committed-loan)
    - [Undrawn committed mortgage](#undrawn-committed-mortgage)
    - [Undrawn loan to wholesale](#undrawn-loan-to-wholesale)
  - [Derivative examples](#derivative-examples)
    - [CDS index](#cds-index)
    - [CDS single name](#cds-single-name)
    - [Derivative hedging and AFS](#derivative-hedging-and-afs)
    - [Equity derivative FV OCI](#equity-derivative-fv-oci)
    - [Futures bond and IR](#futures-bond-and-ir)
    - [Interest rate swap](#interest-rate-swap)
    - [Liability derivatives](#liability-derivatives)
    - [QCCP cleared SFT derivative](#qccp-cleared-sft-derivative)
    - [SA CRR3 counterparty credit risk by risk weight](#sa-crr3-counterparty-credit-risk-by-risk-weight)
    - [Unsettled derivatives past due](#unsettled-derivatives-past-due)
  - [Security examples](#security-examples)
    - [ABS securities](#abs-securities)
    - [Bank guarantee issued](#bank-guarantee-issued)
    - [Bill of exchange](#bill-of-exchange)
    - [Cash on hand](#cash-on-hand)
    - [Collateral cash margin](#collateral-cash-margin)
    - [Collateral initial margin bond posted](#collateral-initial-margin-bond-posted)
    - [Debt security accounting treatments](#debt-security-accounting-treatments)
    - [Debt security issuer types](#debt-security-issuer-types)
    - [Dividend from equity](#dividend-from-equity)
    - [Equity accounting treatments](#equity-accounting-treatments)
    - [Equity securities](#equity-securities)
    - [Equity security other purpose](#equity-security-other-purpose)
    - [Investment in subsidiary](#investment-in-subsidiary)
    - [Letter of credit](#letter-of-credit)
    - [Liability AC deposit securities](#liability-ac-deposit-securities)
    - [Liability debt issued](#liability-debt-issued)
    - [Liability deposit securities](#liability-deposit-securities)
    - [Liability financial guarantee given](#liability-financial-guarantee-given)
    - [Liability HFT short position](#liability-hft-short-position)
    - [Outright debt security](#outright-debt-security)
    - [Revaluation reserve security](#revaluation-reserve-security)
    - [SA CRR3 defaulted equity](#sa-crr3-defaulted-equity)
    - [SA CRR3 equity risk weights](#sa-crr3-equity-risk-weights)
    - [SA exposure class securities](#sa-exposure-class-securities)
    - [SA risk weight CQS bonds](#sa-risk-weight-cqs-bonds)
    - [Securitisation investor SA trading book](#securitisation-investor-sa-trading-book)
    - [Securitisation investor SA tranches](#securitisation-investor-sa-tranches)
    - [Security all sectors](#security-all-sectors)
    - [Security cash receivable FV mandatorily](#security-cash-receivable-fv-mandatorily)
    - [Security other than shares](#security-other-than-shares)
    - [Subordinated debt](#subordinated-debt)
    - [Unsettled securities past due](#unsettled-securities-past-due)

## Individual element examples
### Account examples
#### Account netted asset all sectors
Overdraft asset accounts measured at fair value through profit or loss subject to right-of-set-off netting agreements across customer sectors.
```json
{{#include account_netted_asset_all_sectors.json:5:}}
```
#### Account netted liability all sectors
Deposit liability accounts measured at fair value through profit or loss netted against overdraft balances for the same counterparty under right-of-set-off agreements across customer sectors.
```json
{{#include account_netted_liability_all_sectors.json:5:}}
```
#### Account plain all sectors
Unnetted overdraft asset accounts without an explicit account type, measured at fair value through profit or loss across customer sectors.
```json
{{#include account_plain_all_sectors.json:5:}}
```
#### Admin expenses
Recurring monthly administrative expense account.
```json
{{#include admin_expenses.json:5:}}
```
#### Amortisation account
Accumulated amortisation account for intangible assets.
```json
{{#include amortisation_account.json:5:}}
```
#### Current account
Transactional retail current account with funds available on demand and partial deposit guarantee coverage.
```json
{{#include current_account.json:5:}}
```
#### Deferred tax asset account
On-balance-sheet deferred tax asset account.
```json
{{#include deferred_tax_asset_account.json:5:}}
```
#### Defined benefit reserve accounts
Equity reserve accounts capturing actuarial remeasurement gains and losses on defined benefit pension plans.
```json
{{#include defined_benefit_reserve_accounts.json:5:}}
```
#### Deposit and hedge ledger accounts
Deposit liability accounts across amortised cost, fair value through profit or loss, and held-for-trading treatments, alongside cash flow and liability fair value hedge adjustment ledger accounts.
```json
{{#include deposit_and_hedge_ledger_accounts.json:5:}}
```
#### Deposit customer types
Non-operational deposit from a credit institution and retail sight deposit from a natural person.
```json
{{#include deposit_customer_types.json:5:}}
```
#### Depreciation IT cost account
Accumulated depreciation account for computer hardware and IT equipment.
```json
{{#include depreciation_it_cost_account.json:5:}}
```
#### Dividend income no type account
Dividend income ledger account without an explicit account type, recognised in retained earnings.
```json
{{#include dividend_income_no_type_account.json:5:}}
```
#### Equity and reserve accounts
Shareholders' equity and reserve accounts including share premium, cash flow hedge reserve, FX translation reserve, net investment hedge reserve, tangible held-for-sale reserve, other reserves, and interim dividends.
```json
{{#include equity_and_reserve_accounts.json:5:}}
```
#### Financial corporation deposit
Transactional current account deposit placed by a non-bank financial corporation.
```json
{{#include financial_corporation.json:5:}}
```
#### Intangible assets
On-balance-sheet goodwill and other intangible asset accounts.
```json
{{#include intangible_assets.json:5:}}
```
#### Investment property account
Tangible investment property held by the institution.
```json
{{#include investment_property_account.json:5:}}
```
#### Liability AC other financial
Other financial liabilities measured at amortised cost, including sundry payable accounts, overpaid and finance-lease loans, unmatched repos, and broker settlement payables.
```json
{{#include liability_ac_other_financial.json:5:}}
```
#### Liability other financial
Other financial liabilities designated at fair value through profit or loss and held for trading across sundry accounts, loans, finance leases, and reverse repo collateral legs.
```json
{{#include liability_other_financial.json:5:}}
```
#### Liability other off balance sheet accounts
Off-balance-sheet and intra-group internal sundry, staff, suspense, and trade payable liability accounts.
```json
{{#include liability_other_off_balance_sheet_accounts.json:5:}}
```
#### Liability other staff accounts
Off-balance-sheet and intra-group staff-cost payable and suspense liability accounts.
```json
{{#include liability_other_staff_accounts.json:5:}}
```
#### Liability provisions legal and tax
Balance-sheet provision accounts for pending legal proceedings and tax litigation.
```json
{{#include liability_provisions_legal_and_tax.json:5:}}
```
#### Liability provisions pensions
Balance-sheet provision accounts for defined benefit pension and post-employment obligations.
```json
{{#include liability_provisions_pensions.json:5:}}
```
#### Liability tax deferred
On-balance-sheet deferred tax liability account.
```json
{{#include liability_tax_deferred.json:5:}}
```
#### Netted liability accounts
Deposit, overdraft, and current tax accounts subject to right-of-set-off netting agreements across amortised cost, fair value through profit or loss, and held-for-trading treatments.
```json
{{#include netted_liability_accounts.json:5:}}
```
#### Netted overdraft and tax asset accounts
Netted overdraft asset accounts (amortised cost and held for trading) and netted current tax asset accounts under right-of-set-off agreements.
```json
{{#include netted_overdraft_and_tax_asset_accounts.json:5:}}
```
#### Non operational deposits
Non-operational corporate current account deposit fully covered by a deposit guarantee scheme.
```json
{{#include non_operational_deposits.json:5:}}
```
#### Off balance sheet overdraft
Undrawn off-balance-sheet committed overdraft facility.
```json
{{#include off_balance_sheet_overdraft.json:5:}}
```
#### Other asset account
General ledger sundry asset account.
```json
{{#include other_asset_account.json:5:}}
```
#### Overdraft account
Drawn corporate current account overdraft with an established credit limit.
```json
{{#include overdraft_account.json:5:}}
```
#### Overdraft account accounting treatments
Drawn overdraft accounts measured mandatorily at fair value through profit or loss, at fair value through OCI, and held for trading.
```json
{{#include overdraft_account_accounting_treatments.json:5:}}
```
#### P&L admin expenses other than staff
Non-staff administrative and general operating expense accounts across rent, IT, marketing, consulting, legal, and office cost purposes.
```json
{{#include pnl_admin_expenses_other_than_staff.json:5:}}
```
#### P&L amortisation depreciation
Profit and loss amortisation and depreciation expense accounts for intangible assets, investment property, and property, plant, and equipment.
```json
{{#include pnl_amortisation_depreciation.json:5:}}
```
#### P&L derecognition
Profit and loss gain and loss accounts arising from derecognition of financial assets measured at amortised cost and fair value through OCI.
```json
{{#include pnl_derecognition.json:5:}}
```
#### P&L derecognition amortised cost liabilities
Profit and loss gain and loss accounts on derecognition of financial liabilities measured at amortised cost.
```json
{{#include pnl_derecognition_amortised_cost_liabilities.json:5:}}
```
#### P&L dividend income
Dividend income profit and loss accounts from equity instruments held for trading, mandatorily at fair value through profit or loss, and at fair value through OCI.
```json
{{#include pnl_dividend_income.json:5:}}
```
#### P&L fee expense
Fee and commission expense profit and loss accounts.
```json
{{#include pnl_fee_expense.json:5:}}
```
#### P&L fee income
Fee and commission income profit and loss accounts.
```json
{{#include pnl_fee_income.json:5:}}
```
#### P&L FX dealing revenue
Foreign exchange dealing revenue and exchange-difference profit and loss accounts.
```json
{{#include pnl_fx_dealing_revenue.json:5:}}
```
#### P&L hedge accounting gains losses
Profit and loss accounts for fair value, cash flow, and net investment hedge accounting gains, losses, and ineffectiveness.
```json
{{#include pnl_hedge_accounting_gains_losses.json:5:}}
```
#### P&L hedge accounting interest
Interest income and interest expense profit and loss accounts from hedging instruments.
```json
{{#include pnl_hedge_accounting_interest.json:5:}}
```
#### P&L held for sale
Profit and loss income and expense accounts from non-current assets and disposal groups classified as held for sale.
```json
{{#include pnl_held_for_sale.json:5:}}
```
#### P&L held for trading interest
Interest income and interest expense profit and loss accounts on held-for-trading financial instruments.
```json
{{#include pnl_held_for_trading_interest.json:5:}}
```
#### P&L impairment
Impairment charge and reversal profit and loss accounts for amortised cost assets, FVOCI assets, goodwill, and intangible assets.
```json
{{#include pnl_impairment.json:5:}}
```
#### P&L impairment investment property
Impairment profit and loss accounts for investment property measured under the cost model.
```json
{{#include pnl_impairment_investment_property.json:5:}}
```
#### P&L impairment PPE
Impairment profit and loss accounts for property, plant, and equipment measured under the cost model.
```json
{{#include pnl_impairment_ppe.json:5:}}
```
#### P&L interest expense
Interest expense profit and loss accounts on financial liabilities measured at amortised cost, designated at fair value through profit or loss, and other liabilities.
```json
{{#include pnl_interest_expense.json:5:}}
```
#### P&L interest expense assets
Negative-rate interest expense profit and loss accounts arising on financial assets.
```json
{{#include pnl_interest_expense_assets.json:5:}}
```
#### P&L interest income accounts
Interest income profit and loss accounts across amortised cost, mandatorily at fair value through profit or loss, designated at fair value through profit or loss, and FVOCI assets.
```json
{{#include pnl_interest_income_accounts.json:5:}}
```
#### P&L interest income liabilities
Negative-rate interest income profit and loss accounts arising on financial liabilities.
```json
{{#include pnl_interest_income_liabilities.json:5:}}
```
#### P&L interest income other assets
Interest income profit and loss accounts on other non-lending assets.
```json
{{#include pnl_interest_income_other_assets.json:5:}}
```
#### P&L negative goodwill
Negative goodwill gain accounts recognised in profit or loss from bargain purchases and goodwill adjustments.
```json
{{#include pnl_negative_goodwill.json:5:}}
```
#### P&L non financial dealing revenue
Profit and loss gain and loss accounts on derecognition of non-financial assets.
```json
{{#include pnl_non_financial_dealing_revenue.json:5:}}
```
#### P&L other operating
Other operating income and operating expense profit and loss accounts.
```json
{{#include pnl_other_operating.json:5:}}
```
#### P&L provisions other
Profit and loss charge and release accounts for general and other provisions.
```json
{{#include pnl_provisions_other.json:5:}}
```
#### P&L remeasurement
Fair value remeasurement gain and loss accounts for instruments held for trading, designated at fair value through profit or loss, and mandatorily at fair value through profit or loss.
```json
{{#include pnl_remeasurement.json:5:}}
```
#### P&L resolution funds
Cash contribution and provision expense accounts for resolution funds and deposit guarantee schemes.
```json
{{#include pnl_resolution_funds.json:5:}}
```
#### P&L staff expenses
Recurring salary and regular wage staff expense accounts.
```json
{{#include pnl_staff_expenses.json:5:}}
```
#### P&L tax continuing operations
Income tax expense and credit accounts from continuing operations.
```json
{{#include pnl_tax_continuing_operations.json:5:}}
```
#### PPE and held for sale accounts
Property, plant, and equipment (PPE) and tangible non-current assets held for sale.
```json
{{#include ppe_and_held_for_sale_accounts.json:5:}}
```
#### Prepayments staff account
Staff-related prepayment and accrued liability account.
```json
{{#include prepayments_staff_account.json:5:}}
```
#### Provisions accounts
Balance-sheet and profit-and-loss provision accounts covering loan commitments, employee benefits, restructuring, and other obligations.
```json
{{#include provisions_accounts.json:5:}}
```
#### Retail stable deposit
Retail current account deposits from natural persons demonstrating established customer relationships, multiple product holdings, and long-term tenure.
```json
{{#include retail_stable_deposit.json:5:}}
```
#### Retained earnings
Retained earnings equity account.
```json
{{#include retained_earnings.json:5:}}
```
#### Savings account with 30-day notice
Retail savings deposit account subject to a 30-day withdrawal notice period.
```json
{{#include savings_account_with_30days_notice.json:5:}}
```
#### Tax accounts
On-balance-sheet current tax asset and current tax liability accounts.
```json
{{#include tax_accounts.json:5:}}
```
### Loan examples
#### Buy to let construct loans
Residential mortgage loans originated for buy-to-let and property construction purposes, secured by residential real estate collateral.
```json
{{#include buy_to_let_construct_loans.json:5:}}
```
#### Collateralised loans
Residential house-purchase mortgage loan to a natural person secured by residential property collateral.
```json
{{#include collateralised_loans.json:5:}}
```
#### Commercial mortgage
Performing commercial mortgage loan to a corporate borrower.
```json
{{#include commercial.json:5:}}
```
#### Liability netted loans
Netted loan asset and liability positions under right-of-set-off agreements across amortised cost, designated fair value through profit or loss, and held-for-trading treatments.
```json
{{#include liability_netted_loans.json:5:}}
```
#### Liability other loan and security
Unclassified loan and security liabilities without a financial instrument measurement category.
```json
{{#include liability_other_loan_and_security.json:5:}}
```
#### Buy-to-let credit facility
Variable-rate quarterly amortising buy-to-let credit facility to a natural person.
```json
{{#include loan.json:5:}}
```
#### Loan accounting treatments
Corporate and retail loans across available-for-sale, mandatorily at fair value through profit or loss, fair value through OCI, and held-for-trading accounting treatments.
```json
{{#include loan_accounting_treatments.json:5:}}
```
#### Loan maturity types
Fixed-maturity term loan and open-maturity revolving loan to financial counterparties.
```json
{{#include loan_maturity_types.json:5:}}
```
#### Loan netted agreements
Asset and liability loans subject to enforceable right-of-set-off netting agreements at amortised cost and held for trading.
```json
{{#include loan_netted_agreements.json:5:}}
```
#### Loan netted asset all sectors
Loans designated at fair value through profit or loss under right-of-set-off netting agreements across customer sectors.
```json
{{#include loan_netted_asset_all_sectors.json:5:}}
```
#### Loan plain all sectors
Unnetted loans designated at fair value through profit or loss across customer sectors.
```json
{{#include loan_plain_all_sectors.json:5:}}
```
#### Non-trading corporate loan
Non-performing fair-value loan to a non-financial corporate borrower.
```json
{{#include non_trading_non_fin_corp_loan.json:5:}}
```
#### Nostro loan counterparties
On-demand nostro balances held with a central bank, a multilateral development bank, and a credit institution.
```json
{{#include nostro_loan_counterparties.json:5:}}
```
#### SA credit protection financial collateral
Corporate and retail loans secured by pledged cash and government/corporate debt securities eligible as funded financial collateral.
```json
{{#include sa_credit_protection_financial_collateral.json:5:}}
```
#### SA credit protection guarantees
Corporate and retail loans backed by unfunded guarantees from central government, credit institution, and corporate guarantors.
```json
{{#include sa_credit_protection_guarantees.json:5:}}
```
#### SA CRR3 exposures
Income-producing real estate (commercial and residential IPRE, on- and off-balance-sheet across loan-to-value tiers) and SME mortgage loans secured by property collateral.
```json
{{#include sa_crr3_exposures.json:5:}}
```
#### SA CRR3 off balance sheet CCF by risk weight
Committed off-balance-sheet loan facilities across credit conversion factors (0% to 100%) to rated corporates, SCRA/rated institutions, central government, retail revolving borrowers, and specialised lending counterparties.
```json
{{#include sa_crr3_off_balance_sheet_ccf_by_risk_weight.json:5:}}
```
#### SA CRR3 risk weight loans
Banking-book loans covering rated and SCRA-graded institutions, central bank, project finance specialised lending, retail revolving credit in arrears, and commercial real estate secured loans.
```json
{{#include sa_crr3_risk_weight_loans.json:5:}}
```
#### SA CRR3 SME and central bank credit protection
SME, corporate, and central bank on- and off-balance-sheet loans backed by institution/central-bank guarantees and pledged cash or government bond collateral.
```json
{{#include sa_crr3_sme_central_bank_credit_protection.json:5:}}
```
#### SA exposure class defaulted loans
Defaulted banking-book loans with specific credit risk adjustments across sovereign, public sector, institution, corporate, SME, and retail counterparties.
```json
{{#include sa_exposure_class_defaulted_loans.json:5:}}
```
#### SA exposure class loans
Standardised banking-book loans comprising a residential mortgage secured by residential property, an unsecured retail SME loan, and a defaulted corporate loan.
```json
{{#include sa_exposure_class_loans.json:5:}}
```
#### SA off balance sheet CCF
Committed off-balance-sheet credit facilities with 0%, 20%, 50%, and 100% credit conversion factors across corporate, institution, retail, and central government borrowers.
```json
{{#include sa_off_balance_sheet_ccf.json:5:}}
```
#### Undrawn committed loan
Committed undrawn corporate credit facility held off balance sheet.
```json
{{#include undrawn_committed_loan.json:5:}}
```
#### Undrawn committed mortgage
Committed undrawn residential mortgage offer held off balance sheet prior to drawdown.
```json
{{#include undrawn_committed_mortgage.json:5:}}
```
#### Undrawn loan to wholesale
Unsecured committed undrawn credit facility extended to a wholesale corporate customer.
```json
{{#include undrawn_loan_to_wholesale.json:5:}}
```
### Derivative examples
#### CDS index
Credit default swap (CDS) referencing a multi-name corporate credit index under an ISDA master netting agreement.
```json
{{#include cds_index.json:5:}}
```
#### CDS single name
Five-year single-name credit default swap (CDS) referencing an investment-grade corporate bond under an ISDA master netting agreement.
```json
{{#include cds_single_name.json:5:}}
```
#### Derivative hedging and AFS
Interest rate swap designated in a hedging relationship and an available-for-sale interest rate swap asset.
```json
{{#include derivative_hedging_and_afs.json:5:}}
```
#### Equity derivative FV OCI
Equity derivative asset measured at fair value through other comprehensive income (FVOCI) with accumulated fair value changes.
```json
{{#include equity_derivative_fv_oci.json:5:}}
```
#### Futures bond and IR
Exchange-traded government bond future and three-month EURIBOR interest rate future cleared through a CCP.
```json
{{#include futures_bond_and_ir.json:5:}}
```
#### Interest rate swap
Ten-year fixed-for-floating EUR interest rate swap represented as paired fixed and floating legs linked by deal_id under an ISDA master netting agreement.
```json
{{#include interest_rate_swap.json:5:}}
```
#### Liability derivatives
Derivative liabilities held for trading and designated as hedging instruments.
```json
{{#include liability_derivatives.json:5:}}
```
#### QCCP cleared SFT derivative
Reverse repo, repo (cash and collateral legs), and single-name credit default swap cleared with a qualifying central counterparty (QCCP).
```json
{{#include qccp_cleared_sft_derivative.json:5:}}
```
#### SA CRR3 counterparty credit risk by risk weight
Reverse repos (cash and collateral legs) and single-name credit default swaps across corporate, credit institution, and central government counterparties of varying credit quality steps.
```json
{{#include sa_crr3_counterparty_credit_risk_by_risk_weight.json:5:}}
```
#### Unsettled derivatives past due
Unsettled foreign exchange forward contracts past their settlement value date in the banking book and trading book.
```json
{{#include unsettled_derivatives_past_due.json:5:}}
```
### Security examples
#### ABS securities
Asset-backed securities held in the banking book across auto loan ABS, consumer ABS, and residential mortgage-backed security (RMBS) types.
```json
{{#include abs_securities.json:5:}}
```
#### Bank guarantee issued
Off-balance-sheet financial guarantee issued by the reporting institution on behalf of a corporate customer.
```json
{{#include bank_guarantee_issued.json:5:}}
```
#### Bill of exchange
Short-term bill of exchange held as a debt security, used to finance trade receivables.
```json
{{#include bill_of_exchange.json:5:}}
```
#### Cash on hand
Physical banknotes and coins held in vault as a cash asset security.
```json
{{#include cash_on_hand.json:5:}}
```
#### Collateral cash margin
Cash initial margin and variation margin posted to a bank and a qualifying central counterparty (QCCP) under clearing and margin agreements.
```json
{{#include collateral_cash_margin.json:5:}}
```
#### Collateral initial margin bond posted
Government bond posted as initial margin collateral under an SFT/margin arrangement, together with its underlying outright bond holding.
```json
{{#include collateral_initial_margin_bond_posted.json:5:}}
```
#### Debt security accounting treatments
Corporate bonds held as assets measured mandatorily at fair value through profit or loss and as available-for-sale.
```json
{{#include debt_security_accounting_treatments.json:5:}}
```
#### Debt security issuer types
Bonds designated at fair value through profit or loss across central bank, public sector entity, credit institution, other financial, and corporate issuers.
```json
{{#include debt_security_issuer_types.json:5:}}
```
#### Dividend from equity
Dividend income account arising from equity instruments.
```json
{{#include dividend_from_equity.json:5:}}
```
#### Equity accounting treatments
Strategic and non-trading equity shareholdings measured mandatorily at fair value through profit or loss and at fair value through other comprehensive income (FVOCI).
```json
{{#include equity_accounting_treatments.json:5:}}
```
#### Equity securities
Equity securities representing FVOCI equity holdings, called-up share capital issued, and repurchased treasury shares.
```json
{{#include equity_securities.json:5:}}
```
#### Equity security other purpose
Other equity instruments issued by the institution, including an equity-classified instrument and a financial liability reclassified from equity.
```json
{{#include equity_security_other_purpose.json:5:}}
```
#### Investment in subsidiary
Non-trading equity investment in a subsidiary, joint venture, or associate.
```json
{{#include investment_in_subsidiary.json:5:}}
```
#### Letter of credit
Off-balance-sheet trade finance letter of credit represented as a contingent security exposure.
```json
{{#include letter_of_credit.json:5:}}
```
#### Liability AC deposit securities
Repurchase agreement cash leg and cash margin received liabilities measured at amortised cost.
```json
{{#include liability_ac_deposit_securities.json:5:}}
```
#### Liability debt issued
Senior bonds and subordinated debt issued by the institution across amortised cost, designated fair value through profit or loss, and held-for-trading treatments.
```json
{{#include liability_debt_issued.json:5:}}
```
#### Liability deposit securities
Repo cash and collateral legs, broker payables, and variation/initial margin liabilities designated at fair value through profit or loss and held for trading.
```json
{{#include liability_deposit_securities.json:5:}}
```
#### Liability financial guarantee given
Issued financial guarantee contract recognised as a liability on the balance sheet.
```json
{{#include liability_financial_guarantee_given.json:5:}}
```
#### Liability HFT short position
Outright short position in a corporate bond held for trading.
```json
{{#include liability_hft_short_position.json:5:}}
```
#### Outright debt security
Fixed-rate corporate bond held outright as a banking-book asset.
```json
{{#include outright_debt_security.json:5:}}
```
#### Revaluation reserve security
Security revaluation gain recognised in equity revaluation reserves.
```json
{{#include revaluation_reserve_security.json:5:}}
```
#### SA CRR3 defaulted equity
Past-due defaulted equity security exposure.
```json
{{#include sa_crr3_defaulted_equity.json:5:}}
```
#### SA CRR3 equity risk weights
Banking-book equity shareholdings in a corporate issuer, a central bank, and a promotional lender.
```json
{{#include sa_crr3_equity_risk_weights.json:5:}}
```
#### SA exposure class securities
Banking-book debt, covered bond, equity, collective investment undertaking (CIU), and gold securities across sovereign, regional, PSE, MDB, international organisation, institution, and corporate issuers.
```json
{{#include sa_exposure_class_securities.json:5:}}
```
#### SA risk weight CQS bonds
Fixed-income bonds across credit quality steps 1 to 6, covered bonds, subordinated/equity holdings, QCCP-issued debt, and cash securities with impairment provisions.
```json
{{#include sa_risk_weight_cqs_bonds.json:5:}}
```
#### Securitisation investor SA trading book
Trading-book investor position in a senior tranche of a traditional securitisation.
```json
{{#include securitisation_investor_sa_trading_book.json:5:}}
```
#### Securitisation investor SA tranches
Banking-book investor positions in senior, mezzanine, and first-loss tranches of traditional securitisations, both on and off balance sheet.
```json
{{#include securitisation_investor_sa_tranches.json:5:}}
```
#### Security all sectors
Central bank reserve securities designated at fair value through profit or loss across counterparty sectors.
```json
{{#include security_all_sectors.json:5:}}
```
#### Security cash receivable FV mandatorily
Broker cash settlement receivable linked to a security sale, measured mandatorily at fair value through profit or loss.
```json
{{#include security_cash_receivable_fv_mandatorily.json:5:}}
```
#### Security other than shares
FVOCI bond issued by a qualifying central counterparty (QCCP) held in the banking book.
```json
{{#include security_other_than_shares.json:5:}}
```
#### Subordinated debt
Subordinated debt security issued by the reporting institution as a long-term funding liability.
```json
{{#include subordinated_debt.json:5:}}
```
#### Unsettled securities past due
Unsettled bond purchases past their settlement value date across settlement delay buckets in the banking book and trading book.
```json
{{#include unsettled_securities_past_due.json:5:}}
```
