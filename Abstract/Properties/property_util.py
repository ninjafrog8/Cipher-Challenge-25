

def choice_from_bool(false, true, bool_val):
    return [false, true][int(bool_val)]

def display_passcase_test(name, outcome, is_pass):
    return f"{choice_from_bool('): FAIL', '!!! PASS', is_pass)} '{name}' with outcome: {outcome}"


class Property:
    def __init__(self, name, test_function):
        self.name = name
        self.calculate = test_function

        ## todo maybe data for testcases here?? thus property is a quantity and testcase is a bool (with different passcases??)

    def display_outcome(self, text):
        outcome = self.calculate(text)
        return f"'{self.name}' with outcome: {outcome}"

    def display_print_outcome(self, text):
        print(self.display_outcome(text))

    def test_for_pass(self, test_input, pass_case = lambda x: x):

        outcome = self.calculate(test_input)
        is_pass = pass_case(outcome)

        return display_passcase_test(self.name, outcome, is_pass), is_pass

        # return f"{choice_from_bool("FAIL", "PASS", is_pass)} {self.format(outcome)}", is_pass
    def display_test_for_pass(self, test_input, pass_case = lambda x: x):
        outcome, is_pass = self.test_for_pass(test_input, pass_case)
        return outcome

    #todo maybe fitness function
class Assessment:
    def __init__(self, name, properties_and_passcase : dict):
        self.name = name

        self.properties_and_passcase = properties_and_passcase

    def assess(self, text, loud = True):
        count = 0
        total = 0

        for property, passcase in self.properties_and_passcase.items():
            display, is_pass = property.test_for_pass(text, passcase)

            if loud: print(display)

            count += int(is_pass)
            total += 1

        if loud: print(display_passcase_test("TESTCASES", f"{count}/{total}", count == total))
        return count, total
