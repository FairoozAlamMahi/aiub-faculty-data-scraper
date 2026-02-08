import requests
import os
import pandas as pd

# real API url
url = "https://www.aiub.edu/Files/Uploads/public-employee-profiles/employeeProfiles.json?v=1.0.13"

headers = {
    "User-Agent": "Mozilla/5.0"
}

os.makedirs("images/professors", exist_ok=True)

print("Downloading data...")
response = requests.get(url, headers=headers)

print("Status:", response.status_code)

data = response.json()

# ✅ THE FIX IS HERE
profiles = data["EmployeeProfileLightList"]

rows = []
id_counter = 1

for prof in profiles:
    try:
        name = prof["CvPersonal"]["Name"]
        faculty = prof["Faculty"]
        position = prof["Position"]
        department = prof["HrDepartment"]
        image_path = prof["PersonalOtherInfo"]["SecondProfilePhoto"]

        image_url = "https://www.aiub.edu" + image_path

        img = requests.get(image_url, headers=headers)

        if img.status_code == 200:
            with open(f"images/professors/{id_counter}.jpg", "wb") as f:
                f.write(img.content)
        else:
            print(f"No image for {name}")

        rows.append([
            id_counter,
            name,
            position,
            faculty,
            department,
            f"{id_counter}.jpg"
        ])

        print(f"Saved {id_counter} - {name}")
        id_counter += 1

    except Exception as e:
        print("Skipped:", e)


df = pd.DataFrame(rows, columns=[
    "id",
    "name",
    "position",
    "faculty",
    "department",
    "image"
])

df.to_csv("professors.csv", index=False)

print("\nDONE - Everything saved.")
