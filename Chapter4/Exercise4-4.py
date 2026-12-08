import time
import locale

locale.setlocale(locale.LC_ALL, 'nl_NL.UTF-8')

current = time.localtime(time.time())

month = time.strftime("%B", current)  #you can also use strtime without calculating the current time first
weekno = time.strftime("%U", current)
weekday = time.strftime("%A", current)
print(month, weekno, current.tm_yday, current.tm_mday, weekday)