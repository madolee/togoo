import cmath
def solve(a, b, c):
 x1 = a + b
 x2 = b + c

 print(x1)
 return x1, x2


a = 1
b = 2
c = 3
print('Equation: %d*x**2 + %d*x + %d = 0' % (a, b, c))
solutions = solve(a, b, c)
print('Roots:')
print('x1 = %s' % solutions[0])
print('x2 = %s' % solutions[1])

#
# def jb_sum(x,y) :
# print(x+y)
#
# x = int(input('Input x : '))
# y = int(input('Input y : '))
#  jb_sum(x,y)
#
# ______
#
# def jb_sum(x,y) :
# z = x + y
# return z
# x = int(input('Input x : '))
#  y = int(input('Input y : '))
# print(jb_sum(x,y))


