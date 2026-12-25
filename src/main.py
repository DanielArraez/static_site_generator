import os

# static = "./static"
#
# print(os.path.exists(static))
#
# print(os.listdir(static))

def list_folder_tree(folder: str) -> list:
    path = "./" + folder
    dir_list = []
    if os.path.exists(folder):
        if len(os.listdir(folder)) == 0:
            return folder
        else:
            for element in os.listdir(folder):
                element_path = os.path.join(folder, element)
                if os.path.isfile(element_path):
                    return element_path
                elif os.path.isdir(element_path):
                    dir_list += [list_folder_tree(element_path)]
        return dir_list

    else:
        raise ValueError(f"Folder with '{folder}' name does not exists")