# -*- coding: utf-8 -*-

import ctypes
import os
import shutil
import time
import xmlrpclib
import logging

from SimpleXMLRPCServer import SimpleXMLRPCRequestHandler
from SimpleXMLRPCServer import SimpleXMLRPCServer


# Restrict to a particular path.
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)


# Create server
# Tester IP, Port (Assign based on tester)
server = SimpleXMLRPCServer(("10.1.1.7", 9998),
                            requestHandler=RequestHandler)
server.register_introspection_functions()


def execute_dll(dll_path, function_name, concatenate_str, output_val=0, data_arg='str'):
    """
    Execute DLL
    :return:
    """
    print('\n')
    print('Executing New Function')
    print('path received from apollo : {}'.format(dll_path))
    print('function name received from apollo : {}'.format(function_name))
    print('loading library.....')

    try:
        lib_dll = ctypes.CDLL(dll_path)
        attr_dll = getattr(lib_dll, function_name)

        # Output
        status = ctypes.c_bool()
        output = ctypes.create_string_buffer(10000)

        if output_val == 1:
            if data_arg == 'uint8':
                return_type = ctypes.c_uint8()

            elif data_arg == 'double':
                return_type = ctypes.c_double()

            else:
                return_type = ctypes.create_string_buffer(1000)

            attr_dll('{}'.format(concatenate_str), None, ctypes.byref(return_type), ctypes.byref(status), output, None)
            ret_dll_attr = [status.value, output.value, return_type.value]

        elif output_val == 2:
            if data_arg == 'double':
                return_type = ctypes.c_double()
                return_type_2 = ctypes.c_double()

            else:
                return_type = ctypes.create_string_buffer(1000)
                return_type_2 = ctypes.c_double()

            attr_dll('{}'.format(concatenate_str), None, ctypes.byref(return_type), ctypes.byref(return_type_2),
                     ctypes.byref(status), output, None)
            ret_dll_attr = [status.value, output.value, return_type.value, return_type_2.value]

        elif output_val == 3:
            return_type = ctypes.c_int() * 6
            return_type_1 = ctypes.c_int() * 6
            return_type_2 = ctypes.create_string_buffer(300)

            attr_dll('{}'.format(concatenate_str), None, return_type, return_type_1, ctypes.byref(return_type_2),
                     ctypes.byref(status), output, None)
            ret_dll_attr = [status.value, output.value, return_type, return_type_1, return_type_2.value]

        else:
            attr_dll('{}'.format(concatenate_str), None, ctypes.byref(status), output, None)
            ret_dll_attr = [status.value, output.value]

        print('\n')
        print('Execution Completed!')
        print('--------------------------------------------------------')
        print('NOTE: If Status Return "True" mean Fail.')
        print('Status : {}'.format(status.value))
        print('Source : {}'.format(output.value))
        print('Return DLL Attribute : {}'.format(ret_dll_attr))
        print('--------------------------------------------------------')
        print('\n')

        return ret_dll_attr

    except Exception as ex:
        print(ex)

        return ex


server.register_function(execute_dll, 'send')

server.serve_forever()
