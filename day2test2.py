#1 water tank monitoring
wl=int(input("Enter water level in percentage:"))
if(wl==0):
    print("Water tank is empty")
elif(25>wl>1):
    print("Low water level in tank")
elif(75>wl>26):
    print("Medium water level in tank")
elif(99>wl>76):
    print("High water level in tank")
elif(wl==100):
    print("Tank is full") 
else:
    print("Invalid input")
#2 number classification
num=int(input("Enter number:"))
if(num==0):
    print("Number is zero")
else:
    if(num%2==0 and num<0):
        print("Even negative number")
    elif(num%2==0 and num>0):
        print("Even positive number")       
    elif(num%2!=0and num<0):
        print(" odd negative number")
    else:
        print("odd positive number")
#3 parking fee calculation
d=int(input("enter parking duration(in hours):"))
if d<=2:
    print("Parking duration is 2 hours, so total parking fees is Rs.30 per hour")
elif 5>=d>=3:
    print("Parking duration is",d," hours, so total parking fees is Rs.50 per additional hour")
elif d>5:
    print("Parking duration is",d," hours, so total parking fees is Rs.40 per additional hour")
#4 insurance elibility
age=int(input("Enter customer age:"))
if age<18:
    print("Not eligible")
elif 30>=age>=18:
    print("Eligible for insurance with premium amount of Rs.5000")
elif 45>=age>=31:
    print("Eligible for insurance with premium amount of Rs.7000")
elif 60>=age>=46:
    print("Eligible for insurance with premium amount of Rs.10000")
else:
    print("Not eligible")






















    
