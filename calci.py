r_t=100000     #for 100k resistor#
r_t1=10000     #for 10k resistor
r_t2=1000      #for 1k resistor
n1=256         #no of bits
n2=1024        #no of bits
d=int(input("Enter the value of d:"))    #digital bits
r_w=50    #wiper resistance

#for 100k resistor
if d<255:
    r_step=r_t/(n1-1)
    r_aw=d*r_step +r_w
    r_wb=(n1-1-d)*r_step+r_w
    print("====FOR A 8 BIT POT====")
    print("------100k resistor----")
    print("Resistance across the high and wiper teminal:",round(r_aw,2))
    print("Resistance across the wiper and lower teminal:",round(r_wb,2))
    #for 10k resistor#
    r_step1=r_t1/(n1-1)
    r_aw1=d*r_step1+r_w
    r_wb1=(n1-1-d)*r_step1+r_w
    print("------10k resistor----")
    print("Resistance across the high and wiper teminal:",round(r_aw1,2))
    print("Resistance across the wiper and lower teminal:",round(r_wb1,2))
 #for 1k resistor
    r_step2=r_t2/(n1-1)
    r_aw2=d*r_step2+r_w
    r_wb2=(n1-1-d)*r_step2+r_w
    print("------1k resistor----")
    print("Resistance across the high and wiper teminal:",round(r_aw2,2))
    print("Resistance across the wiper and lower teminal:",round(r_wb2,2))
else:
    print("for a 8 BIT pot the d value must be less than 255")
#for 100k resistor
r_step=r_t/(n2-1)
r_aw=d*r_step +r_w
r_wb=(n2-1-d)*r_step+r_w
print("====FOR A 10 BIT POT====")
print("------100k resistor----")
print("Resistance across the high and wiper teminal:",round(r_aw,2))
print("Resistance across the wiper and lower teminal:",round(r_wb,2))

#for 10k resistor
r_step1=r_t1/(n2-1)
r_aw1=d*r_step1+r_w
r_wb1=(n2-1-d)*r_step1+r_w
print("------10k resistor----")
print("Resistance across the high and wiper teminal:",round(r_aw1,2))
print("Resistance across the wiper and lower teminal:",round(r_wb1,2))

#for 1k resistor
r_step2=r_t2/(n2-1)
r_aw2=d*r_step2+r_w
r_wb2=(n2-1-d)*r_step2+r_w
print("------1k resistor----")
print("Resistance across the high and wiper teminal:",round(r_aw2,2))
print("Resistance across the wiper and lower teminal:",round(r_wb2,2))
