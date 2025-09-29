import unittest

# https://leetcode.com/problems/zigzag-conversion/description/


def fn(string: str, rows: int): 
  going_down = True
  max_row = rows - 1 
  matrix = [[[] for x in range(len(string))] for i in range(rows)]
  x = 0
  y = 0

  for char in string:
    matrix[x][y].append(char)
    if going_down:
      if x == max_row:
        going_down = False
        y += 1
        x -= 1
      else:
        x += 1
    else:
      if x == 0:
        going_down = True
        x += 1
        
      else:
        x -= 1
        y += 1
  

  # pretty print
  for row in matrix:
    flatten_list = [x[0] if len(x) > 0 else "#" for x in row]
    print("".join(flatten_list))
  
  output_string = ""
  for row in matrix:
    flatten_list = [x[0] if len(x) > 0 else "" for x in row]   
    output_string += "".join(flatten_list)
  return output_string 

class TestStringMethods(unittest.TestCase):
  def test_case_one(self):
    self.assertEqual(fn("PAYPALISHIRING",3), "PAHNAPLSIIGYIR")

  def test_case_two(self):
    self.assertEqual(fn("PAYPALISHIRING",4), "PINALSIGYAHRPI")

  def test_case_thre(self):
    self.assertEqual(fn("A", 1), "A")



if __name__ == '__main__':
  unittest.main()
