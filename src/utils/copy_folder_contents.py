import os
import shutil
from tqdm import tqdm

def get_all_files(src_folder):
    """
    Retourne la liste de tous les chemins de fichiers dans src_folder (récursif).
    """
    file_list = []
    for root, _, files in os.walk(src_folder):
        for file in files:
            file_list.append(os.path.join(root, file))
    return file_list

def copy_folder_contents(src_folder, dest_folder):
    """
    Copie tous les fichiers et sous-dossiers du dossier source vers le dossier destination.
    Affiche une barre de progression basée sur le nombre total de fichiers.
    """
    files_to_copy = get_all_files(src_folder)
    for src_file in tqdm(files_to_copy, desc="Copie des fichiers"):
        rel_path = os.path.relpath(src_file, src_folder)
        dest_file = os.path.join(dest_folder, rel_path)
        dest_dir = os.path.dirname(dest_file)
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)
        shutil.copy2(src_file, dest_file)

    print("Copie terminée.")