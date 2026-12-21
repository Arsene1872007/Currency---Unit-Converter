
def currency(choice,num):
    if choice=="1":
        #EUR-USD
        return num*1.05
    elif choice=="2":
        #USD-EUR
        return num/1.05
    elif choice=="3":
        #EUR-GBP
        return num*0.83
    elif choice=="4":
        #GBP-EUR
        return num/0.83

    else:
        return "invalid choice"
    

    
    
    
    
def temperature():
    
    
    

def Distance():
    
    
    
    
    
def maih():  
    


print("1. EUR to USD","\n", 
      "2. USD to EUR","\n", 
      "3. EUR to GBP","\n", 
      "4. GBP to EUR")
