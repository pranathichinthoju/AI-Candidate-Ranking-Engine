path = r"data\job_description.docx"

with open(path, "rb") as f:
    data = f.read(100)

print(data)