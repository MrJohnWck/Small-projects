#This code can be used to calculate the greatest common divisor for TWO numbers:



def gcd_2_numbers(a:int,b:int):

     bigger_num = max(a,b)
     smaller_num = min(a,b)

     while smaller_num != 0:

          remainder = bigger_num % smaller_num
          bigger_num = smaller_num
          smaller_num = remainder

     return bigger_num



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))


print(gcd_2_numbers(a,b))




