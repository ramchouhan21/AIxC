# AI Real Estate Legal Advisor (India) 🏛️

An AI-powered application designed to act as a strict legal evaluator for property buyers in India. It focuses heavily on RERA (Real Estate Regulatory Authority) compliance and minimizes financial and legal risks before property purchases. 

This application uses the Groq API and a Streamlit frontend to evaluate properties based on provided details and strictly output risk-focused legal evaluations.

## 🚀 Features

- **Strict Legal Evaluation**: Prioritizes buyer safety over deal completion. Does not give optimistic or generic advice.
- **Risk Analysis & Scoring**: Calculates risk levels based on missing documents, builder status, and RERA registration.
- **Dynamic Checklists**: Generates action-item checklists based on whether the property is Under Construction, Ready to Move, or a Plot.
- **RERA Compliance Focus**: Specifically tailored to identify compliance issues with Indian real estate regulations.
- **No Hallucinations**: Built with strict prompting to state "Data not provided" rather than guessing missing facts.

## 📂 Project Structure

```text
real_estate_advisor/
│
├── app.py                     # Main Streamlit app containing the UI
├── config.py                  # Configuration and environment variables
│
├── modules/
│   ├── user_input.py          # Sidebar form for collecting property/document details
│   ├── rera_checker.py        # Logic for checking RERA status
│   ├── checklist_engine.py    # Logic to load checklist items based on property status
│   ├── risk_analyzer.py       # Basic logic to calculate risk score
│   └── ai_advisor.py          # Groq LLM integration to generate the legal report
│
├── prompts/
│   ├── master_prompt.txt      # The strict AI prompt driving the LLM behavior
│   ├── checklist_prompt.txt   # Prompts for checklist generation
│   └── risk_prompt.txt        # Prompts for risk analysis
│
├── data/
│   ├── rera_rules.json        # State-wise RERA rules
│   └── checklist_items.json   # Legal checklist items per property status
│
├── utils/
│   ├── formatter.py           # Output formatting utilities
│   └── validators.py          # Input validation utilities
│
└── requirements.txt           # Python dependencies
```

## 🛠️ Installation

1. **Navigate to the directory:**
   Ensure you are in the `real_estate_advisor` project folder.
   ```bash
   cd path/to/real_estate_advisor
   ```

2. **Set up a Virtual Environment (Recommended):**
   Create a virtual environment to manage dependencies.
   ```bash
   python -m venv venv
   ```
   Activate the virtual environment:
   - On **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - On **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

3. **Install the required dependencies:**
   Make sure you have Python installed and the virtual environment is activated. Then run:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the Environment:**
   Create a `.env` file in the root of `real_estate_advisor` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```
   *You can obtain an API key by signing up at [Groq Cloud](https://console.groq.com).*

## 💻 Usage

To run the Streamlit application:

```bash
streamlit run app.py
```

1. Open your browser to the local URL provided by Streamlit (usually `http://localhost:8501`).
2. Use the left sidebar to input **Property Details**, **Property Status**, and **Available Documents**.
3. Click on the **Evaluate Property Risk** button.
4. Review the strict, AI-generated evaluation report, which includes a clear verdict on whether to proceed, proceed with caution, or abandon the deal.
