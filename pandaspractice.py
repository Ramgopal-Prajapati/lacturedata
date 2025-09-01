
# it is use for filter data (pannel data is called pandas )
# fill missing value , insert value , remove value and so on 
# use in DS AND DA , and for making summury of data
# scientific calculation or research

# import pandas as pd 
# print(pd.__version__)


# ================ ======  create  tabuler data in pandas 
# data ={
#     "name":["gopal","ram","aayushi"],
#     "salary":[20000,25000,15000],
#     "age":[20,21,22]
# }  
# arr=pd.DataFrame(data)
# print("Value of :\n",arr)



# data={"months":["jan","feb","march","aprail","july"]}
# a=pd.DataFrame(data)
# print(a)

# def ram(value):
#     return value[0:3]
# a["newname"]=a["months"].map(ram)
# print(a)









#================== read excel file using pandas ===========

# data=pd.read_excel("salse.xlsx")
# # data=pd.read_csv("pizaa.csv")
# print(data)




#==================== exploring data in pandas================
# see what is (all about our data ) or data 
# default 5 values 

# data =pd.read_excel("salse.xlsx")
# print(data) # it will show minimum data entrys
# print(data.head(10))  # it will give you top  10 entrys
# print(data.tail(10))  # it will give you bottom  10 entrys

# print(data.info())   # see all information  data , entrys , column type and so on 

# print(data.describe()) # semthing about data 
# print(data.isnull())  # it will give answer in true false 
# print(data.isnull().sum()) # it will give sum 




#================= handle duplicate values in pandas =======

# data =pd.read_excel("salse.xlsx")
# print("Orignal data is  :\n\n",data)

# print(data.duplicated())  # see duplicate data in table 
# print(data["OrderID"].duplicated())  # see in perticuler column name 
# print(data["OrderID"].duplicated().sum())  # see in perticuler column name and sum



#============ remove duplicates =============

# print(data.drop_duplicates("OrderID"))  # it is use for remove dublicate in perticuler columns 
# print("Drop duplicate successfully")




#================= handling missing value ===============
# data =pd.read_csv("pizaa.csv")
# import numpy as np
# print(data.isnull().sum())
# print(data.dropna())  # it will remove entire row who has null value 
# data=data.replace(np.nan,"Ram") # it will replace entire null value to Ram
# print(data)

# data["Category"]=data["Category"].replace(np.nan,"gopal") # it will replace perticuler column value 
# print(data)

# print(data)
# print(data["BasePrice"].mean()) # calculate mean(average )



#=============== fill value ===================

# data =pd.read_csv("pizaa.csv")
# import numpy as np
# print(data)

# data=data.fillna("okey")  # fill entire null
# data=data.fillna(method="bfill")   # backword fill
# data=data.fillna(method="ffill")  # forward fill

# print(data)



#========================= column transformation ============================
# import pandas as pd
# df=pd.read_csv("pizaa.csv")

# print(data.head(3))

# it will give you answer yes or no values according to data 
# print("Old data is : \n",df)
# df.loc[(df["PizzaName"]==0),"Myname"]="No values"
# df.loc[(df["PizzaName"]!=0,"Myname")]="Yes values"
# print("new data is : \n",df)



#=============== add columns (firstname and lastname)

# import pandas as pd
# data=pd.read_csv("pizaa.csv")

# # data should have firstname and lastname columns

# data["fullname"]=data["firstname"]+" "+data["lastname"]
# data["fullname"]=data["firstname"].str.upper()+" "+data["lastname"]
# data["fullname"]=data["firstname"].str.lower()+" "+data["lastname"]
# data["fullname"]=data["firstname"].str.capitalize()+" "+data["lastname"]





#=============== 

# import pandas as pd
# # data=pd.read_csv("pizaa.csv")

 # in this data should have salary column and it will give you bonus on salarys by 20%
# data["bonus"]=(data["salary"]/100)*20






#============== group by in pandas ================

# import pandas as pd
# data=pd.read_excel("salse.xlsx")
# # print(data)

# gb=data.groupby("OrderID").agg({"CustomerRating":"count"})
# print(gb)

# there are so many examples here 




#=================== data merging using pandas===========
# it will work like joins 

# import pandas as pd

# data={"SID":["it10","it20","it30","it40","it50"],
#       "names":["ram","gopal","shyam","rohit","om"],
#       "age":[22,34,34,23,43]}
# data1={"SID":["it10","it20","it30","it40","it50"],
#        "salary":[20000,21000,15000,22000,16000]
# }
# df1=pd.DataFrame(data)
# df2=pd.DataFrame(data1)

# print(df1)
# print(df2)

# newmerge=pd.merge(df1,df2,on="SID")
# print("Merge data is : \n",newmerge)

# newmerge1=pd.merge(left=df1,right=df2,on="SID",how="left")
# print("Merge data is : \n",newmerge1)

# newjoin=pd.join(df1,df2)
# print("Joined data is :\n",newjoin)




#=========== concatinate==========


# data={"SID":["it10","it20","it30","it40","it50"],
#       "names":["ram","gopal","shyam","rohit","om"],
#       "age":[22,34,34,23,43]}
# data1={"SID":["it100","it20","it300","it40","it50"],
#        "salary":[20000,21000,15000,22000,16000]
# }
# df1=pd.DataFrame(data)
# df2=pd.DataFrame(data1)

# print(df1)
# print(df2)


# if data not match is "NaN"
# condata=pd.concat([df1,df2])
# print("concatination of data is  :\n",condata)






# ============= compairition of data ===========

# dic1={
#     "fruite":["mango","banana","papaya","apples"],
#     "price":[100,110,120,330],
#     "quantity":[12,34,23,12]
# }


# df1=pd.DataFrame(dic1)
# print(df1)

# df2=df1.copy()  # we can create direct copy of the data 
# df2.loc[0,"price"]=180
# df2.loc[1,"price"]=140 # we can also change this type

# dic2={
#     "fruite":["mango","mosmbi","papaya","apples"],
#     "price":[90,110,120,330],
#     "quantity":[12,44,23,32]
# }
# df2=pd.DataFrame(dic2)
 # print(df2)


# newcomparedata=df1.compare(df2)
# print(newcomparedata)


# newcomparedata1=(df1.compare(df2,align_axis=0))
# print(newcomparedata1)










# dic2={
#     "fruits":["mango","mosmbi","papaya","apples"],
#     "price":[90,110,120,330],
#     "quantity":[12,44,23,32]
# }
# df2=pd.DataFrame(dic2)
# print(df2)
# newindex=df2.pivot("fruits","price","quantity")
# print(newindex)













