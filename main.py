# empty dictionary
my_dict = {}
# dictionary with integer keys
my_dict_int = {1: 'apple', 2: 'ball'}
# dictionary with mixed keys
my_dict_mixed = {'name': 'John', 1: [2, 4, 3]}
my_dict= {'name': 'John', 'age': '26'}
# Output: John
print(my_dict['name'])
print(my_dict.get('age'))
# update value 
my_dict['age'] = 27
print(my_dict)
# add item
my_dict['address'] = 'Downtown'
print(my_dict)
# remover particular element
my_dict.pop('age')
print(my_dict)
# remove all the elements
my_dict.clear()
print(my_dict)

