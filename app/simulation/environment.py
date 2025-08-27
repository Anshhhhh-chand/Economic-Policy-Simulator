from typing import Any

class Environment:
    def __init__(self, policies: list = []):
        self.policies = policies
        self.total_consumption = 0
        self.total_wages_pool = 0
        self.tax_rate = self._get_policy_param('income_tax', 'rate', 0.2)

    def _get_policy_param(self, policy_type: str, param_name: str, default: Any):
        for policy in self.policies:
            if policy['type'] == policy_type:
                return policy['parameters'].get(param_name, default)
        return default

    def get_tax_rate(self) -> float:
        return self.tax_rate

    def collect_tax(self, amount: float):
        pass

    def get_demand(self) -> float:
        demand = self.total_consumption / 10
        self.total_consumption = 0
        return demand

    def distribute_wages(self, amount: float):
        self.total_wages_pool += amount

    def get_wages(self, household_id: int) -> float:
        num_households = 10 
        if num_households > 0:
            return self.total_wages_pool / num_households
        return 0

    def reset_wage_pool(self):
        self.total_wages_pool = 0