from jd_parser import extract_jd_text

jd_text = extract_jd_text(
    "data/job_description.txt"
)

print(jd_text[:1000])