import unittest

# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/


def fn(inputString: str):
  strings = []
  string = ""
  for char in inputString:
    # print(f"{string}, {char}")
    if char in string:
      strings.append(string)
      string = char
    else:
      string = string + char
  strings.append(string)
  # print(strings)
  strings.sort(key=lambda x: len(x))
  # print(strings)
  longest_string = strings[-1]
  return [longest_string, len(longest_string)]


class TestStringMethods(unittest.TestCase):
  def test_case_one(self):
    self.assertEqual(fn("abcabcbb"), ["abc", 3])

  def test_case_two(self):
    self.assertEqual(fn("bbbbb"), ["b",1])

  def test_case_thre(self):
    self.assertEqual(fn("pwwkew"), ["wke", 3])



if __name__ == '__main__':
  unittest.main()
