from bisect import bisect_left
from functools import partial
from linecache import updatecache
from multiprocessing.connection import answer_challenge

a = 3.7
print(int(a),type(a))

e = "hello world"
print(True and print(e))
#算术运算符 > 关系运算符 >逻辑运算符 >赋值运算符
#+-*/()   #><  #and or  and优先级大于or  #
x = 1 > 1 or 3<4 or 4>5 and 2>1 and 9>8 or 7<6
#and 整体,但此题短路
#not优先级高
#print(x)
#n = int(input())
#m = int(input())
#u = b == 100 or n == 100 or m ==100
#i = b > 90 and n > 90 or b > 90 and m > 90 or n > 90 and m > 90
#o = b,n,m>80
#p = u or i or o
#print(p) 
###print(s)
# x= 85
# if x>80:
#     print("good")
# else:
#     print("not good")

#for i in range(10,-1,-2):
  #  print(i)


# 输入两个整数[l r],输出其中所有的数字
# l = int(input())
# r = int(input())
# for i in range(l,r+1,1):
#     print("i = ", i)

# n = int(input())
# res1,res2 = sum(range(1,n,2)),sum(range(2,n,2))
# print(res1,res2)


# n = int(input())
# res = 0
# i = 1
# while i <= n:
#     res += i
#     i += 1
#     print(i,res)


# m = int(input())
# n = int(input())
# r = m % n
# #m>n
# #gcd(m,n) = gcd(n,m % n) = gcd(n,r)
# while r != 0:
#     m = n
#     n = r
#     r = m%n
#
# print("gcd = " , n)


# i = 0   #死循环
# while True:
#     if i > 5:
#         break
#     if i == 3:
#         continue
#     i += 1
#     print(i)

# for循环 已知循环次数,或者遍历List Dict等数据结构
# while循环  不知次数 但可通过终止条件停止循环
# eg ： 从1遍历到99，用for
#       从1+2+.....  加到和超过1000停止,用while



# stop = False
# for i in range(4):
#     for j in range(4):
#         print(" i = ", i , "j = ",j)
#         if i == 2 and j == 2:
#             stop = True
#             break
#
#     if stop:
#         break


# n = int(input())
# res = 0
#
# for i in range(1,n+1):  #外层循环1~n
#     res1 = 1
#     for j in range(1,i+1):  #内层循环嵌套 i!
#         res1 *= j
#     res += res1
# print(res)


# n = int(input())
# for i in range(1, n+1):
#     for j in range(i):
#         print("*",end="")
#     print("")

# n = int(input())
# for i in range(1, n+1):
#     o = 2*i-1
#     p = n - i
#     for u in range(p):
#         print(" ",end="")
#     for j in range(o):
#
#         print("*",end="")
#     print("")
# for i in range(n-1,0,-1):
#     o = 2*i-1
#     p = n-i
#     for u in range(p):
#         print(" ",end="")
#     for j in range(o):
#         print("*",end="")
#     print("")


# #水仙花数
# for i in range(100,1000):
#     C = i % 10
#     B = i // 10 % 10
#     A = i // 100 % 10
#
#     if A**3 + B**3 + C**3 == i:
#         print(i)

# for a in range(1,10):
#     for b in range(0, 10):
#         for c in range(0, 10):
#             i = a**3 + b**3 + c**3
#             j = a*100+b*10+c*1
#             if i == j:
#                 print(j)



# #素数 x是素数,当且仅当x只能被1和本身整除
# L = int(input())
# R = int(input())
#
# for i in range(L,R + 1):
#     ok = True
#
#     for j in range(2,i):
#         if i%j == 0:
#             ok = False
#             break
#     if ok and i != 1:
#         print(i)


# l = []
# l.append(1)
# l.extend([1,2,3])
# l.insert(3,2.5)
# del l[2]
# l.pop(0)#默认删除最后一个 相对del可使用 x=l.pop获取删除元素
# l.remove(3) #索值删除,只删一次,第一个
# # while True:
# #     if '3' in l:
# #         l.remove(3)
# #     else:
# #         break
# while '3' in l:
#     l.remove('3')#简写
#
# l.count('1')#查找
# o = l.count('3')
# for i in range(o):
#     l.remove('3')
#
# # l.index(x,start,stop)
# l.index(1)#查找第一次出现的位置
#
# l.reverse()#列表翻转
# len(l)#列表求长度
# # print(len(l))
# # print(l)  输出长度  和列表
# print(l)

# a = [1,2,3,5,6,7,]
# ans = 0
# for i in a:            获取下标 for idx in range(len(a)):
#     ans = ans+i                    x = a[idx]   老方法
#     print(ans/len(a)) 遍历列表

a = [1,2,3,5,6,7,]
for idx,i in enumerate(a):
    print(idx,i) #遍历的同时给出下标

# enumerate(a,start = 0) = [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)] 默认从0

# a = list(range(5))  # list(range(start,stop,step))
# print(a)   #强制转换成列表
# b = a * 3
# print(b)

# sum(a) 求序列a的和
# max(a) 求最大
# min(a) 求最小
# a = [1,2,3,5,6,7,]
# print(sum(a))
# print(max(a))
# print(min(a))

# 列表解析式
# [expression for member in iterable] 基于已有列表生成相关的新列表
# a = [x**2 for x in range(11)]
# print(a)

# a = [1,2,3,5,6,7]
# b = [2,2,3,5,6,8]
# #c = a * b
# c = []
# for i in range(6):
#     c.append(a[i] * b[i])
# print(c)

# d = [a[i] * b[i] for i,a[i] in enumerate(a)]
# print(d)


# # [expression for member in iterable if conditional] 基于已有列表筛选并生成相关新列表
# a = [x**2 for x in range(11) if x % 2 ==0]
# print(a)


# 列表切片
# a[start:end:step]
# start 切片下标起点默认0
# end 下标终点不包终点  与range用法类似,range是数字序列 切片面向任意list

# a = ['apple','banana','cat','dog','egg']
# b = a[2:4]
# print(b)
# c = a[-2:1]

# # 复制列表  直接赋值,无法完成列表复制 只是引用
# a = ['apple','banana','cat','dog','egg']
# b = a
# c = a[:]    # 使用切片 可复制
# b[0] = "hello"
# print(b)
# print(a)
# print(c)

# 正确的复制方法
# 切片 b = a[:]
# 利用copy函数  b = a.copy()

# 元组和列表的区别:列表可修改,元组不可 列表用[] 元组用(),或用tuple创建
# 修改元组 改成list或者新建

# 字符串
# 字符----Unicode码 ord(x) x为字符 ,ord(x)为整数
# Unicode码----字符 chr(x) x为整数 ,ord(x)为字符

# 方法
# title()标题化  lower()转小写  upper()转大写 swapcase()字符串大转小小转大
# count(str,beg=0,end(string)) 求str在字符串出现次数
# find(str,beg=0,end(string))  找从左往右第一个str下标
# str.split(str="",num=string.count(str)): str表示分割符 默认空,包括空格换行制表符,num分割次数

# s = ['123','456']
# t = [int(x) for x in s]
# print(s)
# print(t)

# s = ['123','456']
# t = list(map(int,s))
# print(s)
# print(t)

# 一行输入两个整数,输出两个数字之和
# s = input().split()
# a,b = list(map(int,s))
# print(a+b)

# 一行输入若干个数字,求数字的和
# s = input().split()
# a = [int(x) for x in s]
# print(sum(a))

# format格式化
# name = "zky"
# age = 24
# s = "大家好,我叫{},今年{}岁".format(name,age)
# print(s)   第一种用法

# name = "zky"
# age = 24
# s = "大家好,我叫{0},今年{1}岁 {0}: {1}".format(name,age)
# print(s)   #第二种用法

# s = "大家好,我叫{name},今年{age}岁".format(name="zky",age=24)
# print(s)    第三种用法

# {}中可加冒号,冒号后可以控制数字的输出格式,包括宽度小数点等
# a = 3.14159
# print("{:.2f}".format(a))

# 统计单词数
# def count(a):
#     word_count = len(a.split())
#     upper_count = sum(1 for c in a if c.isupper())
#     lower_count = sum(1 for c in a if c.islower())
#     return word_count, upper_count, lower_count
#
# # 测试
# a = input("请输入一个句子：")
# words, uppers, lowers = count(a)
# print(f"单词数：{words}")
# print(f"大写字母数：{uppers}")
# print(f"小写字母数：{lowers}")


# 英文文本处理排序
# import re
# def format_text(text):
#     # 1. 统一处理大小写：仅句子首字母大写，其余小写
#     text = text.lower()
#     text = re.sub(r'(^|[.!?]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), text)
#
#     # 2. 处理标点与空格：标点前无空格，单词间一个空格
#     text = re.sub(r'\s+([.,!?;:])', r'\1', text)
#     text = re.sub(r'\s+', ' ', text).strip()
#
#     # 3. 按换行分割段落，每段开头空两格
#     paragraphs = text.split('\n')
#     formatted_paragraphs = []
#     for para in paragraphs:
#         if not para:
#             continue
#         # 4. 每行80字符，超长单词直接换行
#         lines = []
#         current_line = "  "  # 段落开头空两格
#         for word in para.split():
#             if len(current_line) + len(word) + 1 > 80:
#                 lines.append(current_line)
#                 current_line = word
#             else:
#                 if current_line == "  ":
#                     current_line += word
#                 else:
#                     current_line += " " + word
#         if current_line:
#             lines.append(current_line)
#         formatted_paragraphs.append('\n'.join(lines))
#
#     return '\n\n'.join(formatted_paragraphs)
#
#
# # 测试
# input_text = """hello   world! this is a test.   another sentence here.
# this is a new paragraph. it has some   extra spaces and CAPITAL LETTERS! a verylongwordthatismorethaneightycharacterslongwhichshouldbeoutputinitsownline."""
# result = format_text(input_text)
# print(result)


# 字典
# 键值对 key:value
# key必须唯一 一个key只能对一个value  key只能为数字,字符串,元组

# 空字典
# a = {}
# print("type(a)=",type(a))
# print(a)

# a = {'a':123,'b':456}
# print("type(a)=",type(a))
# print(a)

# 用dict创建字典
# a = dict(key1=value1,key2=value2)  此时key只能是字符串

# a=dict([['a',123],['b',456]])
# print("type(a)=",type(a))
# print(a)
# 长度为n的列表或元组,每个元素均为长度为2的列表或元组,简称2元组列表

# 组装函数
# 把多个序列相同下标的元素组成元组,结果是一个可迭代对象
# 结果可以转成list,但首次转换后迭代器就为空
# keys = ['a','b']
# values = [123,456]
# zipped = zip(keys,values)
# print(zipped)
# print(list(zipped))
# print(list(zipped))

# keys = ['a','b','c']
# values = [123,456,5]
# value1 = [1,2,4,5,]
# zipped = list(zip(keys,values,value1))
# print(zipped)      假设有一个key和value列表,可利用list(zip(key,value))将两者组装好,然后作为dict的初始化

# 访问字典
# keys = ['a','b']
# values = [123,456]
# a = dict(list(zip(keys,values)))
# print(a)
# print(a['b'])
# print(a.get('c'))      # 不知道是否存在可用get

# 删除可用pop
# s.pop('b')
# 与list类似,直接赋值无法进行复制,需要用copy函数完成复制,直接赋值相当于是引用,就是添加一个别名

# 合并字典
# update
# a.update(b):把字典b的每一个元素放入a中更新
# 如b中key在a没有则直接添加一对键值对
# 如果有则更新值

# 遍历   keys() values() items()




# 例题
# 读取输入
# text = input("请输入一行文本：")
#
# # 初始化一个字典来统计字符出现次数
# a = {}
#
# # 遍历文本中的每个字符
# for b in text:
#     if b in a:
#         a[b] += 1
#     else:
#         a[b] = 1
#
# # 按字符顺序输出统计结果
# for x,y in a.items():
#     print(f"{x} : {y}")



# 集合
# 集合元素唯一,只存不可变数据,无序

# 集合遍历,和list一样  for x in a 其中a是set x是循环变量
# s.clear():清空集合
# s.add(x)添加元素
# s.remove删除元素
# s.isdisjoint(t) 判断相交
# s.issubset(t)判断s是否为t子集
# s.issuperset(t)判断s是否为集合超集

# time模块
import time
# s = time.time():   返回浮点数,表示时间戳
# time.sleep(x): 程序睡眠x秒
# time.localtime() 本地时间
# print(time.localtime())

# 格式化日期
# time.strftime(format[,t])  时间t用format转换,返回字符串
# time.strptime(string,format) 反之

# datetime模块
# date日期
# time时间
# datetime日期时间
# timedate时间间隔

import datetime
# # a = datetime.date(2026,10,1)  日期和时间间隔可加减
# # a = datetime.time(10,25,30) 时分秒 不支持加减,需转换成datetime
# a = datetime.datetime(2026,1,27,1,1,1)  #年月日时分秒
#
# # timedelta类
# # 时间差
# delta = datetime.timedelta(days=100)
# b = a+delta
# print(b)
#
# # 转字符串
# out = b.strftime("%Y%m%d")
# print(out)
# out1 = b.strftime("%H%M%S")
# print(out1)

# 从1901 1 1到2000 12 31有几个星期1
# start = datetime.date(1901,1,1)
# end = datetime.date(2000,12,31)
# a = 0
# while True:
#     if start.weekdat() == 0:
#         a += 1
#         start += datetime.timedelta(days=1)
#         if start > end:
#             break


# 顺子日期 蓝桥
# start = datetime.date(2022,1,1)
# end = datetime.date(2022,12,31)
# a = 0
# while True:
#     #判断日期是否存在顺子,转换成yyyymmdd格式
#     date1 = start.strftime("%Y%M%D")
#     print(date1)
#     if '012'in date1 or '123'in date1:
#         a+=1
#     start +=datetime.timedelta(days=1)
#     if end < start:
#         break
# print(a)


# 函数
# 组织好的,可重复使用的,用来实现单一,或相关联功能的代码块
# def 函数名(参数列表):
#     函数体
# def Max(a,b):    形参
#     if a>b:
#         return a
#     else:
#         return b

# 函数的调用
# 返回值 = 函数名(输入参数)
# x = Max(3,5)  实参
# print(x)

# 形参实参

# 值传递 形参变实参不变 传数值 参数为不可变 字符串数字元组
# 引用传递 传变量 参数为可变类型,列表,字典
# 传递列表字典时,传递一个副本,这样就算修改实参也不会发生变化

# 位置参数  参数个数相同,顺序一一对应
# def f(a,b,c,d,e):
#     print(a)
#     print(b)
#     print(c)
#     print(d)
#     print(e)
# f(1,2,3,4,5)

# 默认参数
# 定义函数时给一个形参默认值,所有的默认参数必须放在最后
# 调用时省略该参数则该参数为默认值
#
# 不定长参数*
# 形参前加* 可按位置参数的格式传递多个参数
# 加*的参数会以元组(tuple)的形式导入,存放所有为命名的变量参数
# def f(a,b,*argtuple):
#     print(a)
#     print(b)
#     print(argtuple)
# f(1,2,3,4,5,6,7)


# 计算传递的所有参数的绝对值之和
# def get_abs_sum(*argtuple):
#     a = 0
#     for i in argtuple:
#         a += abs(i)
#     return a
#
# print(get_abs_sum(1,2,4,5,6,-1))

# 可使用global使在内部使用全局变量

# Math库
# math.e 欧拉数
# .inf 正无穷大浮点
# .nan 返回浮点
# .pi 圆周率
# .tau 数学常数
# .sqrt() 平方根
# .gcd 若干数字最大公约数


# 竞赛常用标准库  collections

# counter 计数器
from collections import Counter, defaultdict  # 导入
# a = ["apple","banana","apple","cat","cat","cat","dog"]
# # b = {}
# # for x in a:
# #     b[x] = b.get(x,0)+1
# # print(b)
#
# b = Counter(a)
# print(b)
# print(type(b))

# 常用函数
# most_common(k) 筛选出现频率topk
# elements()   返回一个迭代器,每个元素重复对应次数
# clear() 清空
# 大部分字典功能    数学运算

# a = ["apple","banana","apple","cat","cat","cat","dog"]
# b = Counter(a)
# print(b)
# print(b.most_common(2))
# print(b.elements())
# print(list(b.elements()))
# print(b.keys())
# print(b.values())

# deque 双端队列
# 类似list 插入删除更高效

from collections import deque

# a = deque([1,2,3,4])
# a.append(5)
# a.appendleft(0)
# print(a)
#
# a.popleft()
# print(a)
#
# a.pop()
# print(a)
#
# a.extend([2,3,4])
# print(a)
#
# a.remove(2)
# print(a)

# clear 清空  copy拷贝 count计数 index(x[,start[,stop]])返回x在deque的位置 reverse 逆序
# rotate(n = l) 向右循环移动n  maxlen deque的最大尺寸,无限定为None

# defaultdict
# 有默认值的字典  获取key 1. get  2. []
# 使用dict时,如引key不存在 抛出KeyError
# 希望key不存 返回一个默认值 可用defaultdict

# d = {}
# print(d)

# d = defaultdict(int)
# print(d['x'])
#
# d = defaultdict(list)
# print(d['x'])
#
# d = defaultdict(set)
# print(d['x'])
#
# d = defaultdict(dict)
# print(d['x'])

# 例子,传统写法第一步就报错,需要先给d[k]一个初始值
# s = [('a',1),('b',2),('c',3),('d',4),('a',3)]
# d = defaultdict(list)
# for k,v in s:
#     d[k].append(v)
# print(d)


# OrderedDict  有序字典
# key按照插入的顺序排序

# popitem()
# 3.7及以下字典随机删除一个键值对然后返回
# 3.7及以上字典删除最后一个元素
# OrderedDict可指定删除

from collections import OrderedDict
# s = [('a',1),('b',2),('c',3),('d',4)]
# d = dict(s)
# print(d)
# while len(d) != 0:
#     print(d.popitem())
#     print(d)    #普通字典

# s = [('a',1),('b',2),('c',3),('d',4)]
# d = OrderedDict(s)
# print(d)
# while len(d) != 0:
#     print(d.popitem(last=False))    #可指定
#     print(d)       #有序字典


# OrderedDict 可把某一键值对移动到首尾
# s = [('a',1),('b',2),('c',3),('d',4)]
# d = OrderedDict(s)
# print(d)
#
# d.move_to_end('a')  #默认放尾
# print(d)
#
# d.move_to_end('c',False)
# print(d)

# heapq
# 堆 完全二叉树,每个节点小于等于子节点
# 每个节点k都有两个子节点,2k+1,2k+2
# import heapq
# a = [1,3,6,7,8,9,4]
# heapq.heapify(a)          转最小堆  想要大堆加负号
# del_item = heapq.heappop(a)
# print(del_item)
# print(a)
#
# heapq.heappush(a, 5)   加x
# print(a)
#
# heapq.heappop(a)   弹最小
# print(a)
#
# heapq.heapreplace(a, 5) 谈最小加x
# print(a)


# Functool模块
# 应用于高阶函数   即参数返回值为其他函数的函数
# 仅学习偏函数  partial
# partial 冻结某些函数的参数或者关键字参数然后返回一个函数

from functools import partial
#定义函数

# def Add(a,b,c):
#     print(a)
#     print(b)
#     print(c)
#     print(a+b+c)

# Add(1,2,3)

# add_fix_c = partial(Add, 2,3)
# add_fix_c(5)

# def add(*args,**kwargs):
#     #打印位置参数
#     for n in args:
#         print(n)
#     #打印关键字参数
#     for k,v in kwargs.items():
#         print('%s:%s'%(k,v))

# #普通调用
# add(1,2,3,v1=10,v2=20)
# print("-"*10)

# # 偏函数调用
# add_partial = partial(add,1,2,v1=10,v2=20)
# print(add_partial(1,2,3,v3=30))


# itertools  迭代器工具 无限
from itertools import count, cycle, repeat, permutations

# for x in count(start=0,step=1):
#     print(x)

# for x in cycle("hello"):
#     print(x)

# for x in repeat([1,2,3,4,5],100):
#     print(x)

# 有限迭代器
from itertools import accumulate,chain,product,permutations,combinations
import operator
# a = [1,2,3,4,5]
# b = list(accumulate(a,operator.mul))
# print(b)

#合并多个迭代器
# for x in chain('ABC','DEF','GHI'):
#     print(x)

#排列组合迭代器
# 笛卡尔积
# a = list(product([1,2,3],[2,3,4]))
# print(a)

#repeat 表示可迭代序列重复的次数
# a = list(product([1,2,3],repeat=2))
# print(a)

# permutations      排列
# a = list(permutations([1,2,3,4],r=2))   #r为排列的长度
# for i in a:
#     print(i)

#combinations       组合
# a = list(combinations([1,2,3,4],r=2))   #r为排列的长度
# for i in a:
#     print(i)


# 类和对象
# class student:
#     def __init__(self,name,sex,age):    #构造函数,可包含多个参数,但必须包含self参数 必须为第一个 不需要手动传参
#         self.name=name
#         self.sex=sex
#         self.age=age
#         self.sex_list=["女","男"]
#
#     def get_sex(self):
#         return self.sex_list[self.sex]


# def gcd(a,b):
#     r = a%b
#     while r!=0:
#         a= b
#         b = r
#         r = a%b
#     return b
#
# #gcd(a,b)*lcm(a,b) = a*b
# def lcm(a,b):
#     return a*b//gcd(a,b)
#
#
# def is_prime(n):
#     if n < 2:
#         return False
#     m = int(n**0.5)
#     for i in range(2,n):
#         if n%i==0:
#             return False
#     return True



# 排序
# sorted排序
# sorted(iterable,key=None,reverse=False):      返回一个排序后的结果
# iterable    可迭代对象
# key 主要是用来比较的元素,只有一个参数,具体的函数参数取自可迭代对象中,指定可迭代对象中一个元素来进行排序
# reverse 规则排序 reverse = True 降序   reverse = False 升序(默认)

# a = [1,2,3,4,5]
# sorted_a = sorted(a)
# print(a)
# print(sorted_a)
#
# sorted_a = sorted(a, reverse=True)
# print(sorted_a)


# from functools import cmp_to_key
#
# def cmp(a,b):
#     if len(a) < len(b):
#         return -1
#     elif len(a) > len(b):
#         return 1
#     else:
#         if a <= b:
#             return -1
#         elif a > b:
#             return 1
#
# a = ["Python","Swift","Java","C++"]
# # sorted_a = sorted(a)
# # print(sorted_a)
# sorted_a = sorted(a,key=cmp_to_key(cmp))
# print(sorted_a)

# a = [1,2,3,4,5]
# a.sort()
# print(a)

#list.sort 排序
# from functools import cmp_to_key
#
# def cmp(a,b):
#     if abs(a)<abs(b):
#         return -1
#     elif abs(a)>abs(b):
#         return 1
#     else:
#         return 0
#
# a = [-2,-1,-4,-5]
# a.sort(key=cmp_to_key(cmp))
# print(a)

# sort() 调用方式list.sort()   返回值  自身被排序,没有返回值 只适用于list,稍微快一点
# sorted()  调用方式 sotr(list)  返回值 返回一个新的排序好的list  适用于所有可迭代序列


# 二分查找 bisect
# bisect 模块 维护一个已排序列表,支持二分查找,二分插入
# bisect_left(a,x,lo=0,hi=len(a)):
# 查找有序列表a中,插入元素x的第一个位置
# 如果a中存在元素x,返回第一个x的位置

# bisect_right(a,x,lo=0,hi=len(a)):
# 查找有序列表a中,插入元素x最后一个位置
# 如果a中存在元素x,返回最后一个x的位置+1

# from bisect import *
# a = [1,1,2,2,2,4,5]
# x = 3
# print("x={},a中第一个位置{}".format(x,bisect_left(a,x)))


# def calt_order_cost(*args,coupon=0,score=0,express):
#     total_price = [goods[1] * goods[2] for goods in args]
#     total_cost = sum(total_price)
#
#     if total_cost >= 5000 and coupon <= total_cost:
#         total_cost -= coupon
#
#     if total_cost >= 5000 and score//100 <= total_cost:
#         total_cost -= score//100
#
#     total_cost += express
#     return total_cost
#
# total = calt_order_cost(("1",188,2),("2",100,4),("3",200,2),coupon=10,score=4000,express=9.9)

# print(total)
