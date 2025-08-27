class Automaton1:
    def __init__(self):
        # Define states
        self.states = ['a', 'b', 'end']
        self.current_state = 'a'  # Initial state

    def reset(self):
        self.current_state = 'a'

    def transition(self, input_char):
        if self.current_state == 'a':
            if input_char == '0':
                self.current_state = 'a'  # Stay in a
            elif input_char == '1':
                self.current_state = 'b'  # Go to b
        elif self.current_state == 'b':
            if input_char == '0':
                self.current_state = 'end'  # Go to end
            elif input_char == '1':
                self.current_state = 'a'  # Go back to a
        elif self.current_state == 'end':
            self.current_state = 'end'  # Stay in end

    def is_accepted(self):
        return self.current_state == 'end'

    def process_input(self, input_string):
        self.reset()
        for char in input_string:
            self.transition(char)
        return self.is_accepted()

# Example usage
automaton1 = Automaton1()

# Test cases
test_strings = ['01', '0011', '011', '10', '101','10100']
print("Results for Automaton1:")
#The results should be ['False', 'False', 'False', 'True', 'True', 'True']

for string in test_strings:
    result = automaton1.process_input(string)
    print(f"Input: {string} - Accepted: {result}")


class Automaton2:
    def __init__(self):
        # Define states
        self.states = ['q0', 'q1', 'q2', 'q3']
        self.current_state = 'q0'  # Initial state

    def reset(self):
        self.current_state = 'q0'

    def transition(self, input_char):
        if self.current_state == 'q0':
            if input_char == 'a':
                self.current_state = 'q1'  # q0 --a--> q1
            elif input_char == 'b':
                self.current_state = 'q2'  # q0 --b--> q2
        elif self.current_state == 'q1':
            if input_char == 'a':
                self.current_state = 'q0'  # q1 --a--> q0
            elif input_char == 'b':
                self.current_state = 'q3'  # q1 --b--> q3
        elif self.current_state == 'q2':
            if input_char == 'a':
                self.current_state = 'q3'  # q2 --a--> q3
            elif input_char == 'b':
                self.current_state = 'q0'  # q2 --b--> q0
        elif self.current_state == 'q3':
            if input_char == 'a':
                self.current_state = 'q2'  # q3 --a--> q2
            elif input_char == 'b':
                self.current_state = 'q1'  # q3 --b--> q1

    def is_accepted(self):
        return self.current_state == 'q3'

    def process_input(self, input_string):
        self.reset()
        for char in input_string:
            self.transition(char)
        return self.is_accepted()

# Example usage
automaton2 = Automaton2()

# Test cases
test_strings = ['ab', 'ababba', 'ba', 'bba', 'aab', 'b']
#Results should be ['True', 'True', 'True', 'False', 'False', 'False']
print("\nResults for Automaton2:")

for string in test_strings:
    result = automaton2.process_input(string)
    print(f"Input: {string} - Accepted: {result}")