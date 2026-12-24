# Day 16: Object Oriented Programming basics

# A class is a blueprint. An object is something built from that blueprint.
class Server:
    """Blueprint for a server."""

    def __init__(self, name, ip):      # runs automatically when you create an object
        self.name = name                # attributes: what the object HAS
        self.ip = ip
        self.status = "stopped"         # a default value

    def start(self):                    # methods: what the object CAN DO
        self.status = "running"
        print(f"{self.name} is now running.")

    def stop(self):
        self.status = "stopped"
        print(f"{self.name} has been stopped.")

    def info(self):
        print(f"{self.name} ({self.ip}) is {self.status}")


# Make two objects from the same blueprint. Each keeps its own data.
web = Server("web-01", "10.0.0.5")
db = Server("db-01", "10.0.0.9")

web.start()
web.info()      # web-01 (10.0.0.5) is running
db.info()       # db-01 (10.0.0.9) is stopped


# ---------- Using other people's classes: the Turtle module (needs a screen) ----------
# from turtle import Turtle, Screen
#
# tim = Turtle()
# tim.shape("turtle")
# tim.color("coral")
# tim.forward(100)
# tim.right(90)
#
# screen = Screen()
# screen.exitonclick()

# ---------- PrettyTable (install first: pip install prettytable) ----------
# from prettytable import PrettyTable
#
# table = PrettyTable()
# table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
# table.add_column("Type", ["Electric", "Water", "Fire"])
# table.align = "l"
# print(table)