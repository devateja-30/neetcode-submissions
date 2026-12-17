class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result_stack = list()
        for i in tokens:
            if i not in ['+', '-', '*', '/']:
                result_stack.append(float(i))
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
                val = int (number1 / number2 )
            
            result_stack.append(val)
        
        return int(result_stack[0])
