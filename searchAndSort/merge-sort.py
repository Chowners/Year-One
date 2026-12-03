def split(functionlist):
   middleoflist = len(functionlist)  // 2
   a = functionlist[:middleoflist]
   b = functionlist[middleoflist:]
   print("a:",a)
   print("b:",b)

listunsorted = [3,5,6,7,88,4,2]
split(listunsorted)
