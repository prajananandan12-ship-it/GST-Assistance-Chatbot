# 🇮🇳 GST Assistance Chatbot

An AI-powered chatbot for India's Goods and Services Tax (GST) assistance, built with OpenAI and deployed using Gradio.

## Features ✨

- **💬 Intelligent Chat Interface**: Ask questions about GST rules, regulations, and compliance
- **📄 Document Analysis**: Upload PDF invoices or Excel files for context-aware answers
- **🧮 GST Calculation Tools**:
  - Add GST to amounts
  - Extract GST from totals
  - HSN-based tax calculations
  - Invoice GST computations
- **📊 GST Information**: View standard rates, thresholds, and system overview
- **🔄 Conversation History**: Maintains context across multiple messages

## Setup Instructions 🚀

### 1. Prerequisites
- Python 3.8 or higher
- OpenAI API key (get from https://platform.openai.com/api-keys)

### 2. Installation

1. **Clone/Download the Project**
   ```bash
   cd c:\Users\User\Desktop\chatbot
   ```

2. **Create a Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup API Key**
   - Copy `.env.example` to `.env`
   - Open `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

### 3. Running the Chatbot

```bash
python chatbot.py
```

The application will start on `http://127.0.0.1:7860`

Open your browser and navigate to this address to use the chatbot.

## Usage Guide 📖

### Chat Tab
1. **Ask GST Questions**: Type your question in the input box
2. **Upload Documents** (Optional):
   - Upload PDF invoices or Excel spreadsheets
   - Click "Process Document" to extract text
   - Ask questions related to the document content

### Calculation Tools Tab
- **Add GST**: Enter base amount and select GST rate (5%, 12%, 18%, 28%)
- **Extract GST**: Enter total amount and GST rate to find base amount
- **HSN Tax Calculator**: Select product category and calculate applicable tax
- **GST Information**: View India's GST system details

### Help Tab
- Quick reference for GST rates
- Important links to official resources
- Disclaimer and best practices

## GST Information Reference 📚

### Standard Tax Rates (India)
- **5%**: Food items, medicines, books, newspapers
- **12%**: Processed food, textiles, cosmetics
- **18%**: Electronics, restaurants, telecom, logistics
- **28%**: Luxury items, high-end cars, tobacco

### Turnover Thresholds
- **General**: ₹40 lakhs annual turnover
- **Special Category States**: ₹10 lakhs annual turnover
- **Composition Scheme**: ₹1-2 crores depending on state

### GST Components
- **CGST**: Central GST (collected by Central Government)
- **SGST**: State GST (collected by State Government)
- **IGST**: Integrated GST (interstate transactions)
- **UTGST**: Union Territory GST

## Project Structure 📁

```
chatbot/
├── chatbot.py           # Main Gradio application
├── gst_utils.py         # GST calculation utilities
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .env                 # Your actual API key (don't commit)
└── README.md           # This file
```

## Key Functions

### GST Calculations (gst_utils.py)
- `calculate_gst()`: Add GST to base amount
- `calculate_gst_inclusive()`: Extract GST from total
- `calculate_hsn_tax()`: Calculate tax by product category
- `calculate_invoice_gst()`: Multi-item invoice GST
- `get_gst_info()`: Retrieve GST system information

## Troubleshooting 🔧

### API Key Error
```
ValueError: OPENAI_API_KEY not found in .env file
```
**Solution**: Ensure `.env` file exists in the project directory with your valid OpenAI API key.

### Port Already in Use
```
Address already in use
```
**Solution**: Change port in `chatbot.py`:
```python
demo.launch(server_port=7861)  # Use a different port
```

### PDF/Excel Upload Issues
- Ensure files are valid and not corrupted
- PDF files should be readable (not scanned images)
- Excel files should use standard formats (.xlsx, .xls)

## Deployment Options 🌐

### Local Deployment (Current)
```bash
python chatbot.py
```
Accessible at `http://127.0.0.1:7860`

### Gradio Share (Public Link)
Change in chatbot.py:
```python
demo.launch(share=True)
```
Creates temporary public link (valid for 72 hours)

### Cloud Deployment (HuggingFace Spaces)
1. Create a HuggingFace account
2. Create a new Space
3. Upload files and add secrets for API key
4. Configure to run `chatbot.py`

## Important Notes ⚠️

1. **Disclaimer**: This chatbot provides general GST information for educational purposes. For complex tax matters, consult a qualified Chartered Accountant.

2. **API Costs**: Each chat uses OpenAI API tokens. Monitor your usage to avoid unexpected charges.

3. **Data Privacy**: Document uploads are processed and sent to OpenAI. Avoid uploading highly sensitive/confidential documents.

4. **Accuracy**: While the chatbot provides helpful guidance, always verify with official GST portal (gst.gov.in).

## Official Resources 🔗

- **GST Portal**: https://gst.gov.in/
- **GST Council**: https://gstcouncil.gov.in/
- **CBIC (Customs)**: https://www.cbic.gov.in/
- **E-way Bill**: https://ewaybill.nic.in/

## Support & Improvements 💡

For questions or improvements:
1. Check the Help tab in the application
2. Refer to GST official documentation
3. Consult with a tax professional for complex scenarios

---

**Version**: 1.0  
**Last Updated**: June 2026  
**License**: MIT
