# import turtle

# turtle.forward(100)
# turtle.right(90)
# turtle.forward(100)
# turtle.right(90)
# turtle.forward(100)
# turtle.right(90)
# turtle.forward(100)
# turtle.done()
import math
a,b=20,28
hcf=min(a,b)
if a and b==0:
    print(0)
while hcf>0:
    if a % hcf == 0 and b % hcf == 0:
        print( f'using normal method gcd is :{hcf}')
        break
    hcf-=1
hcf2=math.gcd(a,b)
print(f'using inbulid function math gcd is : {hcf2}')




