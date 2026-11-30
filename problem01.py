from linked_list import first, rest, is_link, link

def list_to_linked(x):
  """
  takes in a list and returns a linked list with the same data in the same order

  >>> list_to_linked([1,2,3,4])
  [1, [2, [3, [4, 'empty']]]]
  >>> list_to_linked([5,6,7,8])
  [5, [6, [7, [8, 'empty']]]]
  """
  result='empty'
  i=len(x) -1
  while i>=0:
    result=link(x[i], result)
    i-=1
  return result
