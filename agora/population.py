from dataclasses import dataclass
@dataclass(frozen=True)
class Population:
    residents: int
    working_age: int
    def __post_init__(self):
        if not 0 <= self.working_age <= self.residents:
            raise ValueError("Invalid population")
    def advance(self, births, deaths, net_migration, working_age_change):
        if min(births, deaths) < 0:
            raise ValueError("Negative demographic flow")
        return Population(self.residents + births - deaths + net_migration,
                          self.working_age + working_age_change)
