#using date class
from datetime import date

data = date.today()
print (data)
print('day       :    ',data.day)
print('month     :    ',data.month)
print('year      :    ',data.year)
#using timedelta class
from datetime import datetime, timedelta
data = timedelta(days=5)
before = datetime. now() - data
after = datetime.now() + data
print('before : ',before)
print('after  : ',after)
#using datetime class
from datetime import datetime
data=datetime.now()
print(data)
print('day    : ',data.day)
print('month  :',data.month)
print('year   :',data.year)
print('hour   :',data.hour)
print('minute :',data.minute)
print('secound :',data.second)
print('microsec :',data.microsecond)