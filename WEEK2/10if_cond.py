#if condition
#let us consider a movie of avengers. This is a 13+ movie

print('Please enter your datr of birth:')
birth_year=int(input())

current_year=2025
age=current_year-birth_year 

if(age<13):
    print('you can not watch the movie')
    print('wait until you become greater thean 13')

else:
    print('you can watch the movie')
    print('don\'t forget to watch the prequels.')
print('Have a nice time.')