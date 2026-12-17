class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result_stack = list()

        operations = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: -(abs(a) // abs(b)) if (a < 0) ^ (b < 0) else a // b
        }

        for i in tokens:
            if i not in ('+', '-', '*', '/'):
                result_stack.append(int(i))
                continue
            
            number2 = result_stack.pop()
            number1 = result_stack.pop()

            val = operations[i](number1, number2)
            
            result_stack.append(val)
        
        return result_stack.pop()
