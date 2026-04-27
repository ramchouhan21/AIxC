# Real Estate Advisor - Input Guide

To get an accurate and strict legal evaluation from the AI Real Estate Legal Advisor, you need to provide specific details about the property. 

Here is a breakdown of the inputs you should provide in the app, along with an explanation of *why* each is important:

## 1. Property Details

### **Property Name / Project Name**
- **What it is:** The official name of the building, complex, or layout (e.g., "Prestige Lakeside Habitat" or "Plot 42, Green Valley").
- **Why it's needed:** Helps identify the specific project and allows you to track evaluations if you are comparing multiple properties.

### **State**
- **What it is:** The Indian state where the property is located (e.g., Maharashtra, Karnataka).
- **Why it's needed:** RERA rules, property registration charges, and local municipal laws vary from state to state. 

### **Builder / Developer Name**
- **What it is:** The name of the company or individual constructing or selling the property.
- **Why it's needed:** Crucial for identifying the promoter. A builder's track record and legal standing dictate the risk level of the project.

### **RERA Registration Number**
- **What it is:** The unique ID provided by the Real Estate Regulatory Authority to the project (e.g., `PRM/KA/RERA/1251/446/PR/...`).
- **Why it's needed:** This is the **most critical** input for under-construction properties. If a project is not RERA registered, it is illegal to advertise or sell, and the risk level is automatically HIGH.

---

## 2. Property Status

### **Project Status**
- **What it is:** The current state of the property. Options include:
  - `Under Construction`: The building is still being built.
  - `Ready to Move`: Construction is 100% complete.
  - `Plot`: Empty land intended for construction.
- **Why it's needed:** The legal documents required change drastically based on this status. For example, an Occupancy Certificate (OC) is mandatory for a "Ready to Move" flat, but impossible to have for an "Under Construction" one.

---

## 3. Available Documents (Checklist)

You must check these boxes in the app *only* if the builder or seller has actually provided or shown you these documents.

### **Title Deed**
- **What it is:** The core document proving ownership of the land/property.
- **Why it's needed:** Without a clear title deed, you might be buying a property from someone who doesn't legally own it. Checking this is mandatory for *all* property types.

### **Encumbrance Certificate (EC)**
- **What it is:** A certificate proving the property is free from legal dues, mortgages, or pending loans.
- **Why it's needed:** If you buy a property without checking the EC, you might inherit the previous owner's unpaid bank loans or legal disputes.

### **Approved Building Plan**
- **What it is:** The architectural blueprint approved by the local municipal authority (e.g., BBMP, BMC, DDA).
- **Why it's needed:** Builders sometimes construct extra floors illegally. If the building deviates from the approved plan, it runs the risk of being demolished by authorities.

### **Occupancy Certificate (OC)**
- **What it is:** A certificate issued by the municipality after construction is finished, proving the building is safe and built legally.
- **Why it's needed:** It is technically illegal to move into a building without an OC. It is essential for "Ready to Move" properties. Without it, you may face issues getting permanent electricity or water connections.

---

### **How to Use This Data in the App**
1. Gather the above information from your builder, broker, or seller.
2. Open the Streamlit app by running `streamlit run app.py`.
3. Enter the data into the fields on the left sidebar.
4. Click **Evaluate Property Risk**.
5. The AI will cross-reference your inputs with its RAG knowledge base of Indian property laws and tell you exactly what is missing, assigning a risk score and giving a final verdict.
