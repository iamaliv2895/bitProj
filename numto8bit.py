def bitTransfer (x,size) :
    counter = 0
    sum = 0
    stringreturned = ""
    loopcounter = 0
    bits = []
    if(loopcounter == 0):
        if(x< 0):
            bits.append("0")
        else:
            bits.append("1")
    while(loopcounter < size):
        if(sum+pow(2,(size-1-loopcounter)) <= x):
            sum += pow(2,size -1 -loopcounter) 
            bits.append("1")
        else:
            bits.append("0")
        loopcounter = loopcounter +1
    loopcounter = 0
    while(loopcounter < len(bits)):
        stringreturned += bits[loopcounter]
        loopcounter = loopcounter +1
    return stringreturned
print(bitTransfer(42,8))