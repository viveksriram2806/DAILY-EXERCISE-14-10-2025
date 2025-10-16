# 1
contacts={'vivek':{'email':'vi@gmail.com','phone' : 7995130479}}
contacts['prasanth']={'email':'p@gmail.com','phone':123456}
contacts['ganesh']={'email':'g@gmail.com','phone':12345789}
contacts['keerthi']={'phone': 345678910, 'email': 'GenAIversity2.com'}
contacts['murali']={'phone': 2345678910, 'email': "GenAIversity1.com"}
contacts['nandini']={'phone': 23456789, 'email': "GenAIversity1.com"}
print(contacts)

name=input()
print(name)
if name in contacts:
    print('email:',contacts[name]['email'])
    print('phone:',contacts[name]['phone'])
else:
    print('record not found')


# 2
s=['vi@gmail.com','p@gmail.com','g@gmail.com','g12@gmail.com','g21@gmail.com','g12@gmail.com']
s=set(s)
s=list(s)
print(s)


# 3
 ## todo list

task =[]

def addTask(task_):
    task.append(task_)


def removeTask(ind):
    task_poped = task.pop(ind)
    return task_poped


# to add task
addTask({"time":10, "work": "login"})
addTask({"time":11, "work": "start working"})
addTask({"time":13, "work": "Take a break"})
print(task)


# to remove a task
print(f"removed task {removeTask(1)}")
print(task)
