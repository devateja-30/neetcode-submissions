class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result_stack = list()
        for i in tokens:
            if i not in ['+', '-', '*', '/']:
                result_stack.append(i)
                continue
            
            number2 = result_stack.pop()
            number1 = result_stack.pop()

            number1 = float(number1) if isinstance(number1, str) else number1
            number2 = float(number2) if isinstance(number2, str) else number2

            if i == '+':
                val = number1 + number2
            elif i == '-':
                val = number1 - number2
            elif i == '*':
                val = number1 * number2
            elif i == '/':
                val = int (number1 / number2 )
            
            result_stack.append(val)
        
        return int(result_stack[0])
