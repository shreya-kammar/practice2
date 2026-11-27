import sys 
def ind_to_usd(a):

    return a/98
def usd_to_ind(a):
    return a*98

if __name__=="__main__":
    amount = float(sys.argv[1])
   
    dollars= ind_to_usd(amount)
    print("exchange rate rupees to dollars :",dollars)
    rupees = usd_to_ind(amount)
    print("exchange rate dollars to rupees :",rupees)
