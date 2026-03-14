print('Hello Welcome to my calculator')

n1 = eval(input('Enter the first number : '))
n2 = eval(input('Enter the second number : '))

operation = input('Enter the operation symbol please(* , / , + , -) : ')

if operation == '*':
    result= n1 * n2 
    print(result)


elif operation == '/' and n2!=0:
    result = n1/n2
    print(result)


elif operation == '+':
    result = n1+n2
    print(result)


elif operation == '-':
    result = n1-n2
    print(result)

else:
    print('incorrect operation Symbol')


