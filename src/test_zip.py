import zipfile

path = r"data\job_description.docx"

print("Is ZIP:", zipfile.is_zipfile(path))

with zipfile.ZipFile(path, 'r') as z:
    print("\nFirst 10 files inside DOCX:")
    for name in z.namelist()[:10]:
        print(name)