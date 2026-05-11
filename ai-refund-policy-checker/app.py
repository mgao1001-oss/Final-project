import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Refund Policy Checker", page_icon="🛒")

st.title("AI Refund Policy Checker")
st.write(
    "This tool helps e-commerce customer service agents check refund requests "
    "against a store refund policy."
)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.warning("Please set your OPENAI_API_KEY environment variable before running the app.")
else:
    client = OpenAI(api_key=api_key)

    refund_policy = st.text_area(
        "Paste the store refund policy here:",
        height=220,
        placeholder="Example: Customers may request a refund within 30 days..."
    )

    customer_request = st.text_area(
        "Paste the customer refund request here:",
        height=180,
        placeholder="Example: I bought this jacket 20 days ago, but it arrived damaged..."
    )

    if st.button("Check Refund Eligibility"):
        if not refund_policy.strip() or not customer_request.strip():
            st.error("Please provide both the refund policy and the customer request.")
        else:
            prompt = f"""
You are an assistant for an e-commerce customer service team.

Your task is to review a customer's refund request using the store refund policy.

Store Refund Policy:
{refund_policy}

Customer Request:
{customer_request}

Return the answer in this exact structure:

1. Refund Decision:
Choose one: Eligible / Not Eligible / Needs More Information

2. Main Reason:
Explain the decision in 2-3 sentences.

3. Policy Evidence:
Quote or summarize the relevant policy rule.

4. Missing Information:
List any missing details needed to make a final decision. If none, write "None."

5. Risk Level:
Choose one: Low / Medium / High

6. Customer Reply Draft:
Write a short, professional email response to the customer.
"""

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a careful and professional customer service assistant."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.2
            )

            result = response.choices[0].message.content

            st.subheader("Refund Policy Check Result")
            st.write(result)