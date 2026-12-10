from dataclasses import dataclass
@dataclass(frozen=True)
class Labour:
    employed_residents: int
    unemployed_residents: int
    inbound: int
    outbound: int
    hours: float
    def __post_init__(self):
        if min(self.employed_residents,self.unemployed_residents,self.inbound,self.outbound,self.hours)<0 or self.outbound>self.employed_residents:
            raise ValueError("Invalid labour flows")
        if self.jobs==0 and self.hours!=0:
            raise ValueError("Hours without jobs")
    @property
    def jobs(self):
        return self.employed_residents+self.inbound-self.outbound
    @property
    def unemployment_rate(self):
        n=self.employed_residents+self.unemployed_residents
        return self.unemployed_residents/n if n else None
