'''
str:
    text
syntax:
    var = "char"
'''

# course = "web development"
# print(type(course)) # --------<class 'str'>
# city = "bangalore"
# product = "laptop"
# print(type(city)) #--------<class 'str'>
# print(type(product)) #--------<class 'str'>  

'''
Index number: each character ko ek index number assign kiya jata hai
    index number start hota hai 0 se
    indexing positive and negative dono hota hai
    positive indexing: left to right
    negative indexing: right to left
    
    use for accessing the character from the string
    
    single character ko access karne ke liye hum index number ka use karte hai

    indexing : single character ko access karne ke liye 
    slicing: substring ko access karne ke liye

    syntax: string[index_number]'''

# name="pranav"
# #indexing ===>var[index]
# print(name[1]) #r
# char = name[-2] #assign krna
# print(char) #a

# course = "web development"
# print(type(course))

# print(course[-5]) 
# print(course[-13])
'''
slicing: 
    substring ko access karne ke liye, ya multiple character ko access karne ke liye 

syntax:
    var[start_index:end_index:step_value]

start_index: starting index number of the substring
end_index: ending index number of the substring
step_value: step value for the slicing operation
            for --->+value
            rev.---->-value
'''
city="rameshwaram"
#var=[SI:EI:SV]
print(city[0:4:1]) #rame 
print(city[-3:-6:-1]) #war
print(city[2:-5:1])  

institute="the kiran academy"
print(institute[-1:-8:-1])
print(institute[-9:3:-1])
