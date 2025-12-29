def is_closed(str) :
    stack = []

    for s in str:
        print (s)
        if s == '(':
            stack.append(s)
        elif s == ')':
            if len(stack) == 0:
                return False
            stack.pop()
     
        if s != '(' and s != ')':
            raise ValueError("Invalid character found: " + s)

    return len(stack) == 0
    

print(is_closed('(())'))
print(is_closed('(('))