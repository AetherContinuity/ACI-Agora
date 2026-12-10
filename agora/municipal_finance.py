from dataclasses import dataclass
@dataclass(frozen=True)
class MunicipalFinance:
    year: int
    municipal_tax: float
    corporate_tax_share: float
    property_tax: float
    state_transfers: float
    operating_revenue: float
    operating_expenses: float
    net_financial_income: float
    depreciation: float
    net_investment_cash_outflow: float
    debt: float
    @property
    def annual_margin(self):
        return (self.municipal_tax+self.corporate_tax_share+self.property_tax+
                self.state_transfers+self.operating_revenue-self.operating_expenses+
                self.net_financial_income)
    @property
    def result_before_other_items(self):
        return self.annual_margin-self.depreciation
    @property
    def simplified_financing_balance(self):
        return self.annual_margin-self.net_investment_cash_outflow
    @property
    def regime(self):
        return "post_sote" if self.year>=2023 else "pre_sote"
