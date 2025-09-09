# 📝 HTML to PDF Generator

This is a **mini Python project** that converts an **HTML template** into a **PDF document** using **Jinja2** and **pdfkit** (which internally uses `wkhtmltopdf`).  

---

## 🚀 How It Works

1. **Jinja2** loads the `pvform.html` template.  
2. The template is filled with **dynamic data** from Python (like name, address, family details, etc.).  
3. A **preview.html** file is created to check the output in a browser.  
4. **pdfkit** takes the HTML file and converts it into a **PDF document**.  

---

## 📂 Project Structure
```
form/
│── pvform.py # Main Python script
│── pvform.html # HTML template
│── requirements.txt # Project dependencies
│── README.md # Documentation
│── Police_Verification_Form_pdf.pdf # output pdf
```


▶️ Usage

1. Clone the repository:
 ```
git clone https://github.com/your-username/html-to-pdf-generator.git
cd html-to-pdf-generator
```


2. Edit pvform.py to update your data dictionary.

3. Run the script:
```
python pvform.py
```

4.Output:

A preview file → preview.html

Final PDF → Police_Verification_Form_pdf.pdf

