#!/usr/bin/env python3

import sys
import os


project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(project_root)
sys.path.insert(0, project_root)


from cli.interface import main

if __name__ == "__main__":
    main()