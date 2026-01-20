import os
import shutil
import logging
logger = logging.getLogger('custom_org_dir/utils.py')

class OrganizeDirectory:

    def __init__(self, path, extensions = None, folders = None):
        self.path = path
        self.extensions = extensions
        self.folders = folders

        if extensions:
            self.extensions = extensions
        else:
            self.extensions = [
                ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'jpeg', 'webp', 'tiff', 'bmp', 'eps', 'icon', 'ai', 'psd','eps', 'raw', 'apng'],
                ['mp4', 'avi', 'mkv', 'flv', 'webm', 'mov'],
                ['pdf, doc, docx', 'xls', 'xlsx', 'xlsm', 'pdf', 'doc', 'zip', 'txt', 'rtf', 'odt', 'wpd', 'xls', 'xlsx', 'csv', 'ppt', 'pptx', 'odp', 'xps'],
                ['html', 'css', 'js', 'py', 'exe', 'msi', 'msix', 'gz', 'xml', 'json', 'php']
            ]
        if folders:
            self.folders = folders
        else:
            self.folders = ['Images', 'Videos', 'Audios', 'Documents', 'Websites']



    def move_files(self):
        for (root, dirs, files) in os.walk(self.path, topdown=True):
            for file in files:
                for index, sing_ext_list  in enumerate(self.extensions):
                    for sing_ext in sing_ext_list:
                        if file.endswith(sing_ext):
                            new_root = self.detect_dir(self.path, index)
                            shutil.move(os.path.join(root, str(file)), os.path.join(new_root, file))

            self.delete_files(root)

    def detect_dir(self, path, index):
        folder = self.folders[index]
        if not os.path.exists(os.path.join(path, folder)):
            os.mkdir(os.path.join(path, folder))
            logger.info(f'Directory is created {os.path.join(path, folder)}')
        else:
            logger.error('Directory already exist')

        return f'{os.path.join(path, folder)}'


    @staticmethod
    def delete_files(base_root):
        if os.listdir(base_root):
            print(f'directory {base_root} is not empty')
        else:
            print('deleting empty directory')
            shutil.rmtree(base_root)
