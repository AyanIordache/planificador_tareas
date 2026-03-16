from tasks import tasks
from agent import TaskAgent

def save_plan(priority, plan, reason):

    with open("plan_semanal.txt", "w", encoding="utf-8") as f:

        f.write("Prioridad:\n")

        for i, task in enumerate(priority, 1):
            f.write(f"{i}. {task['task']}\n")

        f.write("\nPlan semanal:\n")

        for day, task in plan.items():
            f.write(f"{day}: {task}\n")

        f.write("\nRazón:\n")
        f.write(reason)


def main():

    agent = TaskAgent(tasks)

    priority = agent.prioritize_tasks()

    plan = agent.generate_week_plan(priority)

    reason = agent.explain_reasoning(priority)

    print("Prioridad:")
    for i, task in enumerate(priority, 1):
        print(f"{i}. {task['task']}")

    print("\nPlan semanal:")
    for day, task in plan.items():
        print(f"{day}: {task}")

    print("\nRazón:")
    print(reason)

    save_plan(priority, plan, reason)


if __name__ == "__main__":
    main()