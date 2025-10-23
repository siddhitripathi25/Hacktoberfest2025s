def add_two_numbers(num1, num2):
    carr=0
    p=0
    d=0
    while num1>0 or num2>0 or carr>0:
        x=num1%10
        y=num2%10
        num1=num1//10
        num2=num2//10
        s=x+y+carr
        if s>9:
            h=s%10
            d=(h*10**p)+d
            carr = 1
        else:
        
            d=(s*10**p)+d
            carr = 0
        p+=1
    return d
