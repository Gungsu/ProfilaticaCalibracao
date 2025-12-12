import pyinstaller_versionfile

pyinstaller_versionfile.create_versionfile(
    output_file="versionfile.txt",
    version="0.0.0.2",
    company_name="MRD Engenharia",
    file_description="Software para calibracao de equipamentos",
    internal_name="ManutProfilatica",
    legal_copyright="MRD Engenharia. All rights reserved.",
    original_filename="ManutProfilatica.exe",
    product_name="ManutProfilatica",
    translations=[0, 1200]
)