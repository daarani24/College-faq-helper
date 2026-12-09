college="JJ college"
year=3
print("College:", college)
print("Year:", year)

attendance=int(input("Enter your percentage: "))
if attendance>=75:
    print("You can write the exam.")
else:
    print("Attendance is low:", attendance, "percent")

topics=['library','exam','bus pass']
for topic in topics:
    print("Student ask about:", topic)