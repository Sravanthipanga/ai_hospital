# 🏥 AI-Powered Clinic Management System (CMS)

A comprehensive, full-stack web application designed to digitize hospital operations. Built with **Django** and **Bootstrap**, it features role-based access for Admins and Doctors, appointment scheduling, billing, and an **AI-powered Heart Disease Risk Predictor**.

---

## 🚀 Features

### **1. Administrative Panel**
* **Dashboard:** Real-time counters for Doctors, Patients, Appointments, and Income with interactive charts.
* **Staff Management:** Add/Edit Doctors and manage hospital departments.
* **Financial Reports:** Track income and generate date-wise billing reports.
* **Billing System:** Auto-calculate totals and generate printable invoices.

### **2. Doctor's Workspace**
* **Secure Login:** Separate portal for doctors.
* **My Appointments:** View daily schedules and patient details.
* **Patient History:** Access past medical records and lab reports.
* **Digital Prescriptions:** Write and print prescriptions (Rx) instantly.
* **AI Risk Predictor:** Enter patient vitals to estimate heart failure risk using Machine Learning.

### **3. Patient & General**
* **Appointment Booking:** Easy scheduling with email confirmation.
* **Search:** Quickly find patients by name or phone number.
* **Responsive UI:** Fully functional on mobile and desktop devices.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.10+, Django 5.0
* **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
* **Database:** SQLite (Default) / PostgreSQL (Compatible)
* **Machine Learning:** Scikit-Learn, Pandas, Joblib (Logistic Regression)
* **Visualization:** Chart.js (for Dashboard analytics)

---

## ⚙️ Installation Guide

Follow these steps to set up the project locally.

### **Prerequisites**
* Python installed (v3.8 or higher)
* Git installed

### **How To Run Project**

py -m pip install -r requirements.txt

py manage.py makemigrations

py manage.py migrate

py manage.py createsuperuser

py manage.py runserver

access website in browser using - http://127.0.0.1:8000/


## ⚙️ Email Setup
Go to your [Google Account Security Page.](https://myaccount.google.com/security?pli=1&nlr=1)

Scroll to "How you sign in to Google".

2-Step Verification MUST be turned ON. If it is off, turn it on now.

Once 2FA is on, search for "App passwords" in the search bar at the top of the settings page (or look for it under the 2-Step Verification section).

Generate a new password:

App: Select "Mail".

Device: Select "Other (Custom name)" -> Name it "ClinicProject".

Click Generate.

Copy the 16-character code (e.g., abcd efgh ijkl mnop). This is your "EMAIL_HOST_PASSWORD".


