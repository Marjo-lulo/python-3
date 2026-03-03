import datetime

#date = datetime.date.today()
time = datetime.datetime.now()
print(time.strftime("%d-%m-%Y %H:%M:%S"))

ta = datetime.datetime(2030, 1 ,2 ,12 ,30,1)
cr = datetime.datetime.now()
if ta < cr:
    print("Target date has passed")
else:
    print("Target date has not passed")