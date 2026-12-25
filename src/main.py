import os
import shutil
import pathlib





def list_folder_tree(folder: str) -> list[str]:
    path = "./" + folder

    def recursive(folder_path: str) -> list:
        dir_list = []
        if os.path.exists(folder_path):
            if len(os.listdir(folder_path)) == 0:
                dir_list.append(folder_path)
            else:
                for element in os.listdir(folder_path):
                    element_path = os.path.join(folder_path, element)
                    if os.path.isfile(element_path):
                        dir_list.append(element_path)
                    elif os.path.isdir(element_path):
                        dir_list += recursive(element_path)
            return dir_list

        else:
            raise ValueError(f"Folder with '{folder}' name does not exists")

    return recursive(path)

def delete_folder(folder:str) -> None:
    path = "./" + folder
    for element in os.listdir(path):
        element_path = os.path.join(path, element)
        if os.path.isfile(element_path):
            pathlib.Path.unlink(element_path)
        if os.path.isdir(element_path):
            shutil.rmtree(element_path)

def copy_files_from_folder_to_folder(from_folder: str, to_folder: str) -> None:
    path_from = "./" + from_folder
    path_to = "./" + to_folder

    shutil.copytree(from_folder, to_folder, dirs_exist_ok=True)

def copy_funct(from_folder: str, to_folder: str) -> None:
    list_folder_tree(from_folder)
    delete_folder(to_folder)
    copy_files_from_folder_to_folder(from_folder, to_folder)


copy_funct("static", "public")