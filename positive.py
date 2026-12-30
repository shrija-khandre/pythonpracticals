Aim:task 1:To check whether a number is neither none or zero
def check_positive_number(number):
  assert number is not None and number!=0,\"Number should not be non none or zero"
  assert number>0,"number should be positive"
  return"positive number is valid"
  print(check_positive_number(10))
  #output:
  positive number is valid
