from dataclasses import dataclass
@dataclass(frozen=True)
class HouseholdIncome:
    wages: float
    mixed_income: float
    net_property_income: float
    benefits: float
    taxes: float
    contributions: float
    net_other_transfers: float
    @property
    def primary_income(self):
        return self.wages+self.mixed_income+self.net_property_income
    @property
    def disposable_income(self):
        return self.primary_income+self.benefits-self.taxes-self.contributions+self.net_other_transfers
    def per_resident(self,residents):
        return self.disposable_income/residents if residents>0 else None
