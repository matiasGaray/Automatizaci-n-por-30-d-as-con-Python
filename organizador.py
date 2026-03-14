#!/usr/bin/env python3

from pathlib import Path
import os
import shutil

downloads_path = Path.home() / "Descargas"

extensions_dict = {

    "Imagenes":[".jpg",".jpeg",".png",".svg"],
    "Documentos": [".pdf",".docx",".txt"],
    "Videos": [".mp4",".mov",".avi",".gif"],
    "Instaladores": [".deb",".exe"]

}

def organize_downloads():

    if not downloads_path.exists():
        return f"La ruta {downloads_path} no existe"
    
    for file in downloads_path.iterdir():

        if file.is_file():

            ext = file.suffix.lower()

            for category, extensions in extensions_dict.items():

                if ext in extensions:

                    dst_path = downloads_path / category
                    dst_path.mkdir(exist_ok=True)

                    print(f"Moviendo {file.name} -> {category}/")

                    shutil.move(str(file),str(dst_path / file.name))
                    found = True
                    break

                else:
                    print(f"No se reconoce la extension del archivo {file.name}")


if __name__ == "__main__":

    print(f"Comenzando organizacion de la carpeta {downloads_path}...")

    organize_downloads()
    
    print(f"Fin de la organizacion de la carpeta {downloads_path}, el nuevo esquema de organizacion es: ")
    os.system(f"tree {downloads_path}")



