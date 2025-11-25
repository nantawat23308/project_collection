import logging
import os
import time
log = logging.getLogger(__name__)

class Check_hipot_status():
    def __init__(self, pid):
        self.path = os.path.abspath('/tftpboot/status/')        
        self.pid = lib.get_container_pid(pid)
        self.file_path = '{}previous.txt'.format(self.path)
        self.line_num = [0,1]
        os.mkdir(self.path) if not os.path.isdir(self.path) else None
        
                
    def __str__(self):
        return self.pid
    
    def check_previous(self):
        if os.path.isfile(self.file_path):
            with open('retest.txt', 'r') as f:
                lines = []
                for i,line in enumerate(f):
                    if i in self.line_num:
                        lines.append(line.strip())
                    elif i > 2:
                        break
        return lines[0].split(':')[1]
            
        
        

def get_file():
    check_hipot_status = Check_hipot_status
    try:
        with open('retest.txt', 'r') as f:
            line_num = [0]
            lines = []
            for i,line in enumerate(f):
                if i in line_num:
                    lines.append(line.strip())
                elif i > 2:
                    break
    except Exception as er:
        log.error(er)
        with open('retest.txt', 'wb') as f:
            f.write()
        