def heapify (a,n,i):
    largest = i
    left = 2*i+1
    right = 2*i+2
    if left<n and a[left]>a[largest]:
        largest = left
    if right<n and a[right]>a[largest]:
     largest = right
    if largest != i:
        a[i],a[largest]=a[largest],a[i]
        heapify(a,n,largest)
def heap_sort(a):
   n = len(a)
   for i in range(n//2-1,-1,-1):
      heapify(a,n,i)
      for i in range(n-1,0,-1):
        a[i],a[0]=a[0],a[i]
      heapify(a,i,0)
   return a
    
    #example usage:
a=[144,12,35,46,63]
print("original array:",a)
sorted_a= heap_sort(a)
print("sorted array (ascending):",a)

   

        
   
    #example usage:
a=[144,12,36,15,78,99]
print("original array:",a)
sorted_a=heap_sort(a)
print("sorted array(ascending):",a)

