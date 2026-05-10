
#a simple vacuum cleaner agent that cleans two locations:A and B and moves between them based on their cleanliness status.
class VacuumCleanerAgent:
    def __init__(self):
        self.location = 'A'
        self.status = {'A': 'Dirty', 'B': 'Dirty'}
# The agent perceives its current location and the cleanliness status of that location.If the location is dirty,it cleans it.If it's clean,it moves to the other location.
    def perceive(self):
        return self.location, self.status[self.location]

    def act(self):
        location, dirt = self.perceive()

        if dirt == 'Dirty':
            print(f"Location {location} is dirty. Cleaning...")
            self.status[location] = 'Clean'
        else:
            if self.location == 'A':
                print("Location A is clean. Moving to B...")
                self.location = 'B'
            else:
                print("Location B is clean. Moving to A...")
                self.location = 'A'
#The run method allows the agent to perform a series of actions, demonstrating its behavior over multiple steps.
    def run(self, steps=4):
        for _ in range(steps):
            self.act()
            print("Current state:", self.status, "Agent at:", self.location)
            print("-" * 40)

# This creates and runs the agent
agent = VacuumCleanerAgent()
agent.run()