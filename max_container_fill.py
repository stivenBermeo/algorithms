import unittest

# https://leetcode.com/problems/longest-substring-without-repeating-characters/description/


def scan(columns, array_size_scan):
  all_pairs_results = []
  scan_columns_length = len(columns) - array_size_scan
  for position in range(1 + array_size_scan):
    scan_columns = columns[position:(scan_columns_length+position)]
    print(f"Scanning {scan_columns_length} {scan_columns}")
    left_container_column = scan_columns[0]
    right_container_column = scan_columns[-1]
    lowest_container_column = left_container_column if left_container_column < right_container_column else right_container_column
    container_held_amount = (scan_columns_length-1)*lowest_container_column
    print(f"\t{left_container_column}-{right_container_column} {container_held_amount}")
    all_pairs_results.append((scan_columns, container_held_amount))

    
  return all_pairs_results
  
def fn(columns: list[int]):
  candidate = ([], 0)
  print(f"given set {columns}")
  for array_size_scan in range(len(columns) - 1):
    scan_results = scan(columns, array_size_scan)
    for result_tuple in scan_results:
      if candidate[1] < result_tuple[1]:
        candidate = result_tuple
  
  return candidate[1]
    


class TestStringMethods(unittest.TestCase):
  def test_case_one(self):
    self.assertEqual(fn([1,8,6,2,5,4,8,3,7]), 49)

  def test_case_two(self):
    self.assertEqual(fn([1,1]), 1)



if __name__ == '__main__':
  unittest.main()
