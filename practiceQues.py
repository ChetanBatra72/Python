# count each item in ["a","b","a","c","a"]
di ={}; #Empty declartion of a dictonary
lst = ["a","b","a","c","a"]
for x in lst:
   if(x in di):
      di[x] = di[x] + 1;
   else:
      di[x] = 1;

#printing results
print(f"result is:{di}");
      
      

