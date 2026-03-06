import numpy as ny
import pandas as pd
import matplotlib.pyplot as mtp


read=pd.read_csv("gold.csv")
group=read.groupby('Year')['High'].mean()


array1=ny.array(group.index)
array2=ny.array(group.values)

xfont={'family':'sans-serif','size':13,'color':'green','style':'italic','weight':'bold'}
yfont={'family':'serif','size':13,'color':'blue','style':'italic','weight':'bold'}
Titlefont={'family':'serif','size':13,'color':'red','style':'italic','weight':'bold'}
colour=['Blue','Red','green','yellow']

mtp.xlabel('rate of gold',fontdict=xfont)
mtp.ylabel('year',fontdict=yfont
mtp.title('average  gold ratio ',fontdict=Titlefont)


# mtp.plot(array1,array2)
mtp.bar(array1,array2,color=colour)
# mtp.scatter(array1,array2)
# mtp.grid()
mtp.show()




