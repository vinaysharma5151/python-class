#program to take 3 subjects marks out of 100 print true if the student scored at least 40 in all 3 subjecs and 3 sub have avg makrs at least 50
a,b,c = int(input("marks of 1st sub: ")), int(input("marks of 2nd sub: ")), int(input("marks of 3rd sub: "))
print((a>=40) and (b>=40) and (c>=40) and ((a+b+c)/3 >=50))