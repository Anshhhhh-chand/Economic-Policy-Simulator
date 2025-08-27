from .base_agent import BaseAgent

class Firm(BaseAgent):
    def __init__(self, agent_id: int, initial_inventory: int = 100, price: float = 10.0, production_rate: int = 10):
        super().__init__(agent_id)
        self.inventory = initial_inventory
        self.price = price
        self.production_rate = production_rate
        self.revenue = 0

    def step(self, environment):
        self.inventory += self.production_rate

        demand = environment.get_demand()
        sold_quantity = min(self.inventory, demand)
        self.inventory -= sold_quantity
        self.revenue = sold_quantity * self.price
        environment.distribute_wages(self.revenue)

    def __repr__(self):
        return f"Firm(id={self.agent_id}, inventory={self.inventory})"