# Multithreading in Python
# Multithreading is a concept in Python that allows multiple threads to run concurrently within a single program.

# It helps to perform multiple tasks at the same time without waiting for one task to finish completely.

# import threading
# import time

# class Demo:
#     def m1(self):
#         for i in range(9):
#             print("m1:",i)
#             time.sleep(1)

#     def m2(self):
#            for i in range(7):
#                 print("m2:",i)
#                 time.sleep(1)


# d = Demo()
# t1 = threading.Thread(target= d.m1)
# t2 = threading.Thread(target= d.m2)

# t1.start()
# t2.start()

# import threading

# class student:
#     def std1(self):
#         for i in range(6):
#             print("std1:",i)

#     def std2(self):
#             for i in range(6):
#                 print("std2:",i)

# d = student()
# s1 = threading.Thread(target= d.std1)
# s2 = threading.Thread(target=d.std2)


# s1.start()
# s2.start()


