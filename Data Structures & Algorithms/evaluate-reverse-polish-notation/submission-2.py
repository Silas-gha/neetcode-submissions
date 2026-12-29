class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def add(a,b):
            return a+b
        def sub(a,b):
            return a-b
        def multi(a,b):
            return a*b
        def divide(a,b):
            return int(a/b)

        ops = {
            "+": lambda a, b: a+b,
            "-": lambda a, b: a-b,
            "*": lambda a, b: a*b,
            "/": lambda a, b:
                abs(a) // abs(b) * (-1 if (a<0) != (b<0) else 1)
            }
            
        stack=[]

        for i in tokens:
            if i ==  '+' or i == "-" or i == "*" or i == "/":
                    b = stack.pop()
                    a = stack.pop()
                    stack.append(ops[i](a,b))
            else:
                stack.append(int(i))

        return stack[-1]
            

