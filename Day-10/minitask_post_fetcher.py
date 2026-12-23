import requests,json
from collections import Counter
try:
    url="https://jsonplaceholder.typicode.com/posts"
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    data=response.json()
    for post in data[:10]:
        print("Title:",post["title"])
        print("Body:",post["body"])
        print("----------------------------------------")
    user_ids=[post["userId"]for post in data]
    post_count=Counter(user_ids)
    print(post_count)
    print("User IDs and their posts counts")
    for user_id,total in post_count.items():
        print(user_id,":",total)
    

    with open("posts.json","w")as f:
        json.dump(data[:10],f,indent=4)

except requests.exceptions.RequestException as e:
    print("Error:",e)