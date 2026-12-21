tid="TC_LOGIN_007"
print(tid[0:2])
print(tid[3:8])
print(tid[-3:])
print(tid[::-1])

results=["PASS","FAIL","PASS","PASS"]
results.append("FAIL")
print(len(results),results.count("FAIL"))
parts="TC_LOGIN_007".split("_")
print(parts,parts[1])
env=("staging","Chrome",120)
env[0]="prod"