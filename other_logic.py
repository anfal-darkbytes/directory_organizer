import shutil
import os

# entered_path = input("Please enter the path for the folder: ")
#
#
# if entered_path == "":
#     print("Please enter a valid path")
# else:
#     enter_folder_name = input("Please enter the name of the folder: ")
#     if enter_folder_name == "":
#         print("Please enter a valid folder name")
#     else:
#         enter_file_extension = input("Please enter the file extension: ")
#         if enter_file_extension == "":
#             print("Please enter a valid file extension")
#         else:
#             try:
#                 print('debug-1')
#                 os.path.exists(entered_path)
#                 print('debug-2')
#                 os.mkdir(entered_path + '/' + enter_folder_name)
#                 print('debug-3')
#                 for file in os.listdir(entered_path):
#                     print('debug-4')
#                     if file.endswith(enter_file_extension):
#                         shutil.move(os.path.join(entered_path, file), entered_path + "/" + enter_folder_name)
#
#             except Exception as e:
#                 print(f"error: {e}")
#
#


# enter_path = input("Enter the path of the folder: ")
# try:
#     os.path.exists(enter_path)
#     file_map = {}
#     print('debug 1')
#     for file in os.listdir(enter_path):
#         print('debug 1.1')
#         space_removed = file.replace(" ", "")
#         end_point = space_removed.split(".")[0]
#         print('debug 1.2')
#         if end_point in file_map:
#             file_map[end_point].append(file)
#         else:
#             file_map[end_point] = [file]
#     print('debug 2')
#     for file_ext in file_map:
#         os.mkdir(enter_path + '/' + file_ext)
#         for file in file_map[file_ext]:
#             shutil.move(enter_path + '/' + file, enter_path + '/' + file_ext)
#
# except Exception as e:
#     print(f"error: {e}")

# enter_path = input("Enter the path of the folder: ")
# ext_list = ['gif', 'jpg', 'pdf', 'exe', 'png']
# try:
#     os.path.exists(enter_path)
#     files_list = os.listdir(enter_path)
#     for folder_name in ext_list:
#         os.mkdir(os.path.join(enter_path, folder_name))
#     for file in files_list:
#         print("debug 1")
#         for extension in ext_list:
#             print("debug 2")
#             if file.endswith(extension):
#                 print(f'path ==> {os.path.join(enter_path)}')
#                 shutil.move(enter_path + '/' + file, enter_path + '/' + extension + '/' + file)
#                 print("debug 4")
# except Exception as e:
#     print(f"error: {e}")

#
# enter_path = input("Enter the path of the folder: ")
#
# try:
#     os.path.exists(enter_path)
#     ext_map = {
#         'img': ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'jpeg', 'webp', 'tiff', 'bmp', 'eps', 'icon', 'ai', 'psd', 'eps', 'raw', 'apng'],
#         'video': ['mp4', 'avi', 'mkv', 'flv', 'webm', 'mov'],
#         'documents': ['pdf, doc, docx', 'xls', 'xlsx', 'xlsm', 'pdf', 'doc', 'zip', 'txt', 'rtf', 'odt', 'wpd', 'xls', 'xlsx', 'csv', 'ppt', 'pptx', 'odp', 'xps'],
#         'web_sites': ['html', 'css', 'js', 'py', 'exe', 'msi', 'msix', 'gz', 'xml', 'json', 'php']
#     }
#     file_list = os.listdir(enter_path)
#     for folder in ext_map:
#         os.mkdir(enter_path + '/' + folder)
#
#     for file in file_list:
#         for ext in ext_map:
#             for single_ext in ext_map[ext]:
#                 if file.endswith(single_ext):
#                     shutil.move(enter_path + '/' + file, enter_path + '/' + ext + '/' + file)
#                 else:
#                     print('no file to move')
#
# except Exception as e:
#     print(f"error: {e}")


# enter_path = input("Enter the path of the folder: ")
#
# ext_map = {
#         'img': ['png', 'jpg', 'jpeg', 'gif', 'bmp', 'jpeg', 'webp', 'tiff', 'bmp', 'eps', 'icon', 'ai', 'psd', 'eps',
#                 'raw', 'apng'],
#         'video': ['mp4', 'avi', 'mkv', 'flv', 'webm', 'mov'],
#         'documents': ['pdf, doc, docx', 'xls', 'xlsx', 'xlsm', 'pdf', 'doc', 'zip', 'txt', 'rtf', 'odt', 'wpd', 'xls',
#                       'xlsx', 'csv', 'ppt', 'pptx', 'odp', 'xps'],
#         'web_sites': ['html', 'css', 'js', 'py', 'exe', 'msi', 'msix', 'gz', 'xml', 'json', 'php']
#     }
#
# def detect_folder(file_path):
#     for item_in_folder in os.listdir(file_path):
#         if os.path.isdir(file_path + '/' + item_in_folder):
#             print(file_path + '/' + item_in_folder)
#             detect_folder(file_path + '/' + item_in_folder)
#         else:
#             files_list = os.listdir(file_path)
#             for file in files_list:
#                 for ext in ext_map:
#                     for single_ext in ext_map[ext]:
#                         if file.endswith(single_ext):
#                             shutil.move(file_path + '/' + file, enter_path + '/' + ext + '/' + file)
#                         else:
#                             print('no file to move')
#
# def delete_folder(file_path):
#     shutil.rmtree(file_path, ignore_errors=True)
#


# delete_folder(r"C:\Users\PC #03\Downloads\New folder\New folder")
# try:
#     os.path.exists(enter_path)
#     print(f"path exists: {os.path.exists(enter_path)}")
#     file_list = os.listdir(enter_path)
#     for folder in ext_map:
#         if not os.path.exists(enter_path + '/' + folder):
#             os.mkdir(enter_path + '/' + folder)
#
#     # detect_folder(enter_path)
#     delete_folder(enter_path)
#
#
# except Exception as e:
#     print(f"error: {e}")



