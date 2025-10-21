class Registration:
    def __init__(self):
        self.index = 0
        self.steps = ["UserDetails", "pin", "personalData", "success"]
        self.validations = [self.validate_step_user_detail,
                            self.validate_step_pin,
                            self.validate_step_personal_data
                            ]
        self.state = {}

    def start(self):
        self.state["step"] = "UserDetails"
        self.state["progress"] = (self.index + 1, 3)
        self.state["data"] = {}

    def next(self, data):
        if self.validations[self.index](data):
            self.state.pop("errors", None)
            self.state["data"][self.steps[self.index]] = data

            self.index += 1
            self.state["step"] = self.steps[self.index]

            if self.state["step"] != "success":
                self.state["progress"] = (self.index + 1, 3)

    def back(self):
        self.index -= 1
        self.state["step"] = self.steps[self.index]
        self.state["progress"] = (self.index + 1, 3)

    def validate_step_user_detail(self, data):
        if data["firstName"] == "":
            self.state["errors"] = "first name is empty"
            return False
        return True

    def validate_step_pin(self, data):
        if data["chosen pin"] != data["confirm pin"]:
            self.state["errors"] = "chosen pin and confirm pin are different"
            return False
        return True

    def validate_step_personal_data(self, data):
        if data["age"] == "":
            self.state["errors"] = "age is empty"
            return False

        if int(data["age"]) < 16:
            self.state["errors"] = "you need to be older than 16"
            return False
        return True
