def student_data(info):
    print(f'name: {info[0]}')
    print(f'course: {info[1]}')
    print(f'gra_year: {info[2]}')
    print('-------end------')      


data = [['varsha','PFS','2026'],
         ['dileep','JFS','2025'],
         ['ravi', 'DA','2026'],
         ['saaketh','DS','2026'],
         ] 

for i in data:
         student_data(i)
