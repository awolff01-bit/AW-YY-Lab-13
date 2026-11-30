import linked_list

def linked_to_list(x):
  """
  takes in a linked list and returns a list with the same data order

  >>> linked_to_list([1,[2,[3,[4,'empty']]]])
  [1, 2, 3, 4]
  >>> linked_to_list([5,[6,[7,[8,'empty']]]]
  [5, 6, 7, 8]
  """
  result=[]
  while x != 'empty':
    result.append(first(x))
    x=rest(x)
  return result
