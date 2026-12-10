from dataclasses import dataclass
from .population import Population
from .labour import Labour
from .production import Production
@dataclass(frozen=True)
class AnnualState:
    year: int
    municipality: str
    population: Population
    labour: Labour
    production: Production
    def advance(self, births, deaths, net_migration, working_age_change, labour, production):
        return AnnualState(self.year+1,self.municipality,
            self.population.advance(births,deaths,net_migration,working_age_change),
            labour,production)
    def indicators(self):
        return {"jobs":self.labour.jobs,"unemployment_rate":self.labour.unemployment_rate,
            "real_gva_per_hour":self.production.productivity(self.labour.hours),
            "real_gva_per_resident":self.production.real_gva/self.population.residents if self.population.residents else None,
            "compensation_share":self.production.compensation_share}
