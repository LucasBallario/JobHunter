import requests
import time
import json 
from bs4 import BeautifulSoup
from pathlib import Path
import os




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
thread_id = find_posts(posts)  
if thread_id is None:
    print('There is no post')
    exit()
else:
    print(thread_id)   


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
        
        if parentid == int(post_id):
            comments.append(h)
    
    return comments

def build_name(thread_id):
    check = os.path.exists(f'comments_{thread_id}.json')
    if check:
        return load_comments(thread_id)
    else:
        check_pagination = pagination(thread_id)
        save_comments(check_pagination,thread_id)
        return check_pagination


def save_comments(comments,thread_id):
    with open(f'comments_{thread_id}.json', 'w', encoding='utf-8') as file:
        json.dump(comments,file)

def load_comments(thread_id):
    with open(f'comments_{thread_id}.json','r', encoding='utf-8') as file:
        hits = json.load(file)

    return hits

def clean_comments(comments):
    cleaned_list = []
    
    for c in comments:
        html_text = c.get('comment_text')
        if html_text is None:
            continue
        text = BeautifulSoup(html_text , "html.parser").get_text(separator='\n', strip=True)
        cleaned_list.append({'id': c['objectID'], 'text': text})
    return cleaned_list



all_hits = build_name(thread_id)
print('Total traídos:', len(all_hits))

# Tipos de los dos valores que se comparan en filter_comments
print(type(all_hits[0]['parent_id']), type(thread_id))

comments = filter_comments(all_hits, thread_id)
print('Ofertas (primer nivel):', len(comments))

cleaned = clean_comments(comments)
print('Ofertas con texto:', len(cleaned))

for item in cleaned[:3]:
    print(item['id'])
    print(item['text'])
    print('-' * 40)

con_restos = [i for i in cleaned if '<' in i['text'] or '&#' in i['text'] or '&amp;' in i['text']]
print('Con restos de HTML:', len(con_restos))