import calendar

n = int(input()) 

# 2011
week = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
for i in range(n):
	month, day = map(int,input().split())
	year = 2011
	
	print(week[calendar.weekday(year, month, day)])
