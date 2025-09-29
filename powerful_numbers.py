import unittest

def fn(start: int, finish: int, limit: int, suffix: str):
  # print("\n\n\n")
  output = []

  def validate(value):
    str_value = str(value)
    suffix_position = len(str_value) - len(suffix)
    value_suffix = str_value[suffix_position:len(str_value)]
    value_prefix = str_value[0:suffix_position]    

    # print(f"Validating '{str_value}'")
    # print(f"Suffix '{value_suffix}'")
    # print(f"Prefix '{value_prefix}'")

    if value < start or value > finish:
      # print(f"Value out of range")
      return False

    if value_suffix != suffix:
      # print("Suffix Validation Failed")
      return False

    for digit in value_prefix:
      if int(digit) > limit:
        # print("Prefix range validation Failed")
        return False
    
    return True
  
  def flat_map(list):
    output = []
    for x in list:
      for q in x:
        output.append(q)
    return output


  def concat(x: str, r: int):
   combinations = [x + str(q) for q in list(range(limit+1))[1:]]
   if r < 1: 
     return combinations
   else:
     recursive = [concat(q,r -1) for q in combinations]
     return flat_map(recursive)
  

  max_digits = len(str(finish))
  max_prefix = max_digits - len(suffix)

  if validate(int(suffix)):
    output.append(int(suffix))

  # print(f"max_prefix {max_prefix}")
  for digits in range(max_prefix):
    combinations = concat("", digits - 1)
    # print("Combinations")
    # print(combinations)
    for combination in combinations:
      candidate = int(str(combination) + suffix)
      if validate(candidate):
        output.append(candidate)

  return output  


class TestStringMethods(unittest.TestCase):
  def test_case_one(self):
    self.assertEqual(fn(1, 6000, 4, "124"), [124, 1124, 2124, 3124, 4124])

  def test_case_two(self):
    self.assertEqual(fn(15, 215, 6, "10"), [110, 210])

  def test_case_thre(self):
    self.assertEqual(fn(1000, 2000, 4, "3000"), [])



if __name__ == '__main__':
  unittest.main()
