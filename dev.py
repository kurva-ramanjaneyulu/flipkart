# Question: Remove the duplicates 
# s="programming"
# result=" "
# for i in s:
#     if i not in result:
#         result=result+ i
# print(result)

# #Reverse
# s="welcone to scholorlogic"
# results=""
# for i in s:
#     result=i+result
# print(result)

# #Vowels find
# a="ramnjaneyulu"
# vowel=o
# const=0
# for i in s:
#     if ('A'<=i<='Z') or ('a'<=i<='z'):
#         if i in "AEIOUaeiou":
#             vowel=vowel+1
#         else:
#             const=const+1
# print(vowel,const)


#String Expand
s=input("Enter  the string")
result=""
for i in range(0,len(s),2):
    ch=s[i]
    num=int(s[i+1])
    result=result+ch*num
print(result)

#a3 and b2
