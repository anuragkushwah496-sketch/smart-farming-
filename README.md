
WASTEVALUE – 50% MINOR PROJECT PROTOTYPE

TECHNOLOGIES
- Python + Flask
- HTML + CSS
- SQLite database

HOW TO RUN IN VS CODE (WINDOWS)
1. Extract the ZIP file.
2. Open VS Code.
3. Click File > Open Folder and select the extracted WasteValue_50_Percent folder.
4. Open Terminal > New Terminal.
5. Create a virtual environment (recommended):
      py -m venv venv
6. Activate it:
      .\venv\Scripts\Activate.ps1
   If PowerShell blocks activation, use Command Prompt terminal and run:
      venv\Scripts\activate.bat
7. Install Flask:
      python -m pip install -r requirements.txt
8. Run the app:
      python app.py
9. Open this address in your browser:
      http://127.0.0.1:5000

IMPORTANT
- The file wastevalue.db is created automatically after the app starts.
- Use sample records for your college demonstration.
- The displayed rates are illustrative demo rates, not live scrap-market prices.
- Current recommendation logic is rule-based, not trained AI.
- This is the first 50% prototype. Login, image-based AI recognition,
  recycler marketplace, pickup booking and deployment are future work.

PROJECT PAGES
- Home: /
- Add Waste: /add
- Records: /records
- Dashboard: /dashboard
