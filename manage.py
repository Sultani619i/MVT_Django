#!/usr/bin/env python
import os
import sys
import time as t

def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "product_system.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

if __name__ == "__main__": 
    main()
