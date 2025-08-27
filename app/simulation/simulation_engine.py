from .agents.household import Household
from .agents.firm import Firm
from .agents.government import Government
from .environment import Environment
import random

class SimulationEngine:
    def __init__(self, agent_config: dict, policies: list, num_timesteps: int = 100):
        self.num_households = agent_config.get('num_households', 10)
        self.num_firms = agent_config.get('num_firms', 2)
        self.policies = policies
        self.num_timesteps = num_timesteps
        self.environment = Environment(policies)
        self.agents = []
        self._setup_agents()

    def _setup_agents(self):
        for i in range(self.num_households):
            self.agents.append(Household(agent_id=i))
        for i in range(self.num_firms):
            self.agents.append(Firm(agent_id=i + self.num_households))
        self.agents.append(Government(agent_id=self.num_households + self.num_firms, policies=self.policies))

    def run_simulation(self) -> list:
        results = []
        for t in range(self.num_timesteps):
            random.shuffle(self.agents)

            for agent in self.agents:
                agent.step(self.environment)

            timestep_data = self._collect_data(t)
            results.append(timestep_data)
            
            self.environment.reset_wage_pool()

        return results

    def _collect_data(self, timestep: int) -> dict:
        total_savings = sum(a.savings for a in self.agents if isinstance(a, Household))
        total_inventory = sum(a.inventory for a in self.agents if isinstance(a, Firm))
        
        avg_savings = total_savings / self.num_households if self.num_households > 0 else 0
        
        return {
            "timestep": timestep,
            "total_household_savings": total_savings,
            "average_household_savings": avg_savings,
            "total_firm_inventory": total_inventory,
        }