FLOWCITY – CAMPUS CROWD MOVEMENT SIMULATION & ROUTE COMPARISON

WHAT IS INCLUDED
- Frontend: HTML, CSS and JavaScript
- Backend: Python Flask API
- Database: SQLite (creates flowcity.db automatically)
- Features: choose sample campus area, enter crowd level, get density category,
  see route comparison, save and view recent simulation records.

RUN LOCALLY ON WINDOWS
1. Install Python 3 if it is not already installed.
2. Extract this ZIP.
3. Open the extracted FlowCity_Project folder.
4. Double-click run_windows.bat.
5. Wait for installation and server startup.
6. Open http://127.0.0.1:5000 in your browser.

ONLINE HOSTING
The project includes Procfile and render.yaml for Render deployment.
1. Upload this project folder to a NEW GitHub repository.
2. Sign in to Render using your GitHub account.
3. Choose New > Web Service and connect the FlowCity repository.
4. Runtime: Python. Build command: pip install -r requirements.txt
   Start command: gunicorn app:app
5. Deploy. Render will provide a public URL after successful deployment.
6. Open that URL and test the simulation.

IMPORTANT
- This is an academic prototype using simulated sample inputs and rule-based thresholds.
- It does not use real-time sensors, cameras, GPS or live campus crowd information.
- The route names and distances are illustrative sample data, not verified campus routes.
- The included SQLite database is local to the running instance. Some free hosting
  services use temporary storage, so saved records may reset after redeployment/restart.
- Do not describe this as a live crowd prediction system.
