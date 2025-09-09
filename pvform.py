import pdfkit
from jinja2 import Environment, FileSystemLoader

# --- 1. Setup Jinja2 environment ---
env = Environment(loader=FileSystemLoader('.'))  # Assuming template is in the same folder
template = env.get_template('pvform.html')  # Use corrected HTML template file

# --- 2. Data for rendering ---
data = {
    "full_address": "PG Pinti, Bangalore, Karnataka, India, 560083",
    "residing_since": "24-Jul-2025",
    "landlord": "Mr. Sharma, #12 MG Road",
    "police_station": "MG Road Police Station",
    "police_post": "Central Post",
    "mobile": "7892857456",
    "local_references": [
        "1. Rashi Yadav, Bangalore, 9876543216",
        "2. Ajay Kumar, Bangalore, 8765432109"
    ],
    "employment": "teacher",
    "place_of_work": "government employee",
    "name_of_employment": "teacher",
    "address": "Bangalore",
    "particulars": "N/A",
    "family": [
        {"name": "Ramesh", "age": 45, "gender": "Male", "relation": "Father", "occupation": "Teacher", "mobile": "9876543210"},
        {"name": "Sita", "age": 40, "gender": "Female", "relation": "Mother", "occupation": "Homemaker", "mobile": "8765432109"},
        {"name": "Anil", "age": 50, "gender": "Male", "relation": "Uncle", "occupation": "Engineer", "mobile": "9876501234"},
        {"name": "Geeta", "age": 48, "gender": "Female", "relation": "Aunt", "occupation": "Teacher", "mobile": "9876512345"},
        {"name": "Kiran", "age": 20, "gender": "Female", "relation": "Sister", "occupation": "Student", "mobile": "9876523456"}

    ]
}

# --- 3. Render HTML ---
html_out = template.render(data)

# --- 4. Save preview HTML ---
preview_file = "preview.html"
with open(preview_file, "w", encoding="utf-8") as f:
    f.write(html_out)

# --- 5. Configure wkhtmltopdf ---
# Make sure this path is correct on your machine
path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

# --- 6. Generate PDF ---
pdf_file = "Police_Verification_Form_pdf.pdf"
pdfkit.from_file(preview_file, pdf_file, configuration=config)

print(f"✅ PDF generated successfully: {pdf_file}")

