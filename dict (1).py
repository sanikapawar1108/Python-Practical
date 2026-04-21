#Dictionary operationsS
dict={'1':'A','2':'B','3':'c','4':'D','5':'E'}
print(dict['4'])
print(dict.get('2'))
print(list(dict.keys()))
print(list(dict.values()))
dict.pop('2')
print(dict)
dict.update({'6':'F','7':'G'})
print(dict)
dict.clear()
print(dict)