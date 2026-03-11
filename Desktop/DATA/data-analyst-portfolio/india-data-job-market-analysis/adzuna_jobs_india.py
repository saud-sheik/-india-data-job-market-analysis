import requests
import pandas as pd

APP_ID = "b7aafa32"
APP_KEY = "83c907422990b5645a5a70eacf10dd15"

url = f"https://api.adzuna.com/v1/api/jobs/in/search/1?app_id={APP_ID}&app_key={APP_KEY}&results_per_page=50&what=data+analyst"

response = requests.get(url)

data = response.json()

jobs = data["results"]

job_data = []

for job in jobs:

    title = job["title"]

    company = job["company"]["display_name"]

    location = job["location"]["display_name"]

    description = job["description"]

    salary_min = job.get("salary_min", "N/A")

    salary_max = job.get("salary_max", "N/A")

    job_data.append({
        "Job Title": title,
        "Company": company,
        "Location": location,
        "Description": description,
        "Salary Min": salary_min,
        "Salary Max": salary_max
    })

df = pd.DataFrame(job_data)

df.to_csv("india_data_jobs_api.csv", index=False)

print("Jobs collected successfully!")
print(df.head())
print(f"\nTotal jobs collected: {len(df)}")