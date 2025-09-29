# https://leetcode.com/problems/add-two-numbers/description/
def addTwoNumbers(l1: [int], l2: [int]) -> [int]:
  newList = []
  keepOne = False
  for index, val in enumerate(l1):
    a = l1[index]
    b = l2[index] if len(l2) > index else 0
    carryOver = 1 if keepOne else 0

    print(f"summing {str(a)} plus {str(b)} carryover: {str(carryOver)}")    	
    sum = a + b + carryOver
    if sum > 9:
      newList.append(sum - 10)
      keepOne = True
    else:
      newList.append(sum)
      keepOne = False
            
  if keepOne:
    newList.append(1)        
  return newList

def addTwoNumbers(l1: [int], l2: [int]) -> [int]:
  sum_result = int("".join(str(x) for x in l1[::-1])) + int("".join(str(x) for x in l2[::-1]))
  result_list = []
  for x in list(str(sum_result))[::-1]:
    result_list.append(int(x))
  return result_list


l1 = [2,4,3]
l2 = [5,6,4]

print("case where l1 = [2,4,3], l2 = [5,6,4], expected [7,0,8]")
print(addTwoNumbers(l1, l2))


l1 = [0]
l2 = [0]
print("case where l1 = [0], l2 = [0], expected [0]")
print(addTwoNumbers(l1, l2))


l1 = [9,9,9,9,9,9,9]
l2 = [9,9,9,9]
print("case where l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9], expected [8,9,9,9,0,0,0,1]")
print(addTwoNumbers(l1, l2))

