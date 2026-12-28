# def quicksort_2ways(a,lo,hi):
#     if (not (lo<hi)):return
#     l,r=lo+1,hi
#     pivot_index=lo
#     while l<=r:
#         if a[l]>a[pivot_index]:
#             a[l],a[r]=a[r],a[l]
#             r-=1
#         else:
#             a[l],a[pivot_index]=a[pivot_index],a[l]
#             pivot_index,l=l,l+1
#     quicksort_2ways(a,lo,pivot_index-1)
#     quicksort_2ways(a,pivot_index+1,hi)
# a=[1,2,3,4,5,6,7]
# b=[7,6,5,4,3,2,1]
# c=[2,2,2,2,2,2,2]
# d=[3,4,7,5,0,1,2]

# quicksort_2ways(a,0,len(a)-1)        
# quicksort_2ways(b,0,len(b)-1)  
# quicksort_2ways(c,0,len(c)-1)        
# quicksort_2ways(d,0,len(d)-1)  
# print(a)
# print(b)
# print(c)
# print(d)


# def quicksort_3ways(a,lo,hi):
#     if(not(lo<hi)):return 
#     lt,gt=lo,hi
#     p=lo+1
#     # 将数组分成三个部分 小于 等于 大于
#     # ... lt-1 小于
#     # lt ... gt 等于
#     # gt+1 ... 大于
#     while p<=gt:
#         if a[p]<a[lt]:
#             a[lt],a[p]=a[p],a[lt]
#             p+=1
#             lt+=1

#         elif a[p]>a[lt]:
#              a[p],a[gt]=a[gt],a[p]
#              gt-=1
#         else:
#             p+=1
#     quicksort_3ways(a,lo,lt-1)
#     quicksort_3ways(a,gt+1,hi)
        




# e=[1,2,3,4,5,6,7]
# f=[7,6,5,4,3,2,1]
# g=[2,2,2,2,2,2,2]
# h=[3,4,7,5,0,1,2]

# quicksort_3ways(e,0,len(a)-1)        
# quicksort_3ways(f,0,len(b)-1)  
# quicksort_3ways(g,0,len(c)-1)        
# quicksort_3ways(h,0,len(d)-1)  
# print(e)
# print(f)
# print(g)
# print(h)


# def merge_sort(original,lo,hi):
#     copy=[original[i] for i in range(lo,hi+1)]
#     #lo ... (lo+hi)//2
#     #(lo+hi)//2+1 ... hi
#     l,r=lo,(lo+hi)//2+1
#     #先处理左半部分
#     p=lo
#     while (l<=(lo+hi)//2 and r<=hi):
#         if copy[l-lo]<=copy[r-lo]:
#             original[p]=copy[l-lo]
#             l+=1
#             p+=1
#         else:
#             original[p]=copy[r-lo]
#             r+=1
#             p+=1
#     if(l>(lo+hi)//2):
#         while(p<=hi and r<=hi):
#             original[p]=copy[r-lo]
#             p+=1
#             r+=1
#     elif(r>hi):
#         while(p<=hi and l<=(lo+hi)//2):
#             original[p]=copy[l-lo]
#             p+=1
#             l+=1
#     assert(p==hi+1)
    
    

#
def merge_sort(original,lo,mid,hi):
    copy=[original[i] for i in range(lo,hi+1)]
    #lo ... (lo+hi)//2 有序
    #(lo+hi)//2+1 ... hi 有序
    l,r=lo,mid+1
    #先处理左半部分
    p=lo
    while (l<=mid and r<=hi):
        if copy[l-lo]<=copy[r-lo]:
            original[p]=copy[l-lo]
            l+=1
            p+=1
        else:
            original[p]=copy[r-lo]
            r+=1
            p+=1
    if(l>mid):
        while(p<=hi and r<=hi):
            original[p]=copy[r-lo]
            p+=1
            r+=1
    elif(r>hi):
        while(p<=hi and l<=mid):
            original[p]=copy[l-lo]
            p+=1
            l+=1
    assert(p==hi+1)
    
    
               
        




        

    

# #将数组不断二分 然后 合并排序
# def top_down_mergesort(a,lo,hi):
#     if not (hi>lo) :return#小于两个元素
#     top_down_mergesort(a,lo,(lo+hi)//2)
#     top_down_mergesort(a,(lo+hi)//2+1,hi)
#     merge_sort(a,lo,hi)


# e=[1,2,3,4,5,6,7]
# f=[7,6,5,4,3,2,1]
# g=[2,2,2,2,2,2,2]
# h=[3,4,7,5,0,1,2]
# i=[1000-j for j in range(1000)]

# # top_down_mergesort(e,0,len(e)-1)        
# # top_down_mergesort(f,0,len(f)-1)  
# # top_down_mergesort(g,0,len(g)-1)        
# # top_down_mergesort(h,0,len(h)-1)  
# # top_down_mergesort(i,0,len(i)-1)  
# # print(e)
# # print(f)
# # print(g)
# # print(h)
# # print(i)


# def down_top_mergesort(a,lo,hi):
#     mergesize=1
#     while mergesize<=hi+1:
#         mergesize*=2
#         for  i in range(0,hi+1,mergesize):
#             if (i+mergesize//2>hi+1):break#左半侧最后一个元素index大于dengyu数组最大index
#             elif (i+mergesize>hi+1):merge_sort(a,i,i+mergesize//2-1,hi)
#             elif (i+mergesize<=hi+1) :merge_sort(a,i,i+mergesize//2-1,i+mergesize-1)
        

# down_top_mergesort(e,0,len(e)-1)        
# down_top_mergesort(f,0,len(f)-1)  
# down_top_mergesort(g,0,len(g)-1)        
# down_top_mergesort(h,0,len(h)-1)  
# down_top_mergesort(i,0,len(i)-1)  
# print(e)
# print(f)
# print(g)
# print(h)
# print(i)  


# #mst 算法
# #定义 边的结构
# #  edge[from] [(to1,weight1),(to2,weight2),....]
# # edge=[from1 from2 ... ]
# # 设置 visit数组
# # 整个流程 是从起点出发 ，不断加入相邻点以及权重到heap 中
# # 然后pop 最小的 一定是 没有visited的那么就会有
# # 重复直到所有的 点都被visited
# from heapq import heappush, heappop
# def prim(edges):
#     result=[]
#     #从start开始构建mst
#     start=0
#     visited=[False for _ in range(len(edges))]#不保证最小离start距离
#     #只是为了标记这个点是在目前生成树上 不为inf 就是 在mst 上 同时值为mst上这点到start的最小距离
#     heap=[(0,0,0)]#from to weight
#     while heap and False  in visited:
#         weight,from_i,to_i=heappop(heap)
#         if (not visited[to_i]):visited[to_i]= True#to_i未被初始化
#         else:continue
#         if (from_i!=0 or to_i!=0):result.append([from_i,to_i,weight])#不是起始点
#         for to,weight in edges[to_i]:# to_i 作为 from
#             if  not visited[to]:
#                 heappush(heap,(weight,to_i,to))
#     return sum(w  for _,_,w in result) 



#         # ================= 测试用例 =================
# test_cases = [
#     (
#         "1. Prim vs Dijkstra 经典三角形（测不累加距离）",
#         # 0-1(5), 0-2(5), 1-2(1) -> MST选 5+1=6，Dijkstra 会算出 10
#         [
#             [(1, 5), (2, 5)],
#             [(0, 5), (2, 1)],
#             [(0, 5), (1, 1)],
#         ],
#         6,
#     ),
#     (
#         "2. 过期边在循环中途出堆（专门触发 else: continue）",
#         # 0-2(1), 2-1(2), 0-1(4), 2-3(8), 1-3(10)
#         # (4,0,1) 会在访问 3 之前被弹出并跳过
#         [
#             [(1, 4), (2, 1)],
#             [(0, 4), (2, 2), (3, 10)],
#             [(0, 1), (1, 2), (3, 8)],
#             [(1, 10), (2, 8)],
#         ],
#         11,  # 1 + 2 + 8
#     ),
#     (
#         "3. 星型图（全从起点0出发，测 from_i==0 过滤逻辑）",
#         [
#             [(1, 3), (2, 4), (3, 5)],
#             [(0, 3)],
#             [(0, 4)],
#             [(0, 5)],
#         ],
#         12,  # 3 + 4 + 5
#     ),
#     (
#         "4. 含重边与自环",
#         # 0-0(5)自环，0-1有两条重边(10和2)，1-2(3)
#         [
#             [(0, 5), (1, 10), (1, 2)],
#             [(0, 10), (0, 2), (2, 3)],
#             [(1, 3)],
#         ],
#         5,  # 2 + 3
#     ),
#     (
#         "5. 含零权边与负权边",
#         # 0-1(0), 1-2(-4), 2-3(-1), 0-3(2), 0-2(5)
#         [
#             [(1, 0), (3, 2), (2, 5)],
#             [(0, 0), (2, -4)],
#             [(1, -4), (3, -1), (0, 5)],
#             [(2, -1), (0, 2)],
#         ],
#         -5,  # 0 + (-4) + (-1)
#     ),
#     (
#         "6. 经典 6 节点复杂稠密图",
#         # MST 边: (0,2,1), (2,5,4), (5,3,2), (2,1,5), (1,4,3)
#         [
#             [(1, 6), (2, 1), (3, 5)],
#             [(0, 6), (2, 5), (4, 3)],
#             [(0, 1), (1, 5), (3, 5), (4, 6), (5, 4)],
#             [(0, 5), (2, 5), (5, 2)],
#             [(1, 3), (2, 6), (5, 6)],
#             [(2, 4), (3, 2), (4, 6)],
#         ],
#         15,
#     ),
#     (
#         "7a. 边界：单节点图",
#         [[]],
#         0,
#     ),
#     (
#         "7b. 边界：空图",
#         [],
#         0,
#     ),
# ]

# for name, graph, expected in test_cases:
#     got = prim(graph)
#     status = "PASS" if got == expected else f"FAIL (got {got}, expected {expected})"
#     print(f"[{status}] {name}")
    


# #选取一个基准值，将整个数组小于的放在他的左侧 大于等于 放在右侧 原地排序
# def quicksort(a,lo,hi):
#     #1.选取基准值 a[lo]
#     #2.遍历a[lo+1] ... a[hi] 小于的放在 左侧 大于等于的 放在右侧
#     #3.第二步 基准值最后的 索引是 pivot_index,经过第二步的数组的元素没有变 只是元素位置变了 
#     #4. 递归执行quicksort(a,lo,max(pivot_index-1,lo)) quicksort(a,max(pivot_index+1,lo),hi)
#     #5. 必须保证递归能够结束 就是如果[lo,hi]的区间长度小于等于1 必须结束 也就是 hi-lo<=1 return
#     if hi<lo+1:return
#     pivot=a[lo]
#     pivot_index=lo
#     ptr=lo+1
#     less_than,not_less_than=lo,hi
#     while ptr<=not_less_than:
#         if a[ptr]<pivot:
#             a[ptr],a[pivot_index]=pivot,a[ptr]
#             pivot_index=ptr
#             ptr+=1
#         elif a[ptr]>=pivot:
#             a[not_less_than],a[ptr]=a[ptr],a[not_less_than]
#             not_less_than-=1
#     quicksort(a,lo,pivot_index-1)
#     quicksort(a,pivot_index+1,hi)


# def quicksort(a,lo,hi):
#     if hi<=lo:return
#     # 从大到小倒序排列
#     # 1.选取基准值索引 pivot_index
#     pivot_index=lo
#     # 2.循环遍历[lo,hi]之间的值，如果当前的值大于基准值,就基准值和当前的值交换位置，继续遍历; 如果小于等于就和最右侧的交换位置
#     ptr=lo+1
#     l,h=lo,hi
#     while ptr<=h:
#         if a[ptr]>a[pivot_index]: 
#             a[ptr],a[pivot_index]=a[pivot_index],a[ptr]
#             pivot_index=ptr
#             ptr+=1
#         elif a[ptr]<=a[pivot_index]:
#             a[ptr],a[h]=a[h],a[ptr]
#             h-=1
#     quicksort(a,lo,pivot_index-1)
#     quicksort(a,pivot_index+1,hi)






#     # 3.递归处理好左侧 和右侧
    
#     # 4.如果一侧的数组元素小于等于1 需要停下来



# def quicksort_3ways(a,lo,hi):
#     # 数组 分成四个部分 [lo,lt-1] 小于基准值 [lt,curr_index-1]等于基准值 [curr_index,gt] 未处理   [gt+1,hi] 大于基准值
#     # 最后希望是三个部分[lo,lt-1]小于基准值 [lt,curr_index-1]等于基准值 [curr_index,hi] 大于基准值
#     if lo>=hi:return
#     pivot=a[lo]
#     lt,gt=lo,hi
#     curr_index=lo
#     while curr_index<=gt:
#         if a[curr_index]>pivot:
#             a[curr_index],a[hi]=a[hi],a[curr_index]
#             gt-=1
#         elif a[curr_index]==pivot:
#             curr_index+=1
#         elif a[curr_index]<pivot:
#             a[curr_index],a[lt]=a[lt],a[curr_index]
#             lt+=1
#             curr_index+=1
#     quicksort_3ways(a,lo,lt-1)
#     quicksort_3ways(a,curr_index,hi)
        
            


def quicksort_3ways(a,first_index,last_index):
    if first_index>=last_index:return
    #循环还没结束的布局
    #[first_index,gt-1] 大于的 
    #[gt,curr-1] 等于的 
    #[curr,lt] 未处理
    #[lt+1,gt] 小于
    pivot=a[first_index]
    gt,lt=first_index,last_index
    curr_index=first_index+1
    while curr_index<=lt:
        if a[curr_index]<pivot:
            a[curr_index],a[lt]=a[lt],a[curr_index]
            lt-=1
        elif a[curr_index]==pivot:
            curr_index+=1
        else:
            a[curr_index],a[gt]=a[gt],a[curr_index]
            gt+=1
            curr_index+=1
    #遍历结束
    #a[first_index,gt-1] 大于 [gt,curr_index-1] 等于 [lt+1,last_index] 小于
    quicksort_3ways(a,first_index,gt-1)
    quicksort_3ways(a,lt+1,last_index)



# def quicksort(a,first_index,last_index):
#     #普通快排倒序排列
#     #[first_index,curr_index-2]  大于等于 [curr_index-1] pivot [curr_index,lt] 未处理 [lt+1,last_index]
#     if first_index>=last_index: return
#     gt,lt=first_index,last_index
#     pivot=a[first_index]
#     curr_index=first_index+1
#     while curr_index<=lt:
#         if a[curr_index]>=pivot:
#             a[curr_index],a[curr_index-1]=a[curr_index-1],a[curr_index]
#             curr_index+=1
#             gt+=1
#         else:
#             a[curr_index],a[lt]=a[lt],a[curr_index]
#             lt-=1
#     quicksort(a,first_index,curr_index-2)
#     quicksort(a,curr_index,last_index)

def quicksort(a,first_index,last_index):
    if first_index>=last_index:return
    pivot=a[first_index]
    curr_index=first_index+1
    lt=last_index
    #[lo,curr_index-1] 大于等于 [curr_index,hi] 小于
    while curr_index<=lt:
        if a[curr_index]>=pivot:
            curr_index+=1
        else:
            a[curr_index],a[lt]=a[lt],a[curr_index]
            lt-=1
    a[first_index],a[curr_index-1]=a[curr_index-1],a[first_index]
    quicksort(a,first_index,curr_index-2)
    quicksort(a,curr_index,last_index)








a=[2,2,2,2,2,2,2,2,2]
b=[9,8,7,6,5,4,3,2,1]
c=[1,2,3,4,5,6,7,8,9]
d=[3,4,8,4,5,9,10,3,7]
quicksort(a,0,8)
quicksort(b,0,8)
quicksort(c,0,8)
quicksort(d,2,5)               
print(a)
print(b)
print(c)
print(d)
