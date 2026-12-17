# file=open("input and output file/file.txt","r")
# data=file.read()
# print(data)
# file.close()

# file=open("input and output file/file.txt","w")

# data=file.write("thanks sir")
# print(data)
# file.close()


# file=open("input and output file/file.txt" ,"r")
# data=file.read()
# print(data)
# file.close()


# file=open("input and output file/file.txt","w")
# data=file.write("thanku so much")
# print(data)
# file.close()


#Write a program to write 5 student names into a file.  
# file=open("input and output file/file.txt","w")

# for i in range(1,6):
#     ip=input("enter name")
#     data=file.write(ip+"\n")
# file.close()

# print("5 student name enter successfully")    
    



# #Write a program to add text to an existing file using "a" mode.
# file=open("input and output file/file.txt","a")
# inp=input("enter string")
# data=file.write(inp +"\n")
# file.close()
# print("down")




# Write a program to read only the first line of a file.  
# file=open("input and output file/file.txt","r")
# data=file.readline(10)
# print(data)
# file.close()


#Write a program to read all lines using readlines().
# file=open("input and output file/file.txt","r")
# data=file.readlines("")
# print(data)
# file.close()




#Write a program to read a file line by line using a for loop.
# file=open("input and output file/file.txt","r")

# for i in file:
#     print(i,end="")



#Write a program to count the number of lines in a file.
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     count+=1
# print(count)    


#Write a program to count the number of words in a file
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     word=i.split()
#     count+=len(word)

# print(count)  
  



#Write a program to count the number of characters in a file.
# file=open("input and output file/file.txt","r")
# count=0

# for i in file:
#     count += len(i)
# print(count)        



#Write a program to count the number of vowels in a file.
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     for j in i:
#         if j in "aeiouAEIOU":
#             count+=1
# print(count)             




#Write a program to count the number of digits in a file.
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     for j in i:
#         if j.isdigit():
#             count+=1

# print(count)






#Write a program to count uppercase letters in a file.
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     for j in i:
#         if j.isupper():
#             count+=1

# print(count)



#Write a program to count lowercase letters in a file.
# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     for j in i:
#         if j.islower():
#             count+=1
# print(count)    


# file=open("input and output file/file.txt","r")

# count=0
# for i in file:
#     count+=1

# print(count)
# file.close()    


# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     word=i.split()
#     count+=len(word)

# print(count)
# file.close()    

# file=open("input and output file/file.txt","r")
# count=0
# for i in file:
#     for j in i:
#         count+=len(j)

# print(count)
# file.close()        






#Write a program to write multiple lines using writelines().
# file=open("file.txt","w")
# f=["good morning \n"
# "happy new year \n"
# "happy barth day \n"
# ]
# data=file.writelines(f)
# file.close()


#Write a program to check whether a file is empty.
# file=open("file.txt","r")
# data=file.read()

# if len(data)==0:
#     print("file is empty")
# else :
#     print("file is have")   

# file.close()




# #Write a program to search for a word in a text file.
# file=open("file.txt","r")
# word ="bikram"
# for i in file:
#     sp=i.split()
#     for j in sp:
#         if j==word:
#             found = True
# if found:
#      print("find the word")
# else:
#     print("don't find the word")    
               
# file.close()
     
#second way

# file = open("file.txt", "r")

# word = "bikram"
# data = file.read()

# if word in data:
#     print("Word found")
# else:
#     print("Word not found")

# file.close()




#Write a program to display only lines containing the word "Python".
# Write a program to display only lines containing the word "Python".

# data = open("file.txt", "r")

# for i in data:
#     if "Python" in i:
#         print(i)
# data.close()


# file = open("file.txt", "r")

# word = "bikram"
# data = file.read()

# if word in data:
#     print("Word found")
# else:
#     print("Word not found")

# file.close()





#Write a program to display the longest line in a file.
# file=open("file.txt", "r")
# #data=file.read()
# s=0
# for i in file:
#     if len(i)>s:
#         s+=len(i)
# print(s)




#Write a program to search for a word in a text file.
# file=open("file.txt", "r")
# s="bikram"
# for i in file:
#     if s in i:
#         print(i ,end="")

# file.close()        


#Write a program to replace a word in a text file
# file=open("file.txt", "r")
# data=file.read()
# data=data.replace("bikram","smile")
# file.close()
# file=open("file.txt", "w")
# data=file.write(data)
# file.close



#Write a program to display only lines containing the word "Python".
# file=open("file.txt", "r")
# s="python"
# for i in file:
#     if s in i:
#         print(i,end="")
# file.close()



#Write a program to display the longest line in a file.
# file=open("file.txt", "r")
# data=file.readlines()
# long=max(data , key=len)
# print(long,end="")
# file.close()


# Write a program to display the shorest line in a file.
# file=open("file.txt", "r")
# data=file.readlines()
# long=min(data , key=len)
# print(long,end="")
# file.close()



#Write a program to find the largest word in a file.
# file=open("file.txt", "r")
# li=[]
# for i in file:
#     s=i.split()
#     for j in s:
#         li.append(j)
# print(li)
# maxle=len(li[0])
# for i in li:
#     if len(i) >maxle:
#         maxle=len(i)
#     print(i)
# print(maxle)

# for p in li:
#     if len(p)==8:
#         print(p)
# file.close()


#Write a program to reverse the contents of a file.
# file=open("file.txt", "r")
# data=file.read()
# file.close()

# file=open("file.txt", "w")
# file.write(data[::-1])
# file.close()




#Write a program to store student details in a file and display them

# file=open("file.txt", "w")
# li=["name","age","branch","sec"]
# for i in li:
#     n=input(f"enter {i}")
#     data=file.write ( i+"-"+n + "\n")


# file.close()    





# file = open("file.txt", "w")

# li = ["name", "age", "branch", "sec"]
# student = {}

# for i in li:
#     n = input(f"Enter {i}: ")
#     student[i] = n

# file.write(str(student)+"\n")

# file.close()





# Write a program using with open() to read and write a file.
# with open("file.txt", "w") as file:
#     file.write("i am good")
# file.close()    

# with open("file.txt", "r") as file:
#   data=  file.read()
#   print(data)
# file.close()  



# import os

# if os.path.exists("file.txt"):
#     file = open("file.txt", "r")
#     print(file.read())
#     file.close()
# else:
#     print("File does not exist")







#What is a CSV file? Create a simple CSV file using Python.
# import csv
# with open("file.txt" ,"w" ,newline="") as file:
#     write =csv.writer(file)
#     write.writerow(["name", "age","branch"])
#     write.writerow(["Bikram" ,"22","cse"])
#     write.writerow(["swain","15","mec"])







#Import the csv module and read a CSV file.
# import csv

# with open("file.txt" ,"r") as file:
#     data=csv.reader(file)
#     for row in data:
#         print(row)


#Write student names into a CSV file.
# import csv
# with open("file.txt" ,"w",newline="") as file:
#     data=csv.writer(file)


#     for i in range(5):
#         name=input("enter name")
#         age=int(input("enter age"))    
#         data.writerow([name,age])


#Write student details with columns Name, Age, and Course.
# import csv

# with open("student.csv" , "w", newline="") as file:
#     data=csv.writer(file)


#     for i in range(3):
#         q=input("enter name")
#         w=int(input("enter age"))
#         e=input("enter course")
#         data.writerow([q,w,e])
        


# import csv
# with open("student.csv", "r" ,newline="") as file:
#     data=csv.reader(file)
#     for i in data:

#          print(i[0]) 




# import csv
# count=0
# with open("student.csv","r",newline="") as file:
#     data=csv.writer(file)


#     for i in file:
#         count+=1
        

# print(count)


#Find the student with the highest marks from a CSV file.
# import csv
# maxi=0
# with open("student.csv","r" ,newline="") as file:
#     data=csv.reader(file)
  

#     for i in file:
#         age=int(i[1])

#         if age>maxi:
#             maxi+=age
        

# print(maxi)            


































































