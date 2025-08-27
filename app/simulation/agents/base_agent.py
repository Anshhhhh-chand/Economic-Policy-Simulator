from abc import ABC, abstractmethod

class BaseAgent(ABC):
    def __init__(self, agent_id: int):
        self.agent_id = agent_id

    @abstractmethod
    def step(self, environment):
        pass