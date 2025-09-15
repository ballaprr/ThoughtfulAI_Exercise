
# bulky: volume >= 1000000 or dimension >= 150 
# heavy: mass >= 20

def sort(width, height, length, mass):
    bulky = (
        width * height * length >= 1000000
        or max(width, height, length) >= 150
    )
    heavy = mass >= 20

    return "REJECTED" if bulky and heavy else "SPECIAL" if bulky or heavy else "STANDARD"



print(sort(10, 10, 10, 1)) 
print(sort(50, 50, 50, 19))  
print(sort(99, 99, 99, 5))   
print(sort(10, 10, 10, 20))
print(sort(10, 10, 10, 100))
print(sort(100, 100, 100, 1)) 
print(sort(101, 100, 100, 10))  
print(sort(110, 90, 110, 5))  
print(sort(150, 10, 10, 1)) 
print(sort(151, 10, 10, 5))  
print(sort(10, 150, 10, 10))  
print(sort(10, 10, 151, 15))
print(sort(100, 100, 100, 20))  
print(sort(100, 100, 100, 21))  
print(sort(151, 10, 10, 20))  
print(sort(150, 10, 10, 25)) 
print(sort(200, 200, 10, 30))
print(sort(149, 149, 149, 19)) 
print(sort(149, 149, 149, 20))  
print(sort(300, 5, 5, 50))  
