"""
GST Assistance Chatbot with Gradio Interface
Supports Q&A, document analysis, and GST calculations
"""

import os
import json
import gradio as gr
from dotenv import load_dotenv
import google.generativeai as genai


import pdfplumber
import pandas as pd
from io import BytesIO
from gst_utils import (
    calculate_gst, calculate_gst_inclusive, calculate_hsn_tax,
    calculate_invoice_gst, get_gst_info
)

# Load environment variables
load_dotenv()
API_KEY = os.getenv("Gemini_API_KEY")

if not API_KEY:
    raise ValueError("Gemini_API_KEY not found in .env file")

# Initialize Gemini client
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# Conversation history for context
conversation_history = []

# GST system prompt
SYSTEM_PROMPT = """You are an expert GST (Goods and Services Tax) assistant for India. 
Your role is to:
1. Answer questions about India's GST system, rules, and regulations
2. Help with GST calculations and tax planning
3. Assist with understanding tax slabs, exemptions, and compliance
4. Provide guidance on filing GST returns and invoicing
5. Explain HSN codes and their tax implications
6. Help with input tax credit (ITC) and refund procedures

Be accurate, provide clear explanations, and always mention if you're providing general guidance.
Always recommend consulting official GST portal (gst.gov.in) or a CA for complex cases."""


def extract_text_from_pdf(pdf_file):
    """Extract text from uploaded PDF file"""
    try:
        pdf_bytes = pdf_file.read() if hasattr(pdf_file, 'read') else pdf_file
        pdf_buffer = BytesIO(pdf_bytes) if isinstance(pdf_bytes, bytes) else BytesIO(pdf_file.getbuffer())
        
        extracted_text = ""
        with pdfplumber.open(pdf_buffer) as pdf:
            for page in pdf.pages:
                extracted_text += page.extract_text() + "\n"
        
        return extracted_text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"


def extract_data_from_excel(excel_file):
    """Extract and process data from Excel file"""
    try:
        excel_bytes = excel_file.read() if hasattr(excel_file, 'read') else excel_file
        df = pd.read_excel(BytesIO(excel_bytes))
        return df.to_string()
    except Exception as e:
        return f"Error reading Excel: {str(e)}"


def process_document(uploaded_file):
    """Process uploaded document (PDF or Excel)"""
    if uploaded_file is None:
        return "Please upload a document"
    
    file_name = uploaded_file.name if hasattr(uploaded_file, 'name') else str(uploaded_file)
    
    if file_name.lower().endswith('.pdf'):
        return extract_text_from_pdf(uploaded_file)
    elif file_name.lower().endswith(('.xlsx', '.xls')):
        return extract_data_from_excel(uploaded_file)
    else:
        return "Unsupported file type. Please upload PDF or Excel files."


def chat_with_gst_bot(user_message, document_context=""):
    """Send message to Gemini and get GST assistance"""
    global conversation_history
    
    # Prepare message with document context if available
    full_message = user_message
    if document_context:
        full_message = f"Document Context:\n{document_context[:2000]}\n\nUser Question: {user_message}"
    
    # Add user message to history
    conversation_history.append({
        "role": "user",
        "content": full_message
    })
    
    try:
        # Call Gemini API with conversation history
        response = model.generate_content(full_message)

        assistant_message = response.text
        # response = client.chat.completions.create(
        #     model="gpt-3.5-turbo",
        #     messages=[
        #         {"role": "system", "content": SYSTEM_PROMPT},
        #         *conversation_history
        #     ],
        #     temperature=0.7,
        #     max_tokens=1000
        #)
        
        #assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    except Exception as e:
        error_msg = f"Error communicating with Gemini: {str(e)}"
        return error_msg


def calculate_gst_tool(amount, gst_rate):
    """Tool: Calculate GST on an amount"""
    result = calculate_gst(amount, gst_rate)
    return f"""
    **GST Calculation Results:**
    - Base Amount: ₹{result['base_amount']}
    - GST Rate: {result['gst_rate']}%
    - GST Amount: ₹{result['gst_amount']}
    - **Total Amount: ₹{result['total_amount']}**
    """


def calculate_gst_from_total_tool(total_amount, gst_rate):
    """Tool: Extract GST from total amount"""
    result = calculate_gst_inclusive(total_amount, gst_rate)
    return f"""
    **GST Extraction Results (from total):**
    - Total Amount (Incl. GST): ₹{result['total_amount']}
    - GST Rate: {result['gst_rate']}%
    - GST Amount: ₹{result['gst_amount']}
    - **Base Amount: ₹{result['base_amount']}**
    """


def hsn_tax_calculator_tool(product_type, price, quantity):
    """Tool: Calculate tax based on HSN code"""
    result = calculate_hsn_tax(product_type, price, quantity)
    return f"""
    **HSN-based Tax Calculation:**
    - Product Type: {result['product_type']}
    - Unit Price: ₹{result['unit_price']}
    - Quantity: {result['quantity']}
    - Total Price: ₹{result['base_amount']}
    - GST Rate: {result['gst_rate']}%
    - GST Amount: ₹{result['gst_amount']}
    - **Total with GST: ₹{result['total_amount']}**
    """


def gst_info_tool():
    """Tool: Get GST information"""
    info = get_gst_info()
    output = f"**India GST System Information:**\n"
    output += f"- System: {info['system']}\n"
    output += f"- Effective Date: {info['effective_date']}\n"
    output += f"- Standard Rates: {', '.join(map(str, info['standard_rates']))}%\n"
    output += f"- Turnover Threshold: {info['threshold']}\n\n"
    output += "**Common Tax Rates:**\n"
    for rate, items in info['common_rates'].items():
        output += f"- {rate}: {items}\n"
    return output


def clear_history():
    """Clear conversation history"""
    global conversation_history
    conversation_history = []
    return "Conversation history cleared!"


# Create Gradio interface
def create_gradio_interface():
    """Create and launch Gradio interface"""
    
    with gr.Blocks(title="GST Assistance Chatbot", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
        # 🇮🇳 GST Assistance Chatbot
        **Your AI-powered guide for India's Goods and Services Tax (GST)**
        
        Ask questions about GST, upload documents for analysis, or use calculation tools.
        """)
        
        with gr.Tabs():
            # Tab 1: Chat Interface
            with gr.Tab("💬 Chat & Questions"):
                with gr.Row():
                    with gr.Column(scale=1):
                        # Document upload
                        gr.Markdown("### 📄 Upload Documents (Optional)")
                        document_input = gr.File(
                            label="Upload PDF or Excel",
                            file_types=[".pdf", ".xlsx", ".xls"],
                            type="binary"
                        )
                        doc_preview = gr.Textbox(
                            label="Document Preview",
                            lines=4,
                            interactive=False
                        )
                        process_doc_btn = gr.Button("Process Document", variant="primary")
                    
                    with gr.Column(scale=2):
                        # Chat interface
                        gr.Markdown("### 💬 Ask Your GST Questions")
                        chatbot_output = gr.Textbox(
                            label="Chatbot Response",
                            lines=10,
                            interactive=False
                        )
                        user_input = gr.Textbox(
                            label="Your Question",
                            placeholder="Ask about GST rules, calculations, compliance...",
                            lines=3
                        )
                        
                        with gr.Row():
                            send_btn = gr.Button("Send Message", variant="primary")
                            clear_btn = gr.Button("Clear History")
                
                # Event handlers
                def process_and_chat(doc, question):
                    doc_text = ""
                    if doc is not None:
                        doc_text = process_document(doc)
                    response = chat_with_gst_bot(question, doc_text)
                    return response
                
                def show_doc_preview(doc):
                    if doc is None:
                        return ""
                    doc_text = process_document(doc)
                    return doc_text[:500] + "..." if len(doc_text) > 500 else doc_text
                
                process_doc_btn.click(show_doc_preview, inputs=[document_input], outputs=[doc_preview])
                send_btn.click(process_and_chat, inputs=[document_input, user_input], outputs=[chatbot_output])
                clear_btn.click(clear_history, outputs=[chatbot_output])
            
            # Tab 2: GST Calculations
            with gr.Tab("🧮 Calculation Tools"):
                gr.Markdown("### Calculate GST using different methods")
                
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("#### Add GST to Amount")
                        amount = gr.Number(label="Base Amount (₹)", value=100)
                        rate1 = gr.Dropdown(
                            label="GST Rate (%)",
                            choices=[5, 12, 18, 28],
                            value=18
                        )
                        calc1_btn = gr.Button("Calculate", variant="primary")
                        result1 = gr.Textbox(label="Result", interactive=False)
                        calc1_btn.click(
                            lambda a, r: calculate_gst_tool(a, r),
                            inputs=[amount, rate1],
                            outputs=[result1]
                        )
                    
                    with gr.Column():
                        gr.Markdown("#### Extract GST from Total")
                        total = gr.Number(label="Total Amount (₹)", value=118)
                        rate2 = gr.Dropdown(
                            label="GST Rate (%)",
                            choices=[5, 12, 18, 28],
                            value=18
                        )
                        calc2_btn = gr.Button("Calculate", variant="primary")
                        result2 = gr.Textbox(label="Result", interactive=False)
                        calc2_btn.click(
                            lambda t, r: calculate_gst_from_total_tool(t, r),
                            inputs=[total, rate2],
                            outputs=[result2]
                        )
                
                with gr.Row():
                    with gr.Column():
                        gr.Markdown("#### HSN-Based Tax Calculator")
                        product = gr.Dropdown(
                            label="Product Category",
                            choices=["medicines", "food", "dairy", "electronics", "clothing", 
                                   "furniture", "jewelry", "services", "luxury_items"],
                            value="electronics"
                        )
                        hsn_price = gr.Number(label="Price per Unit (₹)", value=1000)
                        hsn_qty = gr.Number(label="Quantity", value=1, precision=0)
                        hsn_btn = gr.Button("Calculate", variant="primary")
                        hsn_result = gr.Textbox(label="Result", interactive=False)
                        hsn_btn.click(
                            lambda p, pr, q: hsn_tax_calculator_tool(p, pr, int(q)),
                            inputs=[product, hsn_price, hsn_qty],
                            outputs=[hsn_result]
                        )
                    
                    with gr.Column():
                        gr.Markdown("#### GST Information")
                        info_btn = gr.Button("View GST Info", variant="primary")
                        info_result = gr.Textbox(label="Information", interactive=False, lines=8)
                        info_btn.click(gst_info_tool, outputs=[info_result])
            
            # Tab 3: Help & Resources
            with gr.Tab("ℹ️ Help & Resources"):
                gr.Markdown("""
                ## GST Assistance Chatbot Help
                
                ### How to Use:
                
                **Chat Tab:**
                - Ask any GST-related questions
                - Optionally upload PDF invoices or Excel spreadsheets for context
                - The chatbot provides information and guidance
                
                **Calculation Tab:**
                - **Add GST:** Calculate total price including GST
                - **Extract GST:** Find base amount from GST-inclusive price
                - **HSN Tax:** Calculate tax based on product categories
                - **GST Info:** View India's GST system overview
                
                ### Common GST Rates:
                - **5%:** Food items, medicines, books, newspapers
                - **12%:** Processed food, some textiles, cosmetics
                - **18%:** Electronics, restaurants, telecom services
                - **28%:** Luxury items, high-end cars, tobacco
                
                ### Important Links:
                - [GST Portal](https://gst.gov.in/) - Official GST Portal
                - [GST Council](https://gstcouncil.gov.in/) - GST Policy
                - [ICEGATE](https://icegate.cbic.gov.in/) - Customs
                
                ### Disclaimer:
                This chatbot provides general GST information for educational purposes. 
                For complex tax matters, please consult a qualified Chartered Accountant (CA).
                """)
    
    return demo


def main():
    """Main function to launch the app"""
    print("🚀 Starting GST Assistance Chatbot...")
    print("📱 Opening Gradio interface on http://127.0.0.1:7861")
    
    demo = create_gradio_interface()
    #demo.launch(server_port=7861)
    print("Launching on port 7861")
    demo.launch(
        share=False,  # Set to True for public link
        server_name="127.0.0.1",
        server_port=7861,
        show_error=True
    )


if __name__ == "__main__":
    main()
