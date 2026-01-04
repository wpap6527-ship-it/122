class elements:
       def twosum(self , nums , target):
           lookup={}
           for i, num in enumerate(nums):
              print(lookup)
              if target-num in lookup:
                  return (lookup[target-num],i)
              lookup[num]=i


value = int(input("enter a sum for which  you want to make this search  "))
print("index1=%d, index2=%d "% elements().twosum((10,20,30,40,50,607,80,90),value))

