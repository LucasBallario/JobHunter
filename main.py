import requests
import time
import json 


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


def pagination(post_id):
   

    params = {
        'tags' : f'comment,story_{post_id}',
        'hitsPerPage' : 100,
    }
    hits_list = []
    
    url = 'https://hn.algolia.com/api/v1/search_by_date'
    response = requests.get(url,params=params)
    if response.status_code == 200:
        data = response.json()

        pages = data['nbPages']
        hits_list.extend(data['hits'])

   
    for page in range(1,pages + 1):
        params['page'] = page
        url = 'https://hn.algolia.com/api/v1/search_by_date'
        response = requests.get(url,params=params)
        time.sleep(1)
        if response.status_code == 200:
            data = response.json()
            hits = data['hits']
            hits_list.extend(hits)

    
    return hits_list

def filter_comments(hits,post_id):
    comments = []
    for h in hits:
        parentid = h['parent_id']
        
        if parentid == post_id:
            comments.append(h)
    
    return comments

def save_comments(comments):
    with open('comments.json', 'w') as file:
        json.dump(comments,file)

def load_comments():
    with open('comments.json','r') as file:
        comments = json.load(file)

    return comments