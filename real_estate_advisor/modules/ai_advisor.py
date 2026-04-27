import os
from groq import Groq
from config import GROQ_API_KEY
from modules.rag_engine import retrieve_context

def get_legal_advice(property_data):
    if not GROQ_API_KEY:
        return "Error: Groq API key not configured. Please add GROQ_API_KEY to your .env file."
        
    client = Groq(api_key=GROQ_API_KEY)
    
    with open("prompts/master_prompt.txt", "r") as f:
        system_prompt = f.read()
        
    # Build a query for RAG based on the inputs
    search_query = f"Real estate laws and RERA guidelines for {property_data['status']} property. RERA registered: {'Yes' if property_data['rera_number'] else 'No'}."
    
    # Retrieve relevant context from our local knowledge base
    rag_context = retrieve_context(search_query, k=3)
        
    user_prompt = f"""
    Evaluate the following property data:
    
    Property Name: {property_data['property_name']}
    State: {property_data['state']}
    Builder Name: {property_data['builder_name']}
    RERA Number: {property_data['rera_number']}
    Project Status: {property_data['status']}
    
    Documents Available:
    - Title Deed: {property_data['documents']['title_deed']}
    - Encumbrance Certificate: {property_data['documents']['encumbrance_certificate']}
    - Approved Building Plan: {property_data['documents']['approved_plan']}
    - Occupancy Certificate (OC): {property_data['documents']['occupancy_certificate']}
    
    Relevant Legal Context (Retrieved via RAG):
    - {rag_context}
    """
    
    try:
        response = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.1,
            max_tokens=1500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred: {str(e)}"
