import asyncio
import aiohttp
from dotenv import load_dotenv
import os
import time
import json
from database_config import DatabaseConfig
import logging
from html_parsing import HTMLParsing

load_dotenv()
url = os.getenv('URL')
css_content_flat = json.loads(os.getenv('CSS_CONTENT_FLAT'))


class Main:
    def __init__(self):
        self.table = DatabaseConfig()
        self.table.make_table()
        self.html_parser = HTMLParsing()
    
    async def main(self):
       
        list = []
        async with aiohttp.ClientSession() as session:
            for i in range(1,int(os.getenv('PAGE_RANGE'))):
                if(i >= 1000):
                    index = 65
                elif(i >= 100):
                    index = 66
                elif(i >= 10):
                    index = 67
                else:
                    index = 68
                page_url = url[:index] + str(i) + ".html"
                task =  self.html_parser.fetch(session, page_url)
                list.append(task)
                
            res = await asyncio.gather(*list)
        
        for json_string in res:
            page_data = json.loads(json_string)
            
            if not page_data:
                logging.warning(f"Empty page_data found: {json_string}")
                continue
                
            if len(page_data) < 2:
                logging.warning(f"Insufficient data: {page_data}")
                continue
                
            if not isinstance(page_data[0], dict) or "title" not in page_data[0]:
                logging.warning(f"No title found in: {page_data[0]}")
                continue
            self.table.insert_word(page_data)
            
        self.table.close()


            

            
        
        
                    
start_time = time.time()
main = Main()
asyncio.run(main.main())
print("--- %s seconds ---" % (time.time() - start_time))