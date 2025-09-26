# Composite Shipbuilding Emissions Calculator

A Streamlit app to estimate emissions for composite shipbuilding processes (manual layup, mechanical atomized/non‑atomized, filament, gelcoat, and laser cutting). It calculates Styrene, MMA, Methyl Styrene, Particulate Matter (PM), and overall VOCs based on your inputs.

## What’s inside
- `composite_shipbuilding_emissions.py` — the Streamlit app.
- `requirements.txt` — Python dependencies.
- `.gitignore` — keeps temporary files out of your repo.
- `README.md` — this guide.

---

## Run the app locally (optional)
If you just want to upload to GitHub, skip to the next section.

1) **Install Python (3.9 or newer)**  
   - Windows/macOS: install from https://www.python.org/downloads/

2) **Open a terminal** (Command Prompt on Windows; Terminal on macOS).

3) **Create a folder** and put the three files in it:
   - `composite_shipbuilding_emissions.py`
   - `requirements.txt`
   - `.gitignore`

4) **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5) **Run the app**:
   ```bash
   streamlit run composite_shipbuilding_emissions.py
   ```
   Your browser will open the app automatically. If not, copy the URL shown in the terminal into your browser.

---

## Upload to GitHub (no coding required)

1) Go to https://github.com and **sign in** (or create an account).  
2) Click your profile picture (top‑right) → **Your repositories** → **New**.  
3) **Repository name**: `composite-shipbuilding-emissions` (or any name you like).  
4) Choose **Public** (or Private if you prefer). Leave other options as default. Click **Create repository**.  
5) On the new repo page, click **Add file** → **Upload files**.  
6) **Drag & drop** these files into the uploader:
   - `composite_shipbuilding_emissions.py`
   - `requirements.txt`
   - `.gitignore`
   - `README.md`
7) Scroll down and click **Commit changes**. You’re done! Share the repo URL with others.

---

## Deploy on Streamlit Community Cloud (optional, no coding)

1) Go to https://streamlit.io/cloud and **Sign in with GitHub**.  
2) Click **New app** → Choose your repository and branch.  
3) **Main file path**: `composite_shipbuilding_emissions.py`  
4) Click **Deploy**.  
5) You’ll get a shareable web link to your app.

---

## Notes
- The app expects numeric inputs for percentages (e.g., 35.0) and tons/meters where asked.
- VOCs are reported as the sum of Styrene, MMA, and Methyl Styrene (converted to grams) plus laser‑cutting VOCs.
- If you add new libraries later, update `requirements.txt` accordingly.

## License
Choose a license (e.g., MIT, Apache‑2.0) in the GitHub UI: **Add file → Create new file → name it `LICENSE`**, then pick a template. If you’re unsure, MIT is a simple permissive option.
