from dataclasses import dataclass
@dataclass(frozen=True)
class Production:
    real_gva: float
    nominal_gva: float
    compensation: float
    def productivity(self,hours):
        return self.real_gva/hours if hours>0 else None
    @property
    def compensation_share(self):
        return self.compensation/self.nominal_gva if self.nominal_gva>0 else None
