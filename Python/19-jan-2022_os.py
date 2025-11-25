import os

print(os.path.abspath(__file__))

#os.makedirs('/tftpboot/time_ref.txt') if not os.path.isfile('/tftpboot/time_ref.txt') else 
print(os.path.getatime(os.path.abspath(__file__)))

print(os.makedirs(os.path.abspath(('www.txt'))))

