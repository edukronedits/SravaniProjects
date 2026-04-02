from app.agents.orchestrator import Orchestrator

def run():
    orchestrator = Orchestrator()
    outcome = orchestrator.execute_goal('Generate weekly sales trend insight')
    print('Outcome:', outcome)

if __name__ == '__main__':
    run()
