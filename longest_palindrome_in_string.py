import unittest

def is_palindrome(string):
  inverted_string = string[::-1]
  return string == inverted_string

def scan(string, offset):
  for position in range(1 + offset):
    scan_string_length = len(string) - offset
    scan_string = string[position:scan_string_length]
    print(f"Scanning {scan_string_length} {scan_string}, palindrome: {str(is_palindrome(scan_string))}")
    if (is_palindrome(scan_string)):
      return scan_string
  return False
  

def fn(input_string: str):
  print(f"given string {input_string}")
  for x in range(len(input_string) - 1):
    scan_result = scan(input_string, x)
    if (scan_result != False):
      return scan_result


class TestStringMethods(unittest.TestCase):
  def test_case_one(self):
    self.assertEqual(fn("babad"), "aba")

  def test_case_two(self):
    self.assertEqual(fn("cbbd"), "bb")



if __name__ == '__main__':
  unittest.main()
