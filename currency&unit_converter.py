
def currency(conversion,num):
    if conversion=="1":
        #EUR-USD
        return num*1.05
    elif conversion=="2":
        #USD-EUR
        return num/1.05
    elif conversion=="3":
        #EUR-GBP
        return num*0.83
    elif conversion=="4":
        #GBP-EUR
        return num/0.83

    else:
        return "invalid choice"
    

    
    
def temperature(conversion,num):
    #celsius to fahrenheit
    if conversion=="1":
        return ((num*(9/5))+32)
    #fahrenheit to celsius
    elif conversion=="2":
        return ((num-32)*(5/9))
    
    else:
        return "wrong choice"
        
    
    
def Distance(conversion,num):
    #kilometres-miles
    if conversion=="1":
        return (num/1.609344)
    #miles-kilometres
    elif conversion=="2":
        return (num*1.609344)
    else:
        return "wrong choice"
    
    
    
    
    
    
def maih():  
    


print("1. EUR to USD","\n", 
      "2. USD to EUR","\n", 
      "3. EUR to GBP","\n", 
      "4. GBP to EUR")
