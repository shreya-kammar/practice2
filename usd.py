import sys 
def ind_to_usd(a):

    return a/98

if __name__=="__main__":
    amount = float(sys.argv[1])
   
    money = ind_to_usd(amount)
    print("exchange rate rupees to dollars :",money)