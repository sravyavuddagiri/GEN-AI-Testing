sent=" Cart Total Wrong "
print(sent.strip().upper())
bug="BUG-2026-0457"
parts=bug.split("-")
print("year",parts[1],"number",parts[2])
results=["pass","pass","pass","fail","fail","fail"]
print("no of pass:",results.count("pass"),"pass percentage",(results.count("pass")/6)*100)
answer="Fees are due on 10 January"
ans=("10 January" in answer)
if ans== True:
  print("PASS")
else:
  print("FAIL")
que="REQ-03,REQ-04,REQ-05"
ids=que.split(",")
for id,i in enumerate(ids,1):
  print(i,":",id)

