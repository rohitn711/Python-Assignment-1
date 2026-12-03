# Question 37: Write a program to create a dictionary containing five countries and their capitals.

countries_and_capitals = {
    "India": "New Delhi",
    "Japan": "Tokyo",
    "France": "Paris",
    "Germany": "Berlin",
    "Canada": "Ottawa",
}

print("Countries and Capitals:")
for country, capital in countries_and_capitals.items():
    print(f"  {country}: {capital}")
