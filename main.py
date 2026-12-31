import expense as ex

i = 0
traker = ex.Expence_Tracker()
while(i != 6):
    print("===========WELCOME TO EXPENSES TRACKER=============")
    print("type in 1 to add expense, 2 - to see all, 3 - to see sorted by values, 4 - to see sum for all expences, 5 - to sort by day  6 to quit")
    while(1):
        try:
            inp = int(input())
        except ValueError:
            print("wrong value")
        else:
            break
    if(inp == 1):
        print("enter your object:")
        obj = input()
        print("enter category of this object:")
        cat = input()
        print("enter amount how much did it cost you:")
        while(1):
            try:
                am = float(input())
            except ValueError:
                print("wrong input!")
            else:
                break
        print("now enter date when you bout it in format like this [dd,mm,year]: ")
        print("now its time for dd:")
        while(1):
            try:
                dd = int(input())
            except ValueError:
                print("wrong input!")
            else:
                if(dd >=1):
                    if(dd <=31):
                        break
                    else:
                        print("wt how long is your month lasts???")
                else:
                    print("u know month cant contain negati days?")
        print("now its time for mm:")
        while(1):
            try:
                mm = int(input())
            except ValueError:
                print("wrong input!")
            else:
                if(mm >=1):
                        if(mm <=12):
                            break
                        else:
                            print("cant insert negative month buddy")
                else:
                    print("i dont think year contains that much months")
        print("now its time for year:")
        while(1):
            try:
                year = int(input())
            except ValueError:
                    print("wrong input!")
            else:
                if(year >=0):
                    break
                else:
                    print("umm no negative years are not alowed in here my friend")
        exp1 = ex.expence(obj,cat,am,[dd,mm,year])
        traker.add_expense(exp1)

    elif(inp == 2):
        traker.see_all()
    elif(inp == 3):
        print("enter amout here, you will see only expences that hier or equal than that amount")
        while(1):
            try:
                am1 = float(input())
            except ValueError:
                print("incorrect value given!")
            else:
                break
        traker.filter_based_amount(am1)
    elif(inp == 4):
        print(traker.sum_only())
    elif(inp == 5):
        print("please enter day start (it will show all expenses from that tay til today)")
        while(1):
            try:
                am2 = int(input())
            except ValueError:
                print("incorrect value given!")
            else:
                break
        print("please enter month start (it will show all expenses from that tay til today)")
        while(1):
            try:
                am3 = int(input())
            except ValueError:
                print("incorrect value given!")
            else:
                break
        traker.sort_by_day(am2,am3)
    elif( inp == 6):
        i = 6