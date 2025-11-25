import logging
log = logging.getLogger(__name__)
sd = {'name': 'test', 'description': 'test description'}
d = 'sdasds:sdsdsd:sd3de2f:112:2355'
containers = ['sdasds:sdsdsd:sd3de2f:112:2355']
for i in containers:
    if i.split(':')[1] in sd.keys():
            containers.append(i)
          
print (i.split(':')[1] in sd.keys())
