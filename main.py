import requests
import os
from datetime import datetime
app_id = os.environ.get("APP_ID")
api_key =os.environ.get("API_KEY")
Authorize = os.environ.get("AUTHORIZATION")
Api_endpoint = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
Sheety_endpoint = os.environ.get("SHEETY_ENDPOINT")

header ={
    "x-app-id": app_id,
    "x-app-key":api_key
}

sheety_header ={
    "Authorization": Authorize
}
Api_params = {
    "query": input("Tell me which exercise you did: "),
    "weight_kg" : 70,
    "height_cm" :170,
    "age" : 22,
    "gender": "male"

}


response = requests.post(Api_endpoint, json=Api_params, headers=header)
response.raise_for_status()
data = response.json()
Duration = data["exercises"][0]['duration_min']
Calories = data["exercises"][0]["nf_calories"]
Exercise = data["exercises"][0]["user_input"]

today = datetime.now()
formated_date = today.strftime("%d/%m/%Y")
time = today.strftime("%H:%M:%S")

# print(response.text)

for exercise in data["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": formated_date,
            "time": time,
            "exercise": exercise["user_input"],
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }
    sheet_response = requests.post(Sheety_endpoint, json=sheet_inputs, headers=sheety_header)

    print(sheet_response.text)