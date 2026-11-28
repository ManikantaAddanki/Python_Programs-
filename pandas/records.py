# import pandas as m

# # # st = []
# # # n = int(input("Enter records of students: "))
# # # for x in range(n):
# # #    s = []
# # #    std_id = int(input("enter std id: "))
# # #    std_name= input("enter std name: ")
# # #    std_age= int(input("enter std age: "))
# # #    st.append([std_id,std_name,std_age])

# # # df = m.DataFrame(st,columns=['std_id','std_name','std_age'])
# # # print(df) 



# "dataframe"

# import pandas

# emp = [[101,'manikanta','manikanta29@gmail.com',22,30000],
#        [102,'praveen','praveen27@gmail.com',25,40000],
#        [103,'harini','harini12@gmail.com',28,60000],
#        [104,'sruthi','sruthi05@gmail.com',34,80000]
#        ]

# df = pandas.DataFrame(emp,columns=['emp_id','emp_name','email','age','salary'])

# print(df.head(1))
# print(df.tail(2)) #last records
# print(df.info) #info is used to print total records of dataframe 
# print(df.describe()) #describe provides statistical info about numerical columns
# print(df.loc[2,'email']) #loc is used to access the rows and columns #to access single row, single columns 
# print(df.loc[3,['email','age']]) #to access single row and multiple columns 
# print(df.loc[[0,2]]) #to access multiple rows 
# print(df('emp_name'))
# print(df.loc[:,'emp_name'])
# print(df[['email','age']]) #to access multiple columns 
# print(df.loc[[0,2,3],['emp_id','emp_salary']])
# print(df.loc[0:3])#range of rows 
# print(df.loc[0:3,'emp_name'])#range of rows and one columns
# print(df.loc[0:3,'email','salary','age'])#range of rows and multiple columns
# print(df.loc[(df[age<=24 or | salary<30000])])


import pandas as pd
res = [['manikanta','22','python',85,'Hyderabad'],
       ['praveen','25','java',77,'Vijayawada'],
       ['harini','28','ds',85,'Vizag'],
       ['sruthi','34','aiml',85,'Vizag'],
       ['venkat','35','java',85,'Hyderabad'],
       ['rushi','32','python',85,'Chennai']]

df = pd.DataFrame(res,columns=['name','age','course','marks','city'])
# print(df.loc[(df['name'].str.startswith('v')) | (df['marks']>80)])

# df.loc[df['marks']>80,'Grade']= 'A'
# df.loc[df['marks']<80,'Grade']= 'B'

# # df.loc[df['marks']>80, 'marks']  += 5
# print(df)

print(df.loc[df['course'].isin(['java','ds'])])

















