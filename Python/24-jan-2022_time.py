import time
import logging

log = logging.getLogger(__name__)
print(time.__doc__)
print(time.gmtime())
print(time.ctime())
print(time.localtime())
print(time.strftime('%c %H %I %j %m %M %p %S %U %w %W', time.gmtime()))
print(time.strftime('%A, %d %B %x %X %y %Y %z %Z %%', time.gmtime()))
print(time.strftime('%c', time.gmtime()))
print(time.strftime('%A, %d %B %X', time.gmtime()))
print(time.strftime('%x %X', time.gmtime()))
date = time.strftime('%c', time.gmtime())
status = 'NCS2002-FTA'
data = 'Time Stamp: {} Test Station: {}'.format(date, status)
print(data.split('Test Station:')[1])
log.error(data.split('Test Station:')[0])
print(data)
print(time.strftime('%c', time.gmtime()))
print(time.strftime('%x %X', time.gmtime()))
print(time.time())
print(time.strftime('%Y-%m-%d_%H-%M-%S'))