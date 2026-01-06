import csv
import random

random.seed(42)

OUTPUT_FILE = "education_job_dataset.csv"
TOTAL_ROWS = 2000

job_roles = {
    "Software Engineer": {
        "degrees": ["B.Tech", "B.E", "MCA"],
        "specializations": ["Computer Science", "Information Technology"],
        "skills": ["Java", "Python", "Data Structures", "Algorithms", "OOP", "Git"],
        "certs": ["NPTEL Java Programming", "Coursera Software Engineering", "None"]
    },
    "Data Scientist": {
        "degrees": ["B.Tech", "B.Sc", "M.Tech", "MCA"],
        "specializations": ["Data Science", "Artificial Intelligence"],
        "skills": ["Python", "Pandas", "NumPy", "Statistics", "Machine Learning"],
        "certs": ["Google Data Analytics", "Coursera Machine Learning", "None"]
    },
    "Data Analyst": {
        "degrees": ["B.Tech", "B.Sc", "B.Com", "BBA", "MBA"],
        "specializations": ["Data Science", "Business Analytics", "Finance"],
        "skills": ["Excel", "SQL", "Power BI", "Python", "Visualization"],
        "certs": ["Google Data Analytics", "None"]
    },
    "Machine Learning Engineer": {
        "degrees": ["B.Tech", "M.Tech", "MCA"],
        "specializations": ["Artificial Intelligence", "Data Science"],
        "skills": ["Python", "Scikit-learn", "TensorFlow", "ML Pipelines"],
        "certs": ["Coursera Machine Learning", "None"]
    },
    "AI Engineer": {
        "degrees": ["B.Tech", "M.Tech", "MCA"],
        "specializations": ["Artificial Intelligence"],
        "skills": ["Python", "Deep Learning", "Neural Networks", "TensorFlow"],
        "certs": ["Coursera Machine Learning", "None"]
    },
    "Backend Developer": {
        "degrees": ["B.Tech", "B.E", "MCA"],
        "specializations": ["Computer Science", "Information Technology"],
        "skills": ["Java", "Spring Boot", "REST APIs", "SQL"],
        "certs": ["None"]
    },
    "Frontend Developer": {
        "degrees": ["B.Tech", "B.E"],
        "specializations": ["Computer Science", "Information Technology"],
        "skills": ["React", "JavaScript", "HTML", "CSS"],
        "certs": ["None"]
    },
    "Full Stack Developer": {
        "degrees": ["B.Tech", "B.E", "MCA"],
        "specializations": ["Computer Science", "Information Technology"],
        "skills": ["React", "Node.js", "Java", "SQL"],
        "certs": ["None"]
    },
    "DevOps Engineer": {
        "degrees": ["B.Tech", "M.Tech"],
        "specializations": ["Cloud Computing"],
        "skills": ["AWS", "Docker", "CI/CD", "Linux"],
        "certs": ["AWS Certified Cloud Practitioner", "None"]
    },
    "Cloud Engineer": {
        "degrees": ["B.Tech", "M.Tech"],
        "specializations": ["Cloud Computing"],
        "skills": ["AWS", "Azure", "Cloud Architecture"],
        "certs": ["AWS Certified Cloud Practitioner", "Microsoft Azure Fundamentals"]
    },
    "Cyber Security Analyst": {
        "degrees": ["B.Tech", "M.Tech"],
        "specializations": ["Cyber Security"],
        "skills": ["Network Security", "SIEM", "Threat Analysis"],
        "certs": ["None"]
    },
    "Network Engineer": {
        "degrees": ["B.Tech", "B.E", "Diploma"],
        "specializations": ["Electronics", "Networking"],
        "skills": ["Routing", "Switching", "TCP/IP"],
        "certs": ["None"]
    },
    "Business Analyst": {
        "degrees": ["MBA", "BBA"],
        "specializations": ["Business Analytics"],
        "skills": ["Requirements Analysis", "Excel", "SQL"],
        "certs": ["None"]
    },
    "Financial Analyst": {
        "degrees": ["B.Com", "BBA", "MBA"],
        "specializations": ["Finance", "Accounting"],
        "skills": ["Financial Modeling", "Excel", "Analysis"],
        "certs": ["None"]
    },
    "Accountant": {
        "degrees": ["B.Com", "BBA", "MBA"],
        "specializations": ["Accounting"],
        "skills": ["Accounting", "GST", "Excel"],
        "certs": ["None"]
    },
    "Marketing Analyst": {
        "degrees": ["BBA", "MBA"],
        "specializations": ["Marketing"],
        "skills": ["Market Research", "Excel", "Analytics"],
        "certs": ["None"]
    },
    "HR Executive": {
        "degrees": ["BBA", "MBA"],
        "specializations": ["Human Resources"],
        "skills": ["Recruitment", "HR Operations"],
        "certs": ["None"]
    },
    "Operations Manager": {
        "degrees": ["BBA", "MBA"],
        "specializations": ["Operations"],
        "skills": ["Process Optimization", "Operations Planning"],
        "certs": ["None"]
    },
    "Product Manager": {
        "degrees": ["MBA", "B.Tech"],
        "specializations": ["Product Management", "Computer Science"],
        "skills": ["Product Strategy", "Roadmap Planning"],
        "certs": ["None"]
    },
    "Quality Assurance Engineer": {
        "degrees": ["B.Tech", "B.E", "MCA"],
        "specializations": ["Computer Science", "Information Technology"],
        "skills": ["Software Testing", "Automation Testing", "Selenium"],
        "certs": ["None"]
    }
}

rows_per_role = TOTAL_ROWS // len(job_roles)
dataset = []

for role, cfg in job_roles.items():
    for _ in range(rows_per_role):
        degree = random.choice(cfg["degrees"])
        specialization = random.choice(cfg["specializations"])
        cgpa = round(random.uniform(6.0, 9.6), 1)
        skills = ",".join(random.sample(cfg["skills"], min(3, len(cfg["skills"]))))
        cert = random.choice(cfg["certs"])
        dataset.append([
            degree,
            specialization,
            cgpa,
            skills,
            cert,
            role
        ])

# Ensure exactly 2000 rows
dataset = dataset[:TOTAL_ROWS]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "degree",
        "specialization",
        "cgpa",
        "skills",
        "certifications",
        "job_role"
    ])
    writer.writerows(dataset)

print(f"✅ Dataset generated successfully: {OUTPUT_FILE}")
print(f"📊 Total rows: {len(dataset)}")
