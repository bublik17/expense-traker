import storage as st
from datetime import datetime as dt
import logging
logging.basicConfig(filename="ETLogs.log",filemode='a', level=logging.INFO)
logger = logging.getLogger(__name__)

day = dt.today().strftime("%d")
m = dt.today().strftime("%m")
logger.info("day and month got correctly")
class expence():
    """this class used for creating expense with all fields needed"""
    def __init__(self,obj : str,category : str,amount : float, data : list[int]):
        self.obj = obj
        self.category = category
        self.amount = amount 
        self.data = data

class Expence_Tracker():
    """this class meant to be to rule all expenses and comunicate with user"""
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense1 : expence):
        """this function adds expenses into file named expenses.csv besids that also in self.expenses list but this list ist used anywhere for now"""
        self.expenses.append(expense1)
        st.add_csv(expense1)
        logger.info("expense was added sucsesfully")

    def see_all(self):
        """this function just prints all expenses saved"""
        read = st.get_all()
        print(read)
        logger.info("all expenses was printed")

    def sort_by_day(self, data : int, month : int) -> None:
        """this function is sorting by day and month and shows onlu expenses that are in correct range"""
        logger.info("sort_by_day started")
        read = st.get_all()
        for row in read:
            a = row.values()
            b = list(a)[3]
            dd  = ''
            mm = ''
            point = 0
            for i in b:
                if(i != ','):
                    if(i == '[' or i == ']'):
                        continue
                    dd += str(i)
                else:
                    if(point == 0):
                        point = 1
                        continue
                    if( i != ','):
                        if(i == '[' or i == ']'):
                            continue
                        mm += str(i)
                    break
            dd1 = ''
            pt = 0
            for i in dd:
                if(pt == 0):
                    if(i != ' '):
                        dd1 += str(i)
                    else:
                        pt = 1
                elif(pt == 1):
                    if(i != ' '):
                        mm += str(i)
            if(int(mm) <= int(m)):
                if(int(mm) >= int(month)):
                    if(int(dd1) <= int(day)):
                        if(int(dd1) >= int(data)):
                            print(row)
                            logger.info("got correct dd and mm")

    def filter_based_amount(self,amount : float) -> None:
        """this function used to filter by amount criteria"""
        logger.info("filter based started")
        read = st.get_all()
        for row in read:
            if(float(row['amount']) >= amount):
                print(row)
                logger.info("printed filtered based on amount")
    
    def sum_only(self) -> float:
        """this function meants to be to count summ of all expenses"""
        logger.info("sum only started")
        read = st.get_all()
        s = 0
        for row in read:
            s += float(row['amount'])
        return s


    