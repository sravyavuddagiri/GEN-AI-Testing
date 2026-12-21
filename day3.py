for i in range(1,11):
  print(i)
count=0
list1=["PASS","FAIL","PASS"]
for l in list1:
  if l=="PASS":
    count=count+1
print(count)

list2=[17,18,60,60]
for l in list2:
  if l>=18 and l<=60:
    print("valid")
  else:
    print("invalid")
    
list3=[{"id":1,"priority":"high"},{"id":2,"priority":"high"},{"id":3,"priority":"low"}]
list4 = [ids["id"] for ids in list3 if ids["priority"] == "high"]
print(list4)

results = [True, False, True, True, False, True, True, False, True, True]

correct = results.count(True)

accuracy = (correct / len(results)) * 100

print("Accuracy:", accuracy, "%")