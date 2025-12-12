from cx_Freeze import setup, Executable

# Lista de arquivos e pastas a serem incluídos
includes = ["serial.tools.list_ports", "time", "threading"]
packages = ["customtkinter", "PIL", "serial"]

# Script principal
base = None
executables = [Executable("softwareInterface.py", base=base)]

# Configuração do setup
setup(
    name="Calibração Profilática",
    version="1.0",
    description="Software para calibrar o compact",
    options={
        "build_exe": {
            "includes": includes,
            "include_files": [],
            "packages": packages,
            "excludes": [],  # Adicione pacotes que precisam ser explicitamente excluídos
        }
    },
    executables=executables,
)