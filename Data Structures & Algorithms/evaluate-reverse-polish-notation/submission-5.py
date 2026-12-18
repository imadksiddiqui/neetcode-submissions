class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for x in tokens:
           # print(x)
            if(x not in {"+","-","*","/"}):
                stack.append(int(x))
            else:
                if x == "+":
                    stack.append(stack.pop()+stack.pop())
                elif x == "-":
                    y = stack.pop()
                    stack.append(stack.pop() - y)
                elif x == "*":
                    stack.append(stack.pop()*stack.pop())
                else:
                    y = stack.pop()
                    stack.append(int(stack.pop()/y))
            #print(stack)

        return stack.pop()