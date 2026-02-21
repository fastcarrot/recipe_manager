import requests

url = "https://www.themealdb.com/api/json/v1/1/random.php"

response =  requests.get(url)
data = response.json()

meal = data["meals"][0]

print("Name\n", meal["strMeal"],"\n")
print("Recipe\n", meal["strInstructions"], "\n")
print("Video\n", meal["strYoutube"])
