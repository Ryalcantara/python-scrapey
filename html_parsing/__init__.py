from bs4 import BeautifulSoup
import json
import logging
import os

class SetEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, set):
            return list(obj)  
        return super().default(obj)
    
class HTMLParsing:
    
    def __init__(self):
         self.css_content_flat = json.loads(os.getenv('CSS_CONTENT_FLAT'))
         
    
    async def fetch(self, session, page_url):
        async with session.get(page_url, ssl=False) as response:
                text = await response.text()
                page_parse =  BeautifulSoup(text, "html.parser")
                res = await self.elements(page_parse, page_url)
        return res     
    
                  
    async def elements(self, soup, page_url):
        print(f"processing: {page_url}")
        list = []
        body = soup.find("div", class_=os.getenv('BODY_TAG'))
        descendant_list = []
        if body is None:
            logging.error(f"Fetching failed in {page_url}")
            return json.dumps([])
        for descendant in body.descendants:
            title = {}
            if(descendant.name):
                word_attributes_dict = {}
                if(descendant.get('class', None) == [os.getenv('TITLE')]):
                        title.update({"title": descendant.get_text()})
                        list.append(title)
                class_name = " ".join(descendant.get('class') or [])
                value =  self.css_content_flat.get(class_name, None) 
                if value:
                    children = descendant.find_all("a")
                    if children:
                        for links in children:
                            link = links.get('href')
                            word_attributes_dict.update({value : [ links.get_text(), link[13:18]]})
                    else:
                        word_attributes_dict.update({value : descendant.get_text()})
                if word_attributes_dict :
                    descendant_list.append(word_attributes_dict)
        list.append(descendant_list)

        
        json_dict = json.dumps(list, cls=SetEncoder)
        
        
        return json_dict
      
     