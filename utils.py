import os
import shutil

class OrganizeDirectory:
    def __init__(self, path, ext_maps):
        self.path = path
        self.ext_maps = ext_maps

    def move_files(self):
        for (root, dirs, files) in os.walk(self.path, topdown=True):
            for file in files:
                for ext in self.ext_maps:
                    self.create_dir(self.path, ext)
                    for single_file in self.ext_maps[ext]:
                        if file.endswith(single_file):
                            self.create_dir(self.path, ext)
                            if os.path.join(self.path, file):
                                shutil.move(os.path.join(root,str(file)), os.path.join(self.path, ext, file))
                            else:
                                print('path not exists')
                        else:
                            print('no such file extension finds')
                    self.delete_files(os.path.join(self.path, ext))
            self.delete_files(root)

    @staticmethod
    def create_dir(path, ext):
        if not os.path.exists(os.path.join(path, ext)):
            os.mkdir(os.path.join(path, ext))
        else:
            print(f'Directory {ext} exists')


    @staticmethod
    def delete_files(base_root):
        if os.listdir(base_root):
            print(f'Directory {base_root} exists and is not empty')
        else:
            print('deleting empty directory')
            shutil.rmtree(base_root)
