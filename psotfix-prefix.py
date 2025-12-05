# first we would like to check whether the first element is operator or operand

def isOperator(x):
    if x == '+':
        return True
    if x == '-':
        return True
    if x == '*':
        return True
    if x == '/':
        return True
    return False

def posttoPre(exp):
    s = []
    for i in range(len(exp)):
        if (isOperator(exp[i])):
            op1 = s[-1]
            s.pop()
            op2 = s[-1]
            s.pop()
            temp = exp[i] + op2 + op1
            s.append(temp)
        else:
            s.append(exp[i])
    ans = ""
    for i in s:
        ans +=i
    return ans

post_exp = "AB+CD-"
    
    # Function call
print("Prefix : ", posttoPre(post_exp))