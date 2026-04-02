from app.agents.planner_agent import PlannerAgent
from app.agents.executor_agent import ExecutorAgent
from app.agents.validator_agent import ValidatorAgent

class Orchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.executor = ExecutorAgent()
        self.validator = ValidatorAgent()

    def execute_goal(self, objective: str):
        plan = self.planner.plan(objective)
        result = self.executor.execute(plan)
        ok = self.validator.validate(result)
        return {'goal': objective, 'plan': plan, 'result': result, 'validated': ok}
