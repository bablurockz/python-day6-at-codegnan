#---------------------------------------------------------------------------------------------
n = int(input())
if n % 2 == 0:
    if n > -1:
        print("Number is positive even")
    else:
        print("Number is negative even")

else:
    if n > -1:
        print("Number is positive odd")
    else:
        print("Number is negative odd")


#----------------------------------------------------------------------------------------------

#CHECK WHICH ONE IS EVEN NUMBER AND ODD NUMBER IN THE GIVEN LIST OF NUMBERS:-

lst = [2,4,5,6,7,9]

for num in lst:
    if num % 2 == 0:
        print(num, "is even")
    else:
        print(num, "is odd")
print("program id done")


#------------------------------------------------------------------------------------------------

#WHICH ONE IS POSITIVE NUMBER OR NEGATIVE NUMBER IN GIVEN LIST:-

lst = [2,4,-3,-5,-6,-7,9]

for num in lst:
    if num >= 0:
        print(num, "is even")
    else:
        print(num, "is odd")
print("program id done")

#--------------------------------------------------------------------------------------------------

#PRINT 1 TO 20 NUMBERS USING RANGE FUNCTION:-

for num in range(1, 21, 1):
    print(num)

#PRINT EVEN NUMBERS IN BETWEEN 0 TO 20 USING RANGE FUNCTION:-

for num in range(0,21,2):
    print(num)

for num in range(0,21,2):
    print(num,end = " ")


for num in range(1, 21, 1):
    print(num, end = " ")






                



    
