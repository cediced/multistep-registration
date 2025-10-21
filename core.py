class Registration:
    def __init__(self):
        self.index = 0
        self.steps = ["UserDetails", "pin", "personalData", "success"]
        self.state = {}

    def start(self):
        self.state["step"] = "UserDetails"
        self.state["progress"] = (self.index + 1, 3)
        self.state["data"] = {}

    def next(self, data):
        self.state["data"][self.steps[self.index]] = data

        self.index += 1
        self.state["step"] = self.steps[self.index]

        if self.state["step"] != "success":
            self.state["progress"] = (self.index + 1, 3)

    def back(self):
        self.index -= 1
        self.state["step"] = self.steps[self.index]
        self.state["progress"] = (self.index + 1, 3)
