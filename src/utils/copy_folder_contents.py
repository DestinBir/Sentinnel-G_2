import os
import shutil
from tqdm import tqdm

def copy_folder_contents(src_folder, dest_folder):
    """
    Copie tous les fichiers et sous-dossiers du dossier source vers le dossier destination.
    Si le dossier destination n'existe pas, il est créé.
    Les fichiers existants sont écrasés.
    Affiche une barre de progression avec tqdm.
    """
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)
    items = os.listdir(src_folder)
    for item in tqdm(items, desc=f"Copie de {src_folder}"):
        s = os.path.join(src_folder, item)
        d = os.path.join(dest_folder, item)
        if os.path.isdir(s):
            copy_folder_contents(s, d)
        else:
            shutil.copy2(s, d)