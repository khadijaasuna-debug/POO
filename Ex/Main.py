import re
mot = "+212-689-368513"
exp_reg=r"(0|\+212-)(6|5|7)[0-9]{2}-[0-9]{6}"
if re.match(exp_reg,mot):
 print("format correct")
else:
 print("format incorrect")

name="Khadija"
naèex=r"[a-z]+$"
if re.match(naèex,name):
   print("v")
else:
   print("F")

email = ["khadijamasrour61@ofppt.ma","khadijsrour61@gm.com","khadijamas1@ofppt.ma","khad1@gmail.com"]
exp_re=r"[a-z]+[0-9]*.(@gmail\.com|@ofppt\.ma)"
for i in range(len(email)):
    if re.match(exp_re,email[i]):
        print("format correct")
    else:
        print("format incorrect")