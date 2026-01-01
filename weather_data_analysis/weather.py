weather = {
    "Monday": 22,
    "Tuesday": 18,
    "Wednesday": 25,
    "Thursday": 20,
    "Friday": 17,
    "Saturday": 23,
    "Sunday": 19
}

total_temp = 0
max_temp = float("-inf")
max_day = ""
cold_days = []

for day, temp in weather.items():
    total_temp +=  temp
    number_of_days = len(weather)
    average_temp = total_temp / number_of_days
    if temp > max_temp:
        max_temp = temp
        max_day = day 

    elif temp < 20:
        cold_days.append(day)


print(f"Average temperature: {average_temp:.2f}°C")
print(f"Highest temperature: {max_temp}°C on {max_day}")
print(f"Cold days (<20°C): {cold_days}")
