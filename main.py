import requests

def get_posts():
    url = 'https://hn.algolia.com/api/v1/search?query=python'
    response = requests.get(url)

    if response.status_code == 200:
        print("Request was successful!")
    else:
        print(f"Failed to retrieve data. Status code: {response.status_code}")

    data = response.json()
    hits = data['hits']
    print(len(hits))
    
    print(hits[0])
    
    for h in hits:
        print(h['title'])
        print(h['author'])
    