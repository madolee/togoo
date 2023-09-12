
import pandas as pd
import pymysql


# print("start program")
#
# df = pd.read_excel("[c:/soke/Transit_Shipment_Listing.xlsx]", nrows=1000)
# df = df.where(pd.notnull(df), None)
# print(df)

# ff=open("c:\soke\Transit_Shipment_Listing.xlsx",'rt', encoding='UTF8',errors='ignore')
ff = open("c:\soke\inpu.txt", 'rt', encoding='UTF8', errors='ignore')
ff_list = []

while True:
    line = ff.readline()
    if not line:
        break
    ff_list.append(line)
    print(line)
ff.close()

# #-----------
#     file = open('data.txt', 'r')
#     for line in file:
#         print(line)
#         # file is closed here
#         file.close()
# ------------------

#
#  readlines()  read()
#     (bag != -1) :
# bag = input("bab ")
# wach = int(input("wa "))
# sum = bag + wach
# ff.write('payed \n')
# print("yout total sum is ", sum)
