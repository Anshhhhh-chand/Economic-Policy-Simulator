from .base_agent import BaseAgent

class Government(BaseAgent):
    def __init__(self, agent_id: int, policies: list = []):
        super().__init__(agent_id)
        self.tax_revenue = 0
        self.policies = policies

    def step(self, environment):
        pass

    def collect_tax(self, amount: float):
        self.tax_revenue += amount

    def __repr__(self):
        return f"Government(tax_revenue={self.tax_revenue:.2f})"