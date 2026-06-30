wether=input("Enter the weather: ")
temp=input("Enter the temp: ")
if wether=="raining" and temp=="cold":
    print("take an umbrella and a warm jacket")
elif wether=="raining" and temp=="warm":
    print("take an umbrella and a t-shirt")
elif wether=="sunny" and temp=="cold":
    print("take sunglasses and a warm jacket")    
elif wether=="sunny" and temp=="warm":
    print("take sunglasses and a t-shirt")
else:
    print("stay home!")    

