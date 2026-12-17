import os
import shutil
from pathlib import Path

Pasta_para_Organizar = Path.home() / "Downloads"
def organizar_arquivos():
    Pasta_para_Organizar.mkdir(parents=True, exist_ok=True)

    extensoes = {
        "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp"],
        "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".odt"],
        "Videos": [".mp4", ".avi", ".mov", ".mkv", ".wmv"],
        "Musicas": [".mp3", ".wav", ".flac", ".ogg"],
        "Arquivos_Comprimidos": [".zip", ".rar", ".tar", ".gz", ".tar.gz", ".7z"],
        "Outros": []
    }

    arquivos_encontrados = 0

    for arquivo in Pasta_para_Organizar.iterdir():
        if not arquivo.is_file():
            continue

        nome_lower = arquivo.name.lower()
        extensao = arquivo.suffix.lower()

        if nome_lower.endswith(".tar.gz"):
            extensao = ".tar.gz"
        elif nome_lower.endswith(".tar"):
            extensao = ".tar"
        elif nome_lower.endswith(".7z"):
            extensao = ".7z"

        pasta_destino = None

        for categoria, extensoes_categoria in extensoes.items():
            if extensao in extensoes_categoria:
                pasta_destino = Pasta_para_Organizar / categoria
                break

        if pasta_destino is None:
            pasta_destino = Pasta_para_Organizar / "Outros"

        pasta_destino.mkdir(exist_ok=True)

        destino = pasta_destino / arquivo.name

        if arquivo != destino:
            try:
                shutil.move(str(arquivo), str(destino))
                arquivos_encontrados += 1
            except Exception as e:
                print(f"Não foi possível mover: {arquivo.name} -> {e}")

    print(f"Organização concluída. {arquivos_encontrados} arquivo(s) movido(s).")


organizar_arquivos()