from datetime import datetime

time_now =  datetime.now().strftime("%H : %M")
hr = int(datetime.now().strftime("%H"))

print(time_now)
if 5 <= hr < 12 :
    print("Good Morning")
elif 12 <= hr < 17 :
    print("Good Afternoon")
elif 17 <= hr < 21 :
    print("Good Evening")
else:
    print("Good Night")


# from datetime import datetime

# hr = datetime.now().hour

# print(
#     "Good Morning" if 5 <= hr < 12 else
#     "Good Afternoon" if 12 <= hr < 17 else
#     "Good Evening" if 17 <= hr < 21 else
#     "Good Night"
# )
