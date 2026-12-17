class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result_stack = list()
        for i in tokens:
            if i not in ['+', '-', '*', '/']:
                result_stack.append(int(i))
                continue
            
            number2 = result_stack.pop()
            number1 = result_stack.pop()

            if i == '+':
                val = number1 + number2
            elif i == '-':
                val = number1 - number2
            elif i == '*':
                val = number1 * number2
            elif i == '/':
                val = abs(number1) // abs(number2)
                val = -val if (number1 < 0) ^ (number2 < 0) else val
            
            result_stack.append(int(val))
        
        return result_stack[0]
