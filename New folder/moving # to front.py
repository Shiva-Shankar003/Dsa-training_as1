s = "Move#Hash#to#Front"

count = s.count('#')
new_string = '#' * count + s.replace('#','')

print(new_string)