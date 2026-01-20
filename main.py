import argparse
import os
from utils import OrganizeDirectory
from extensions import ext_map
import logging

logger = logging.getLogger('main.py')



def is_dir(path):
    if os.path.isdir(path):
        return path
    else:
        return logger.error('Directory does not exist')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Organize Directory')
    parser.add_argument('path', type=is_dir, help='Enter path to directory')
    args = parser.parse_args()
    obj = OrganizeDirectory(args.path, ext_map)
    obj.move_files()








