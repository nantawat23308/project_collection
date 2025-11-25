"""This module is an utility tool to manage apollo servers.
It will use a csv file as an input to define list of servers. Three columns in the input csv file. The first column
must be Host IP address, and rest of two can be machine owner and machine name.

In this utility, there are four pull down menus: Action, Host List, Utility and About.

- Action: contains 'Get Hosts List', 'Check Login', 'Get Apollo Version', 'Apollo Update' commands.

  -- Get Hosts list: ask user to select the input csv file. Then it will base on the input file name generates the
     output filename. For example: input file is xxx.csv, then the output file will be xxx_Output.csv
     In this action, script also scans the input file to see if there is a duplicated IP. If there is, script will
     exit and print out the message in the terminal window.

  -- Check Login: verifies to see if each host can be login correctly. If not, this host will not perform any further
     actions and status will be marked down at the <Check Login> column in the output csv file.
     <Check Login> is at Column 3. Note: Column count starts from 0.

  -- Get Apollo Version: script will query apollo version for each host and the result will be marked down at the
     <Apollo Version> column.
     <Apollo Version> is at Column 4. Note: Column count starts from 0.

  -- Apollo Update: script will run apollo update for each host and the result will be marked down at the
     <Apollo Update> column. -- not run this command so far.
     <Apollo Update> is at Column 5. Note: Column count starts from 0.

- Host List: contains 'Shown Hosts List' command.

  -- Show Hosts List: after run 'Get Hosts List', user can use this command to display the status of Hosts List at any
     time. This is especially useful when user run the clear screen command.

- Utility: contains 'Clear Screen' command.
  -- Clear Screen: it can be run at any time after this script running. This command is useful whenever running
     results are full of screen. User can run this command to clear screen then run Show Hosts List to see the current
     Hosts' status.

- About: contains the current version of script.

"""

from tkinter import *
from tkinter.filedialog import askopenfilename
import threading
import paramiko
import csv
import sys
import time
# import os

# global variables
hosts = []
hosts_info = []
title = []
duplicate_ip = 0
threads = []
removed_hosts = []
output_csv_filename = ''

# Followings are Login Status Column, Apollo Version Column, Apollo Update Column
LOGIN_COL = 3
VERSION_COL = 4
CHECK_COL = 5
UPDATE_COL = 6

# ssh generic login credentials
port = 22
username = '...'
password = '...'

root = Tk()
root.title('Apollo Update Window')
root.geometry('1020x650')
root.resizable(0, 0)
menu_bar = Menu(root)

text = Text()


def show_instruction():
    """Show instructions when application starts.
    :return:
    """
    instruction = '\
    ====== Instruction: ====== \n\n\
    1) Please create a \'xxx.csv\' file containing hosts information and save it in your local drive. \n\
       The format should be Host_IP_Address, Machine_Owner, Machine_Name.\n\
    2) Click \'Get Hosts List\' in \'Action Menu\', then select \'xxx.cvs\' file when a open file window shows up.\n\
    3) Click \'Login to Hosts\'in the Action Menu.  Program will attempt to make an ssh connection with generic\n\
       login credentials and if it fails, script will mark it with the login result and no further action will be\n\
       executed for this certain host. \n\
    4) Click \'Query Apollo Version\' in \'Action Menu\', program will list apollo version for each host. \n\
       Please be patient to wait for command execution finished. It should take a few seconds/minutes.\n\
    5) Output file will be created after command execution. Output file name will base on \'xxx.csv\' and adding\n\
       \'_Output to the input file name. \n\
       For example: if host information file is \'hosts.csv\', then output file name will be \'hosts_Output.csv\'\n\
    ==========================================================================================================\n\n'

    text.insert(END, instruction)


def gen_output_file(filename):
    """ Create log file.  filename of log file will use input filename as an input and append _Output to the
    input filename. For example, input filename: xxx.csv, output filename: xxx_Output.csv.

    :param filename:
    :return: None
    """
    """ Create log file.  filename of log file will use input filename as an input and append _status.txt.

    :param filename: name of the input file
    :return: None
    """
    index = filename.find('.')
    global output_csv_filename
    output_csv_filename = filename[:index] + '_Output' + filename[index:]
    # os.system('touch ' + output_csv_filename)
    text.insert(END, '\n====== Output File will be Saved into: ' + output_csv_filename + '\n\n')


def write_csv_file():
    """Write result to output_csv_file.
    :return: None
    """
    global output_csv_filename

    result_file = open(output_csv_filename, 'wb')
    writer = csv.writer(result_file, dialect='excel')
    writer.writerow(title)
    for host_info in hosts_info:
        writer.writerow(host_info)

    result_file.close()


def get_hosts_list():
    """
    Click 'Get_Hosts_List' command in 'Action' menu, it will ask user to select a .csv file as input.
    Then it will check if there is a duplicated IP address. If there is, script will quit running.

    :return: None
    """
    hosts[:] = []  # empty list first
    hosts_info[:] = []
    removed_hosts[:] = []
    global title
    message = ''
    filename_path = askopenfilename(filetypes=[('CSV files', '.csv')])
    if filename_path:
        gen_output_file(filename_path)
        hosts_ip_file = open(filename_path)
        file_reader = csv.reader(hosts_ip_file)
        for row in file_reader:
            hosts.append(row[0:][0])
            hosts_info.append(row)

        hosts.pop(0)
        title = hosts_info.pop(0)

        for host in hosts:
            if hosts.count(host) > 1:
                global duplicate_ip
                duplicate_ip = 1
                index = hosts.index(host)
                message = 'Found duplicated Server IP Address in .csv file. Please correct it.'
                print (message)
                print (str(hosts_info[index]) + ' <===== Duplicated IP Address!!!')
                break
        title.extend(['Check Login', 'Query Apollo Version', 'Query Apollo Check Update', 'Apollo Update Status'])
        for host_info in hosts_info:
            host_info.extend(['', '', ''])
        show_host_list()  # display hosts
        hosts_ip_file.close()
    else:  # cancel button clicked
        message = 'No Host File Selected! Please select a host file.\n'

    text.insert(END, message)

    if duplicate_ip == 1:
        root.destroy()  # quit


def show_host_list():
    """Display hosts information once 'Show_Hosts_List' is selected. It will print out the latest hosts information,

    :return: None
    """
    num = 0
    if hosts_info:
        num_of_hosts = len(hosts_info)
        insert_line('*', 60)
        text.insert(END, str(title) + '\n')
        for host_info in hosts_info:
            num += 1
            text.insert(END, str(num) + ') ' + str(host_info) + '\n')
    else:
        text.insert(END, "Hosts List is empty!\n"
                         "To get Hosts list, please click 'Get Hosts List' in 'Action' menu first.\n")
        num_of_hosts = 0
    text.insert(END, 'Total Number of Host in Hosts Table ' + str(num_of_hosts) + '\n')
    insert_line('*', 60)


# -----------------------------------------------
def about():
    """Display this utility's version.

    :return:
    """
    text.insert(END, '\n========== Utility Version 1.1 ========== \n\n')
    # Version 1.0: first release
    # Version 1.1:
    # 1.1 - 1) add timeout feature in case there is no response for ssh command, default is 60 seconds.
    # 1.1 - 2) add try, except for ssh query version, update commands
    # 1.1 - 3) put problem hosts into removed host list in command of 'check-update' and 'update'
    # 1.1 - 4) add sleep(0.2) between each thread.


def insert_line(char, number):
    """base on the input char and number to print out a line of string

    :param char: char
    :param number: int
    :return: None
    """
    text.insert(END, (char * number) + '\n')


def clear_screens():
    """Clear print out screen and re-display instruction

    :return: None
    """
    text.delete('1.0', END)
    show_instruction()


def close():
    """Close program and exit this utility.

    :return:
    """
    root.destroy()


def start_ssh(host, commands, num, tout=60):
    """
    set default timeout is 60, because for some hosts, there is no response for command 'apollo --check-update'.
    :param host: string - ip of remote host
    :param commands: list of string - commands to be run on remote host
    :param num: string
    :param tout: int
    :return: None
    """

    outlines = []
    error_lines = []
    result = ''

    ssh = paramiko.SSHClient()

    # In case need to check log file, enable the following line
    paramiko.util.log_to_file('ssh_login')

    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    # In case the server's key is unknown,
    # we will be adding it automatically to the list of known hosts
    # ssh.load_host_keys(os.path.expanduser(os.path.join("~", ".ssh", "known_hosts")))

    ssh.connect(host, username=username, password=password, look_for_keys=False)

    for command in commands:
        if command == 'apollo --check-update':
            item = CHECK_COL
            outline_num = 0
        elif command == 'apollo version':
            item = VERSION_COL
            outline_num = -1
        else:   # should be command 'apollo update'
            item = UPDATE_COL
            outline_num = -1
        try:
            stdin, stdout, stderr = ssh.exec_command(command, timeout=tout)
            stdin.flush()
            with outlock:
                outlines = stdout.readlines()
                error_lines = stderr.readlines()
        except Exception:
            pass
        else:
            if error_lines:
                result = error_lines[-1]
                removed_hosts.append(host)
            else:
                result = str(outlines[outline_num]).strip('\n')
        if not outlines and not error_lines:  # no error, no response, encountered timeout issue
            result = 'Timeout'
            removed_hosts.append(host)

        hosts_info[int(num)].pop(item)
        hosts_info[int(num)].insert(item, result)

    ssh.close()


def ssh_login(host, num):
    """Check if host can be logged in and then filter out un-login-able hosts.
    For those un-login-able hosts, there is no further action to be executed.
    Like script will not perform 'query apollo version' etc.

    :param host: string
    :param num: int
    :return: None
    """
    item = LOGIN_COL
    ssh = paramiko.SSHClient()
    paramiko.util.log_to_file('ssh_login')
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        # ssh.load_host_keys(os.path.expanduser(os.path.join("~", ".ssh", "known_hosts")))
        ssh.connect(host, username=username, password=password, timeout=10, look_for_keys=False)
    except Exception:
        err = sys.exc_info()[0]
        hosts_info[int(num)].pop(item)
        hosts_info[int(num)].insert(item, err)
        removed_hosts.append(host)
    else:
        hosts_info[int(num)].pop(item)
        hosts_info[int(num)].insert(item, 'Login OK')
    finally:
        ssh.close()


def update():
    """

    :return: None
    """
    num = 0
    commands = ['apollo update']
    text.insert(END, 'Update Apollo Results: \n')
    for h in hosts:
        if h in removed_hosts:
            print (str(num+1) + ') Issued Host, No Update at: ===> ' + h)
            hosts_info[num].pop(UPDATE_COL)
            hosts_info[num].insert(UPDATE_COL, 'N/A')
        else:
            print (str(num+1) + ') Update Apollo at: ' + h)
            t = threading.Thread(target=start_ssh, args=(h, commands, str(num),))
            t.start()
            threads.append(t)
            time.sleep(0.2)
        num += 1
    for t in threads:
        t.join()

    print ('========== Command: ' + str(commands) + ' Finished! ==========\n')

    text.insert(END, str(title) + '\n')
    num = 1
    for host_info in hosts_info:
        text.insert(END, str(num) + ') ' + str(host_info) + '\n')
        num += 1

    write_csv_file()


def query_apollo_version():
    """Perform query apollo version for each host in the hosts list.

    :return: None
    """
    num = 0
    item = VERSION_COL
    commands = ['apollo version']
    text.insert(END, 'Update Apollo Version Results: \n')
    for h in hosts:
        if h in removed_hosts:
            print (str(num+1) + ') Issued Host, No Action at: ===> ' + h)
            hosts_info[num].pop(item)
            hosts_info[num].insert(item, 'N/A')
        else:
            print (str(num+1) + ') Query Apollo version at: ' + h)
            t = threading.Thread(target=start_ssh, args=(h, commands, str(num),))
            t.start()
            threads.append(t)
            time.sleep(0.2)
        num += 1
    for t in threads:
        t.join()

    print ('======== Command: ' + str(commands) + ' Finished! =========\n')

    text.insert(END, str(title) + '\n')
    num = 1
    for host_info in hosts_info:
        text.insert(END, str(num) + ') ' + str(host_info) + '\n')
        num += 1
    write_csv_file()


def query_check_update():
    """Perform query apollo --check_update for each host in the hosts list to identify
    if apollo update is available.  This check allows confirmation that servers are
    registrerd to the correct distribution channel.  Historically there have been issues
    where production servers can see staging release and staging servers cannot update
    to new version that should be abailable in staging environment.

    :return: None
    """
    num = 0
    item = CHECK_COL
    commands = ['apollo --check-update']
    text.insert(END, 'Check Apollo update Results: \n')
    for h in hosts:
        if h in removed_hosts:
            print (str(num+1) + ') Issued Host, No Action at: ===> ' + h)
            hosts_info[num].pop(item)
            hosts_info[num].insert(item, 'N/A')
        else:
            print (str(num+1) + ') Check Apollo update at: ' + h)
            t = threading.Thread(target=start_ssh, args=(h, commands, str(num),))
            t.start()
            threads.append(t)
            time.sleep(0.2)
        num += 1
    for t in threads:
        t.join()

    print ('======== Command: ' + str(commands) + ' Finished! =========\n')

    text.insert(END, str(title) + '\n')
    num = 1
    for host_info in hosts_info:
        text.insert(END, str(num) + ') ' + str(host_info) + '\n')
        num += 1
    write_csv_file()


def check_login():
    """Attempt to SSH to each server in list and confirm login is successful.
    If login fails, server is removed from list and will not be included in
    subsequent calls.

    :return: None
    """
    removed_hosts[:] = []
    num = 0
    for h in hosts:
        print (str(num+1) + ') Check Login Host: ' + h)
        t = threading.Thread(target=ssh_login, args=(h, str(num),))
        t.start()
        threads.append(t)
        num += 1
        time.sleep(0.2)
    for t in threads:
        t.join()

    print ('======== login check Finished! ==========\n')

    text.insert(END, 'Check Login Status:\n')
    text.insert(END, str(title) + '\n')
    number = 1
    for host_info in hosts_info:
        text.insert(END, str(number) + ') ' + str(host_info) + '\n')
        number += 1

    write_csv_file()


outlock = threading.Lock()
show_instruction()

# create a pull down menu, and add it to the menu bar
update_menu = Menu(menu_bar, tearoff=0)
update_menu.add_command(label='Get Hosts List', command=get_hosts_list)
update_menu.add_command(label='Login to Hosts', command=check_login)
update_menu.add_command(label='Query Apollo Version', command=query_apollo_version)
update_menu.add_command(label='Query Apollo Check Update', command=query_check_update)
update_menu.add_command(label='Upgrade Apollo', command=update)
update_menu.add_separator()
update_menu.add_command(label='Exit', command=close)
menu_bar.add_cascade(label='Action', menu=update_menu)

# create a pull down menu for Host list if screen got cleared
list_menu = Menu(menu_bar, tearoff=0)
list_menu.add_command(label='Show Hosts List', command=show_host_list)
menu_bar.add_cascade(label='Hosts List', menu=list_menu)

# create another pull down menus
clear_screen = Menu(menu_bar, tearoff=0)
clear_screen.add_command(label='Clear Screen', command=clear_screens)
menu_bar.add_cascade(label='Utility', menu=clear_screen)

# create more pull down menus
about_menu = Menu(menu_bar, tearoff=0)
about_menu.add_command(label='Version', command=about)
menu_bar.add_cascade(label='About', menu=about_menu)

# display the menu
root.config(menu=menu_bar)

scrollbar = Scrollbar(root)
scrollbar.pack(side=RIGHT, fill=Y)
text.config(width=160, height=15)
text.pack(side=LEFT, fill=Y)
scrollbar.config(command=text.yview)
text.config(yscrollcommand=scrollbar.set)

root.mainloop()