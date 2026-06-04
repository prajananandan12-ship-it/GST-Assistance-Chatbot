# Quick Start Guide 🚀

## Step 1: Get Your OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Sign up or login with your OpenAI account
3. Create a new API key
4. Copy the key (you'll need it in Step 3)

## Step 2: Run Setup (Windows)
Double-click `setup.bat` file in this folder. This will:
- Create a Python virtual environment
- Install all required packages
- Create the `.env` configuration file

**If setup.bat doesn't work**, open PowerShell/Command Prompt and run:
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Step 3: Configure API Key
1. Open the `.env` file with Notepad
2. Replace `your_openai_api_key_here` with your actual API key
3. Save the file

Example:
```
OPENAI_API_KEY=sk-proj-abc123xyz789...
```

## Step 4: Run the Chatbot
1. Open Command Prompt/PowerShell in this folder
2. Activate virtual environment:
   ```bash
   venv\Scripts\activate
   ```
3. Run the chatbot:
   ```bash
   python chatbot.py
   ```
4. Open your browser and go to: `http://127.0.0.1:7860`

## Step 5: Use the Chatbot
- **Chat Tab**: Ask GST questions, upload documents
- **Calculations Tab**: Use GST calculation tools
- **Help Tab**: View guides and useful links

---

## Troubleshooting

**"Module not found" error?**
```bash
pip install -r requirements.txt
```

**Port 7860 already in use?**
- Either close the other app using that port
- Or edit line in `chatbot.py`: `server_port=7861` (any number)

**API Key Error?**
- Check `.env` file has your key
- Restart the chatbot after saving `.env`

**Upload not working?**
- Use PDF or Excel files (.pdf, .xlsx, .xls)
- Ensure files aren't corrupted

---

## First Time Testing
After running setup, test everything:
```bash
python test_setup.py
```

This verifies all packages are installed correctly.

---

## Next Steps
1. Customize the chatbot's system prompt in `chatbot.py` (line ~73)
2. Add more HSN categories in `gst_utils.py` if needed
3. Deploy to Gradio Share for public access (change `share=True` in chatbot.py)

Good luck! 🎉
