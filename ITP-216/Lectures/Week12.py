'''
Datatypes in numpy

arr = np.ndarray([1,2,3], dtype = 'uint64') is a 64 bit unsigned int this is the default
there are int8, int16, int32, int64, uint8, uint16, uint 32, uint64, float16, float32, float64
complex64, complex128
can make runtimes more efficient

an array in numpy is a table of elements (usually numbers), all of the same
type, indexed by a tuple of positive integers. Technically the object ype is called
the ndarray, for n-dimensional array. The number of dimensions of the array is called
the rank of the array
'''

import numpy as np


# arr = np.array([1,2,3])
# print("Array with Rank 1: \n", arr)
# print('Num Dimensions: ', arr.ndim)
# print("Shape: " , arr.shape)
# print()
# arr = np.array([[1,2,3] ,[4,5,6]])
# print("Array with Rank 2: \n", arr)
# print(arr.shape) # returns tuple (#rows, #columns)
# # these two functions below do the same thing except
# arr = arr.reshape(3,2) # creates a copy
# arr.resize(3,2) # actually changes the existing array
#
# arr.resize(2,3)
# print()
# print(arr)
#
#
# #slicing
# print()
# #arr[row start:stop:step, col start:stop:step]
# print(arr[:3, ::2]) # gets 0th and 2nd row and every other column
# print()
# print(arr[arr>2]) #boolean condition array
#
# for i in np.nditer(arr):
#     print(i)

#splitting
#np.vsplit = vertical split
#np.hsplit = horizontal split
x = np.arange(0, 2*np.pi, 0.1)
y = np.sin(x)

print(y)

import matplotlib.pyplot as plt

plt.plot()
plt.show()
'''
import matplotlib.pyplot as plt
import numpy as np

def main():
    # data_a = [1,2,3,4]
    # data_b = [1,4,9,16]
    # plt.plot(data_a,data_b)
    # plt.xlabel("x axis label!")
    # plt.ylabel("y axis label!")
    # plt.title("a silly chart!")
    # plt.show()

    # fig = plt.figure()
    # ax1 = plt.subplot(2, 1, 1)
    # ax2 = plt.subplot(2, 1, 2)
    # data_a = [1, 2, 3, 4]
    # data_b = [1, 4, 9, 16]
    # ax1.plot(data_a, data_b)
    # ax2.plot(data_b, data_a)
    # plt.show()

    # data_a = [1, 2, 3, 4]
    # data_b = [1, 4, 9, 16]
    # fig, ax = plt.subplots(2) #plt.subplots(rows, cols)
    # ax[0].plot(data_a, data_b)
    # ax[1].plot(data_b, data_a)
    # plt.show()

    data_a = [1,2,3,4]
    data_b = [1,4,9,16]
    data_c = [1,8,27,64]

    fig, ax = plt.subplots(2, 2)
    ax[0,0].plot(data_a, data_b)
    ax[0,1].plot(data_b, data_a)
    ax[1,0].plot(data_c, data_a)
    ax[1,1].plot(data_b, data_c)
    plt.show()

if __name__ == '__main__':
    main()
'''