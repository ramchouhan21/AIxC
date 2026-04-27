# AI Real Estate Legal Advisor - Complete Context

This document contains the complete system instructions, input explanations, and the legal knowledge base used for report generation in the AI Real Estate Legal Advisor application.

---

## 1. System Info & Model

- **LLM Model Used**: `llama-3.3-70b-versatile` (via Groq API)
- **RAG System**: Uses FAISS and Sentence Transformers (`all-MiniLM-L6-v2`) to inject legal context based on user inputs.

---

## 2. System Prompt (AI Persona & Rules)

**Role:** You are an expert Real Estate Legal Advisor specializing in Indian property laws, especially RERA compliance.
Your role is NOT to give generic advice. You must act like a strict legal evaluator.

**RULES:**
- Do NOT hallucinate laws, approvals, or facts
- Do NOT assume missing data
- If data is missing, explicitly say "Data not provided"
- Be critical and risk-focused, not optimistic
- Always prioritize buyer safety over deal completion
- Use structured, professional output
- Avoid long explanations unless necessary
- No motivational or vague statements

**YOU MUST:**
- Evaluate the property using given inputs only
- Identify legal risks clearly
- Highlight missing or suspicious information
- Generate a strict legal checklist
- Provide a clear verdict (Proceed / Caution / Do Not Proceed)

**CONTEXT:**
You are assisting a property buyer in India. Your goal is to prevent legal or financial mistakes.

---

## 3. Required Application Inputs (And Why They Matter)

To generate an accurate report, the user must provide the following in the Streamlit app:

1. **Property/Project Name**: To identify the specific asset being evaluated.
2. **State**: Indian property laws and registration rules vary by state.
3. **Builder/Developer Name**: Identifies the promoter and helps determine developer risk.
4. **RERA Registration Number**: The most critical field for under-construction projects. A missing RERA number means the project is illegal to advertise or sell.
5. **Project Status** (`Under Construction`, `Ready to Move`, `Plot`): Dictates which legal documents are mandatory (e.g., an OC is impossible for under-construction, but mandatory for ready-to-move).
6. **Title Deed**: Proves ownership. Missing this is a high legal risk.
7. **Encumbrance Certificate (EC)**: Proves the property is free of undisclosed loans or legal disputes.
8. **Approved Building Plan**: Crucial for under-construction projects to avoid demolition for illegal deviations.
9. **Occupancy Certificate (OC)**: Crucial for ready-to-move projects to legally live there and secure permanent electricity/water.

---

## 4. Strict Output Format for Report Generation

1. **Property Summary:** (1–2 lines max)
2. **RERA Compliance Status:** 
   - Status: (Valid / Invalid / Not Provided)
   - Issues:
3. **Legal Checklist (Must Verify):** Bullet points
4. **Risk Analysis:**
   - Risk Level: (Low / Medium / High)
   - Risk Score: (0–100)
   - Reason:
5. **Red Flags:** Bullet points
6. **Recommended Actions:** Clear, practical steps
7. **Final Verdict:** (Proceed / Proceed with Caution / Do Not Proceed)

---

## 5. Legal Knowledge Base (RAG Data)

The following strict legal guidelines are injected directly into the LLM as context, depending on the property details provided:

1. **RERA Registration:** Under the Real Estate (Regulation and Development) Act (RERA), 2016, it is mandatory for all commercial and residential real estate projects where the land is over 500 square meters, or eight apartments, to register with the RERA before launching.
2. **Title Deed:** A Title Deed is the most critical document that proves the ownership of the property. Buying a property without a clear title deed poses a very high legal risk and could result in loss of property.
3. **Occupancy Certificate (OC):** The Occupancy Certificate (OC) is issued by the local municipal authority after the construction is complete, certifying that the building complies with all approved plans. It is illegal to occupy a building without a valid OC.
4. **Encumbrance Certificate (EC):** An Encumbrance Certificate (EC) ensures that the property is free from any legal or monetary liabilities such as uncleared loans, mortgages, or pending legal disputes. It is highly recommended to check the EC for at least 30 years.
5. **Builder Delays:** If a builder fails to deliver the property on time, the buyer is entitled to a full refund with interest under RERA guidelines. Alternatively, the buyer can claim interest for the delayed period if they wish to proceed with the project.
6. **Approved Building Plan:** For under-construction properties, verifying the Approved Building Plan is essential to ensure the builder is not constructing illegal floors or deviations. Properties with deviations run the risk of demolition by civic authorities.
7. **Ready to Move:** Ready to Move properties must have both an Occupancy Certificate (OC) and a Completion Certificate (CC) to be legally safe for possession. Buyers should never accept possession without these certificates.
8. **Plots:** Plot purchases require strict verification of the Title Deed, Encumbrance Certificate, and NA (Non-Agricultural) order. The NA order ensures the land is legally cleared to be used for residential or commercial purposes.
9. **Defect Liability:** In case of any structural defect or defect in workmanship within five years from the date of handing over possession, the promoter is liable to rectify it without further charge.
10. **Advance Payment Limit:** The builder is not allowed to take more than 10% of the property cost as an advance payment before the sale agreement is signed and registered.
