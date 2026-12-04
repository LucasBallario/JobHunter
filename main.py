import requests



def get_posts():
    url = 'https://hn.algolia.com/api/v1/search_by_date'
    

    params = {
        'tags': 'story,author_whoishiring',
        'hitsPerPage': 50 
    }

    response = requests.get(url,params=params)

   

    if response.status_code == 200:
        print("Request was successful!")
    else:
        print(f"Failed to retrieve data. Status code: {response.status_code}")

    data = response.json()
    hits = data['hits']
    print(len(hits))
    
    print(hits[0])

    return hits

    


    

def find_posts(hits):
    for h in hits:

        if 'Who is hiring?' in h['title']:
           post_id = h['objectID']
           return post_id

    return None

posts = get_posts()
results = find_posts(posts)  
if results is None:
    print('There is no post')
else:
    print(results)   
