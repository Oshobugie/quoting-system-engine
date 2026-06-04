# Relational Quoting & Cost Variance Engine 🏗️

**A full-stack application that dynamically calculates real-time profit margins and cost variances for engineering projects.**

### 🏗️ The Problem
Contractors and engineering firms lose thousands of dollars because they track materials in flat spreadsheets. If a supplier raises the price of copper wire, the estimator has to manually update every single past, present, and future quote to see if they are still making a profit.

### 🚀 The Solution
I architected a relational database system to eliminate manual data entry. By separating the master materials catalog from the active project pipeline, price updates cascade automatically. I wrote a custom SQL View that acts as the business logic engine, instantly calculating the variance between "Quoted Material Cost" and "Actual Material Cost" in real-time. The Python frontend simply listens to this view and visualizes the profit/loss instantly.

### ⚙️ Tech Stack
* **Frontend UI:** Streamlit (Python)
* **Backend Database:** Supabase (PostgreSQL)
* **Data Logic:** Custom SQL Views & Relational JOINs

### 📸 System Architecture & Demo

**The Live Cost Variance Dashboard**
*(The UI instantly reflecting the SQL engine's math after an engineer inputs actual material usage).*
![Streamlit Dashboard](assets/dashboard.png)

### 🛠️ How to run locally
1. Clone the repository.
2. Install the requirements: `pip install -r requirements.txt`
3. Set up a Supabase project and run the provided `schema.sql` in your SQL Editor to build the backend logic.
4. Add your Supabase keys to your environment variables (see `.env.example`).
5. Run the dashboard: `streamlit run app.py`