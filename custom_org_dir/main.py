import argparse
import os
from utils import OrganizeDirectory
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
    parser.add_argument('--folders', nargs='*', help='Enter the folder names')
    parser.add_argument('--extensions', type=eval, help='Enter the list of lists for extension')

    args = parser.parse_args()

    dir_path = args.path
    user_folders = args.folders
    user_extensions = args.extensions

    obj = OrganizeDirectory(args.path, user_extensions, user_folders)
    obj.move_files()










