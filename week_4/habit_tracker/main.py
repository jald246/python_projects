import requests
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

USERNAME = "jay1234"
TOKEN = os.getenv("TOKEN")
GRAPH = "graph1"

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}


#response = requests.post(url=pixela_endpoint, json=user_params)
#print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": GRAPH,
    "name": "Cycling Graph",
    "unit": "Miles",
    "type": "float",
    "color": "sora"
}

headers = {
    "X-USER-TOKEN": TOKEN
}

#response  = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
#print(response.text)

graph_pixel = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH}"

today = datetime.now()

graph_data = {
    "date": today.strftime("%Y%m%d"),
    "quantity": input("How many miles did you cycle today? ")
}

#response =  requests.post(url=graph_pixel, json=graph_data, headers=headers)
#print(response.text)

update_pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH}/20260601"
update_pixel = {
    "quantity": "12"
}

#response = requests.put(url=update_pixel_endpoint, json=update_pixel, headers=headers)
#print(response.text)

delete_pixel_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH}/20260601"
response = requests.delete(url=delete_pixel_endpoint, headers=headers)
print(response.text)
