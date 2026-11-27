import sys 
def ind_to_usd(a,r):

    return a/r

if __name__=="__main__":
    amount = float(sys.argv[1])
    rate = float(sys.argv[2])
    money = ind_to_usd(amount,rate)
    print("exchange rate rupees to dollars :",money)