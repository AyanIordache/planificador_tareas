class TaskAgent:

    def __init__(self, tasks):
        self.tasks = tasks

    def prioritize_tasks(self):
        # Ordenar tareas por feacha limite
        sorted_tasks = sorted(self.tasks, key=lambda x: x["deadline_days"])
        return sorted_tasks

    def generate_week_plan(self, tasks):
        days = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        plan = {}

        for i, task in enumerate(tasks):
            if i < len(days):
                plan[days[i]] = task["task"]

        return plan

    def explain_reasoning(self, tasks):
        first = tasks[0]
        return f"La tarea '{first['task']}' se prioriza porque tiene la fecha limite más cercana."