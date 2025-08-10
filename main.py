import requests
import os
from dotenv import load_dotenv
import datetime as dt
load_dotenv()

SYNIDGO_URL = 'https://trackapi.nutritionix.com/v2/natural/exercise'
SHEETY_URL = f"https://api.sheety.co/{os.environ.get('SHEETY_AUTH')}/myWorkouts/workouts"

syndigo_headers = {
    'x-app-id': os.environ.get('APP_ID'),
    'x-app-key':os.environ.get('API_KEY'),
    'Content-Type': 'application/json'
}

what_exec_you_did = input('What exercise you did?\n')


syndigo_response = requests.post(SYNIDGO_URL,headers = syndigo_headers,json={"query": what_exec_you_did})
syndigo_response_json = syndigo_response.json()

sheety_headers = {
    'Authorization': os.environ.get('SHEETY_HEADER')
}
sheety_body={
    'workout':{
        'date':dt.datetime.now().strftime('%d/%m/%y'),
        'time':dt.datetime.now().strftime('%H:%M:%S'),
        'exercise':syndigo_response_json['exercises'][0]['name'],
        'duration':syndigo_response_json['exercises'][0]['duration_min'],
        'calories':syndigo_response_json['exercises'][0]['nf_calories'],
    }
}

sheety_post = requests.post(SHEETY_URL,json=sheety_body,headers=sheety_headers)

