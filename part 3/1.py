#write a python program to take total miniutes as input and convert in into hours and remainind minutes.
total_minutes = int(input("Enter total minutes "))
hours = total_minutes // 60
remaining_minutes = total_minutes % 60
print(f"{total_minutes} minutes is equal to {hours} hours and {remaining_minutes} minutes.")