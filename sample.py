tid="TC_LOGIN_007"
print(tid[0:2])
print(tid[3:8])
print(tid[-3:])
print(tid[::-1])

#====================================
r=["PASS","FAIL","PASS","PASS"]
r.append("FAIL")
print(len(r),r.count("FAIL"))

p="TC_LOGIN_007".split("_")
print(p,p[1])

env=("staging","Chrome",120)
#env[0]="prod"

#=====================================

#1
a=" Cart Total Wrong "
print(a.strip().upper())

#2
b="BUG-2026-0457"
print(b[4:8])
print(b[9:])

#3
c=["PASS","FAIL","PASS","PASS","FAIL"]
print(c.count("PASS"))
print((c.count("PASS")*100)/len(c))

#4
d="Fees are due on 10 January"
if "10 January" in d:
    print("PASS")
else:
    print("FAIL")

#5
e="REQ-03,REQ-04,REQ-05"
lst=e.split(",")
for i, l in enumerate(lst):
    print(f"{i}:{l}")

