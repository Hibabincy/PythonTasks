def remove_duplicates(lst):
    rmd=[]
    for i in lst:
        if i not in rmd:
            rmd.append(i)
    return rmd
lst=[1,3,4,6,7,3,4,6,8,0,3,5,7,9]   
print(remove_duplicates(lst))         
