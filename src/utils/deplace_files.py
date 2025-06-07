import os
import shutil

def copy_folder_contents(src_folder, dest_folder):
    """
    Copie tous les fichiers et sous-dossiers du dossier source vers le dossier destination.
    Si le dossier destination n'existe pas, il est créé.
    Les fichiers existants sont écrasés.
    """
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)
    for item in os.listdir(src_folder):
        s = os.path.join(src_folder, item)
        d = os.path.join(dest_folder, item)
        if os.path.isdir(s):
            copy_folder_contents(s, d)
        else:
            shutil.copy2(s, d)