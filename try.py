import json

import requests
from Food import Meals
ids = [i.get("id") for i in Meals[0]["ingredients"]]
# Define the URL of your Flask application
url = 'http://localhost:5000/'  # Replace with your server URL

# Define the data to send in the request, assuming ingredients is a list of integers
data = {
    'ingredients': ids  # Replace with your desired ingredient IDs
}

# Send a POST request to the Flask application
response = requests.post(url, json=data)

# Check the response
if response.status_code == 200:
    result = response.json()
    with open("test.json" ,"w") as f:
        json.dump(result , f)

else:
    print(f"Request failed with status code {response.status_code}")

# print(getMeals([1, 2, 3] ))
