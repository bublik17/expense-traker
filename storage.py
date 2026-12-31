import csv
import os
import logging
logging.basicConfig(filename='ETLogs.log',level=logging.INFO,filemode='a')
logger = logging.getLogger(__name__)

def add_csv(expence : object) -> None:
    if(os.path.exists("expenses.csv")):
        pass
    else:
        file = open("expenses.csv", "w")
        file.close()
    add_header(is_header_needed())
    with open("expenses.csv","a",newline='') as file:
        fields = ['object','category','amount','data']
        writer = csv.DictWriter(file,fieldnames=fields)
        writer.writerow({'object' : expence.obj,'category' : expence.category, 'amount' : expence.amount,'data' : expence.data})

def is_header_needed() -> bool:
    """this function is checking file size of our csv file and returns bool, True - if file emptym False- if its not"""
    if(os.path.getsize("expenses.csv") <= 0):
        logger.info('header needed returned True')
        return True
    else:
        logger.info('header wasnot needed returned False')
        return False
    
def add_header(need : bool) -> None:
    """this function exists to write a header if file is empty take True if header needs to be write or False if its not needed"""
    if(need == True):
        logger.info('header was created')
        with open("expenses.csv","a", newline='') as file:
            fields = ['object','category','amount','data']
            writer = csv.DictWriter(file,fieldnames=fields)
            writer.writeheader()
    else:
        #log pishem header a a
        logger.info('header was not created')

def get_all():
    if(os.path.exists("expenses.csv")):
        with open("expenses.csv","r",newline='') as file:
                reader = csv.DictReader(file)
                read = []
                for row in reader:
                    read.append(row)
                return read
    else:
        print("file dosent exist")
        return []