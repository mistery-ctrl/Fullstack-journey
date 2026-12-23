""" import requests """
""" url="https://jsonplaceholder.typicode.com/users/1"
response=requests.get(url)
data=response.json()
print(data)
 """
""" try:
    url="https://jsonplaceholder.typicode.com/users/1"
    response=requests.get(url)
    response.raise_for_status()
    data=response.json()
    print(data)
except requests.exceptions.RequestException as e:
    print("API Error:",e) """

#Mini project:Random user information
""" 
try:
    url="https://randomuser.me/api"
    response=requests.get(url,timeout=5)
    response.raise_for_status()
    data=response.json()
    user=data["results"][0]
    name=user["name"]["first"]
    email=user["email"]
    country=user["location"]["country"]
    print("USER INFORMATION")
    print("----------------------")
    print("Name:",name)
    print("Email:",email)
    print("Country:",country)
except requests.exceptions.RequestException as e:
    print("Error:",e)
 """

#Tasks in claude...
#1)Fetch
import requests
""" url="https://jsonplaceholder.typicode.com/posts/9999"

response=requests.get(url,timeout=10) """
""" print(response.status_code)

#2)response.json()
data=response.json()

#3)Fetch all posts and print the first 5 title using a loop
for post in data[:5]:
    print(post["title"]) """

#4)Fetch /posts/9999, check the status code and print a friendly message if it isn't 200
""" print(response.status_code)
if response.status_code==200:
    data=response.json()
    print(data)
else:
    print("Bad connection") """


#5)Wrap the request in try/except requests.exceptions.RequestException

try:
    url="https://jsonplaceholder.typicode.com/posts/1"

    response=requests.get(url,timeout=10)
    data=response.json()
    print(data)
except requests.exceptions.RequestException as e:
    print("Error:",e)