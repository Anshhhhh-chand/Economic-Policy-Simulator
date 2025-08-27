from .base_agent import BaseAgent

class Household(BaseAgent):
    def __init__(self, agent_id: int, initial_savings: float = 1000, consumption_rate: float = 0.8):
        super().__init__(agent_id)
        self.savings = initial_savings
        self.consumption_rate = consumption_rate
        self.income = 0

    def step(self, environment):
        self.income = environment.get_wages(self.agent_id)

        tax_paid = self.income * environment.get_tax_rate()
        self.income -= tax_paid
        environment.collect_tax(tax_paid)

        consumed = self.income * self.consumption_rate
        self.savings += self.income - consumed
        environment.total_consumption += consumed

    def __repr__(self):
        return f"Household(id={self.agent_id}, savings={self.savings:.2f})"