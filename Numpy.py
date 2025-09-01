 # Numpy - Trawise owliphent in 2005

# It is used to perfome calculation on tha data values , faster 
# it is used for numerical python (Arrays)
# it is use less memory and easy math operations 
#

# Application of numpy 
# stock market 
# medical research
# image processing 




# ==================normal list in python 

# my_list=[1,2,3,4,5,6]
# print("List is : ", my_list)


# =================Array in Numpy 
# import numpy as n 
# my_array=n.array([1,2,3,4,5,6])
# print("Array is : ", my_array)
 

# ================2d -Array in numpy 
# import numpy as n 

# array2=n.array([
#                 [1,2,3],
#                 [4,5,6],
#                 [5,3,1] 
#                 ])
# print("2D Array is :\n",array2)




#  =================== Average of array in  numpy 
# import numpy as np 
# myarray=np.array([23,45,65,76,87,45,89,76])
# avg=np.mean(myarray)
# print("Average is :",avg)


#=============== Array with default value in numpy ( default value ka array one-d or two-d)

# import numpy as n 


# zeros=n.zeros(5) # for zero 
# print("Zeros with default value \n",zeros)


# zeros2=n.zeros((5,3)) # for zero 
# print("Zeros with default value \n:",zeros2)

# ones=n.ones(3) # for one 
# print("One with default value \n",ones)


# ones2=n.ones((3,4)) # for one 
# print("One with default value \n",ones2)


# fillfull=n.full((3,3),5)   # for default 5 value 
# print("Fill with 5 value :\n",fillfull)


# sequecesofnum=n.arange(1,10,2)
# print("Number with 1 to 10 is : ",sequecesofnum)

#================ Identity matrix 

# im=n.eye(5)
# print("Identity matrix is :\n", im)




#============================ Array structure in numpy =============

# import numpy as n 


# arr_2d=n.array([[1,2,3],[4,5,6]])
# print("2D Array is :\n", arr_2d)
# print("shape of array is : ", arr_2d.shape)  # row and column
# print("size of array is :",arr_2d.size)  # length of array 
# print("dimension of array : ", arr_2d.ndim)  # dimension of array 
# print("Data type of array element : ",arr_2d.dtype) # check data types 



#=============== Type conversion =============
# import numpy as n 

# array=n.array([1,2,3,4,5])
# print("Before conversion of array type :",array.dtype)
# arr=array.astype(float)
# print("After conversion of array type ",arr.dtype)



# #================== math operation in numpy =========
# import numpy as np 

# arr=np.array([10,20,30])
# print(arr+2)
# print(arr-2)
# print(arr*2)
# print(arr**2)




#========== Aggregation in numpy ===============

# import numpy as n 

# arr=n.array([10,20,30,50,89,40,98,1,4,6])
# print("Average is :",arr.mean())
# print("Sum is :", arr.sum())
# print("min is :",arr.min())
# print("Max is : ",arr.max())
# print("Standard diviasion is :",arr.std())
# print("variance is :",arr.var())



#================ Indexing and slicing in numpy Array =========
# import numpy as np 

# arr=np.array([12,34,23,5,654,56,78,65])
# print("Element of array is : ",arr)
# print("Last element of array is : ",arr[-1])
# print("First element is :",arr[0])
# print("Fourth element is : ",arr[3])
# print("Sub array is : ",arr[2:5])
# print("0 to 3rd index is ",arr[::4])
# print("Reverse array is : ",arr[::-1])
# print("Fancy indexing of array :",arr[[2,5,3]]) # for multiple index value 
# print("Element who > 10",arr[arr>10])
# print("Element who < 10",arr[arr<10])
# print("Element who == 10",arr[arr==10])
# print("Element who != 10",arr[arr!=10])



#============ reshaping of array ==============

# if dimension match--- posible
# it will not create copy 

# import numpy as np 

# arr=np.array([12,34,32,56,45,34])
# print("Orignal array is :",arr)
# reshape=arr.reshape(2,3)
# print("After reshape is :\n",reshape)


#================= flatting array ================
# multidimension to one dimension

# import numpy as np 

# arr=np.array([[12,34,32],[23,54,23]])
# print("Orignal array is :\n",arr)
# print("Origanal array ",arr.ravel())
# print("Copy array ",arr.flatten())




#========================= Updating  array in numpy ==========

# import numpy as np 

# arr=np.array([12,34,56,78,65,43,45])
# arr2=np.array([[1,2,3],[3,4,5,],[5,6,7]])
# print("Array element is : ",arr)

# arr1=np.insert(arr,3,5666)  # insert array element 
# print("Updated Array element is : ",arr1)

# print("Orignal 2d array is :\n",arr2)
# arr1=np.insert(arr2,3,87,axis=0)  # insert array element 
# print("Updated Array element is :\n",arr1)


# arr3=np.append(arr,455)
# print("After append array element is :",arr3)





#================== concatinate array ================

# arr=np.array([1,2,3,4,5,6])
# arr1=np.array([7,8,9])
# newarr=np.concatenate((arr,arr1))
# print("Final array is :",newarr)




#============== remove element of array ===========

# arr=np.array([1,2,3,4,5,6])
# print("Orignal array is :",arr)
# newarr=np.delete(arr,3)
# print("After removing element :",newarr)

# arr2=np.array([[1,2,3],[4,5,6]])
# print("Orignal 2d array is :\n",arr2)
# newarr1=np.delete(arr2,1,axis=0)
# print("after removing  2d array is :\n",newarr1)


#===================== Staking array , combine arrays ==========


# arr=np.array([1,2,3,4,5,6])
# arr11=np.array([9,8,7,6,5,4])
# print("Orignal one d array is :\n",arr)
# print("Orignal one d array is :\n",arr11)

# newarr1=np.vstack((arr,arr11))
# newarr11=np.hstack((arr,arr11))
# print("Horizontal v stack :\n",newarr1)
# print("vertical v stack :\n",newarr11)



#============== split array =================
# arr=np.array([1,2,3,4,5,6,7,8,9])
# print("Orignal array is :\n",arr)

# print("After split :\n",np.split(arr,3))


#========== Broadcasting ==============================
# it is use for mathametical operation  without loops like 

# normal code ===========

# arr=np.array([100,200,300])
# dicount=10
# final_result=[]

# for price in arr:
#     final_result1=price-(arr*dicount/100)
#     final_result.append(final_result1)
    
# print("Final result is : \n",final_result)    
    
    
    
 #======= using numpy array ================== faster way to calculate
 
# arr=np.array([100,200,300])
# dicount=10
# final_result=arr-(arr*dicount/100)
# print("Result is : ",final_result)




# arr=np.array([100,200,300])
# result=arr*2
# print("Result is : ",result)




# matrix=np.array([[1,2,3],[4,5,6]])
# vector=np.array([10,20,30])
# result=matrix+vector

# print("Result is : \n",result)




#============= it will create error if shape not match ===
# matrix=np.array([[1,2,3,89],[4,5,6,20]])
# vector=np.array([10,20,30])
# result=matrix+vector

# print("Result is : \n",result)

# ==== Broadcasting -- expand smaller array to larger 
                   #-- faster memory 
                   #-- matrix operation
                   
                   
                   
#================ Missing value in array or matrix ===============

# arr=np.array([10,20,30,40,np.nan,70])
# print("Missing value (NAN) is : ",np.isnan(arr))  # we can't compare (np.nan==np.nan)

# print(" After Replace value (NAN to 20) : ",np.nan_to_num(arr,nan=20))


                   
                   
# arr=np.array([10,np.nan,30,40,-np.nan,70])
# print("After replace value is  :",np.nan_to_num(arr,posinf=100,neginf=-100))



# numpy is the library of python for faster data calulation on arrays like data for mathematical operation to , Analyse  data , modify data , clean data and so on .
# in this lacture we work for array like data and in real life we work for excel data 


import numpy as np 
arr=np.array([[1,2,3],[4,5,6]])
print("shape of array is  : ",arr.dtype)