import requests

url = "https://weatherapi-com.p.rapidapi.com/current.json"

querystring = {"q":"13.02, 101.0"}

headers = {
	"X-RapidAPI-Key": "76c3e4757bmsh422b31f7c543ffbp109163jsn6912384b1563",
	"X-RapidAPI-Host": "weatherapi-com.p.rapidapi.com"
}

response = requests.get(url, headers=headers, params=querystring)
data = response.json()

print(data)
