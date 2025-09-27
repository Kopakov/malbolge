#!/usr/bin/env python3
"""
Malbolge Interpreter - Simplified Version
This is a basic interpreter for Malbolge programs, simplified for educational purposes.
Real Malbolge is much more complex with self-modifying code and ternary operations.
"""

import sys
import os

class MalbolgeInterpreter:
    def __init__(self):
        self.memory = [0] * 59049  # 3^10 memory cells
        self.pc = 0  # Program counter
        self.a = 0   # Accumulator
        self.c = 0   # C register
        self.d = 0   # D register
        self.input_buffer = []
        self.output_buffer = []
        
    def load_program(self, filename):
        """Load a Malbolge program from file"""
        try:
            with open(filename, 'r') as f:
                content = f.read()
                # Filter out comments and non-Malbolge characters
                program = ''.join(c for c in content if c in '<>+-[].,')
                return program
        except FileNotFoundError:
            print(f"Error: Could not find file {filename}")
            return None
    
    def execute_opcode(self, opcode, position):
        """Execute a single Malbolge opcode"""
        # Simplified opcode execution
        # Real Malbolge has much more complex behavior
        
        if opcode == '>':
            self.pc = (self.pc + 1) % len(self.memory)
        elif opcode == '<':
            self.pc = (self.pc - 1) % len(self.memory)
        elif opcode == '+':
            self.memory[self.pc] = (self.memory[self.pc] + 1) % 256
        elif opcode == '-':
            self.memory[self.pc] = (self.memory[self.pc] - 1) % 256
        elif opcode == '[':
            if self.memory[self.pc] == 0:
                # Find matching ]
                depth = 1
                pos = self.pc + 1
                while depth > 0 and pos < len(self.memory):
                    if self.memory[pos] == ord('['):
                        depth += 1
                    elif self.memory[pos] == ord(']'):
                        depth -= 1
                    pos += 1
                self.pc = pos - 1
        elif opcode == ']':
            if self.memory[self.pc] != 0:
                # Find matching [
                depth = 1
                pos = self.pc - 1
                while depth > 0 and pos >= 0:
                    if self.memory[pos] == ord(']'):
                        depth += 1
                    elif self.memory[pos] == ord('['):
                        depth -= 1
                    pos -= 1
                self.pc = pos + 1
        elif opcode == '.':
            char = chr(self.memory[self.pc] % 256)
            self.output_buffer.append(char)
            print(char, end='')
        elif opcode == ',':
            if self.input_buffer:
                self.memory[self.pc] = ord(self.input_buffer.pop(0))
            else:
                user_input = input("Enter character: ")
                if user_input:
                    self.memory[self.pc] = ord(user_input[0])
                    self.input_buffer = list(user_input[1:])
    
    def run(self, program):
        """Run a Malbolge program"""
        print("Running Malbolge program...")
        print("(This is a simplified interpreter - real Malbolge is much more complex)")
        print("-" * 50)
        
        # Load program into memory
        for i, char in enumerate(program[:len(self.memory)]):
            self.memory[i] = ord(char)
        
        # Execute program
        step_count = 0
        max_steps = 10000  # Prevent infinite loops
        
        # Check if program has any valid Malbolge opcodes
        valid_opcodes = set('<>+-[].,')
        has_valid_opcodes = any(c in valid_opcodes for c in program)
        
        if not has_valid_opcodes:
            print("No valid Malbolge opcodes found in program.")
            print("Valid opcodes are: < > + - [ ] . ,")
            return
        
        while self.pc < len(program) and step_count < max_steps:
            opcode = program[self.pc]
            if opcode in valid_opcodes:
                self.execute_opcode(opcode, self.pc)
            self.pc += 1
            step_count += 1
        
        if step_count >= max_steps:
            print("\nProgram terminated (max steps reached)")
        
        print(f"\nProgram completed after {step_count} steps")
        print(f"Output: {''.join(self.output_buffer)}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python interpreter.py <malbolge_file>")
        sys.exit(1)
    
    filename = sys.argv[1]
    interpreter = MalbolgeInterpreter()
    
    program = interpreter.load_program(filename)
    if program:
        interpreter.run(program)

if __name__ == "__main__":
    main()
