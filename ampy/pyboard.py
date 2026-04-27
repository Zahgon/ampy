#!/usr/bin/env python

"""
pyboard interface

This module provides the Pyboard class, used to communicate with and
control the pyboard over a serial USB connection.

Example usage:

    import pyboard
    pyb = pyboard.Pyboard('/dev/ttyACM0')

Or:

    pyb = pyboard.Pyboard('192.168.1.1')

Then:

    pyb.enter_raw_repl()
    pyb.exec('pyb.LED(1).on()')
    pyb.exit_raw_repl()

Note: if using Python2 then pyb.exec must be written as pyb.exec_.
To run a script from the local machine on the board and print out the results:

    import pyboard
    pyboard.execfile('test.py', device='/dev/ttyACM0')

This script can also be run directly.  To execute a local script, use:

    ./pyboard.py test.py

Or:

    python pyboard.py test.py

"""

import sys
import time

_rawdelay = None

try:
    stdout = sys.stdout.buffer
except AttributeError:
    # Python2 doesn't have buffer attr
    stdout = sys.stdout

def stdout_write_bytes(b):
    pass

class PyboardError(BaseException):
    pass

class TelnetToSerial:
    def __init__(self, ip, user, password, read_timeout=None):
        pass

    def __del__(self):
        self.close()

    def close(self):
        pass

    def read(self, size=1):
        pass

    def write(self, data):
        pass

    def inWaiting(self):
        pass

class Pyboard:
    def __init__(self, device, baudrate=115200, user='micro', password='python', wait=0, rawdelay=0):
        pass

    def close(self):
        pass

    def read_until(self, min_num_bytes, ending, timeout=10, data_consumer=None):
        pass

    def enter_raw_repl(self):
        # Brief delay before sending RAW MODE char if requested
        pass

    def exit_raw_repl(self):
        pass

    def follow(self, timeout, data_consumer=None):
        # wait for normal output
        pass

    def exec_raw_no_follow(self, command):
        pass

    def exec_raw(self, command, timeout=10, data_consumer=None):
        pass

    def eval(self, expression):
        pass

    def exec_(self, command, stream_output=False):
        pass

    def execfile(self, filename, stream_output=False):
        pass

    def get_time(self):
        pass

# in Python2 exec is a keyword so one must use "exec_"
# but for Python3 we want to provide the nicer version "exec"
setattr(Pyboard, "exec", Pyboard.exec_)

def execfile(filename, device='/dev/ttyACM0', baudrate=115200, user='micro', password='python'):
    pass

def main():
    def execbuffer(buf):
        pass
    pass
