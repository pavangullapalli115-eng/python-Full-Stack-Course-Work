data={
'sathvik':{'status':True, 'python':100, 'mysql':99, 'softskills':98},
'ravi': {'status':True, 'python':95, 'mysql':99, 'softskills':98},
'pavan':{'status':False, 'python':None, 'mysql':None, 'softskills,':None},
'dileep': {'status':True, 'python':100, 'mysql':67, 'softskills':98},
'rahul': {'status':True, 'python':56, 'mysql':70, 'softskills':98},
}
user = input("enter the student name:")

if user in data:
  if data[user]['status']:
    sum= data[user]['python']+data[user]['mysql']+data[user]['softskills']
    avg = sum/3
    if avg > 80:
      print(f"congratulations {user}!!!\nyou got 'A' grade")
    elif avg > 60:
      print(f" betterluck {user}!!!\nyou got 'B' grade")
    elif avg > 40:
      print(f" need improvement {user}!!!\nyou got 'C' grade")
    else:
      print(f" {user}, failed in exams.\nbring your parents")

  else:
      print(f" {user} didnt write exams.")
else:
    print(f"{user} not found")
    
    
        
 

        
