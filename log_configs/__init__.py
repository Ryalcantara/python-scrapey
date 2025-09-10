import logging

class Logging:
    
    def __init__(self):
        self.log_config = logging.basicConfig(
        level=logging.INFO,  
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('scraper.log'), 
            logging.StreamHandler() 
        ])