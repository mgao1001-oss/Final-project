# AI Refund Policy Checker

## 1. Context, User, and Problem

The user of this tool is an e-commerce customer service agent who needs to review refund requests from customers. In many online stores, refund policies contain multiple conditions, including purchase date limits, item condition requirements, proof of purchase, and special restrictions such as final sale items.

The workflow I am improving is the refund review process. Normally, a customer service agent must manually read the customer request, search through the refund policy, decide whether the request is eligible, and draft a response email. This process can be repetitive, time-consuming, and inconsistent across different employees.

This problem matters because refund decisions affect customer satisfaction, operational efficiency, and business cost. A faster and more consistent workflow can improve customer support quality while reducing manual effort.

---

## 2. Solution and Design

I built a small GenAI-powered Streamlit application called AI Refund Policy Checker.

The user pastes:
- a store refund policy
- a customer refund request

The application uses the OpenAI API to analyze the request and generate a structured response.

The output includes:
- Refund decision
- Main reason
- Policy evidence
- Missing information
- Risk level
- Customer reply draft

I chose this design because refund review requires natural language understanding and reasoning. A simple keyword search system may identify words like “refund” or “damaged,” but it may fail to correctly interpret multiple policy conditions together.

The app uses:
- Python
- Streamlit
- OpenAI API

---

## 3. Evaluation and Results

I tested the tool using five synthetic refund request cases.

The test cases included:
1. Eligible refund within 30 days
2. Refund request after 30 days
3. Damaged item with missing evidence
4. Final sale item
5. Wrong item shipped

### Baseline Comparison

I compared the AI workflow against:
- manual policy checking
- simple keyword-based checking

| Method | Strengths | Weaknesses |
|---|---|---|
| Manual Review | Accurate | Slow and repetitive |
| Keyword Search | Fast | Cannot understand context well |
| AI Refund Checker | Fast and provides explanations | Still requires human review for unclear cases |

### Results

The tool performed well on clear refund cases and was able to explain its reasoning using the refund policy. It was especially effective when multiple policy conditions needed to be interpreted together.

However, the system struggled when important customer information was missing, such as:
- missing receipt
- missing purchase date
- missing photo evidence

In these situations, a human customer service agent should review the case before a final decision is sent to the customer.

---

## 4. Artifact Snapshot

The repository includes:
- `app.py` — Streamlit application
- `sample_policy.txt` — sample refund policy
- `sample_cases.csv` — evaluation test cases
- `sample_output.md` — example AI output
- `screenshots/` — screenshots of the application

---

## 5. Setup and Usage Instructions

### Install dependencies

```bash
pip install -r requirements.txt
````

### Set OpenAI API key


### Run the application

```bash
python -m streamlit run app.py
```

### Usage

1. Paste the refund policy into the first text box.
2. Paste the customer refund request into the second text box.
3. Click “Check Refund Eligibility.”
4. Review the generated refund decision and customer reply draft.

---

## 6. Future Improvements

Possible future improvements include:

* PDF policy upload support
* Multiple policy database support
* Automatic order field extraction
* Confidence scoring
* Human approval workflow integration

The current version focuses on a narrow business workflow rather than a large-scale production system.

```
```
