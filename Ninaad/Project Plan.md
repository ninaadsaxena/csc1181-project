Project Plan: One-Hour-Ahead Forecasting of
Ireland’s Residual Electricity Load
1. Project Scope & Data Strategy (Updated)
● Data Timeframe: Instead of a single month, the project will utilize at least 2-3 years of
historical EirGrid data starting from 2021 to properly capture seasonal demand
variations.
● Data Collection: A Python scraping script will be required to fetch historical weekly
records from the EirGrid dashboard.
● Target Variable: Residual Demand = Total Electricity Demand - (Solar Generation +
Wind Generation).
● Additional Features: Alongside basic load data, the team will incorporate external
variables including:
○ Weather and seasonal factors.
○ Special occasions/events (e.g., sports matches driving demand spikes).
○ "Dispatch Down" (temporary curtailment of wind and solar).

2. Modeling Strategy
The project mandates a comparative analysis. Every team member will train the same set
of models on their independently assigned feature sets to see which combination of variables
yields the best performance.
● Baseline: Persistence Model (naive forecasting).
● Simple Models: Linear Regression and Decision Tree.
● Ensemble Model: Random Forest.
● Evaluation Metrics: A comprehensive evaluation framework will be used, heavily
focusing on Regression metrics (MSE, RMSE, MAE), while acknowledging required
project criteria.
3. Team Division: Feature-Based Strategy (4 Members)
To streamline the workflow and ensure equal distribution, the team agreed to divide the work
based on Feature Sets rather than modeling phases.
Initial Shared Task (Phase 1):

● Ninaad & Ritvik: Finalize the core data processing pipeline (Python scraping script,
basic EDA, resolving missing values) and establish the standardized dataset in the
shared Google Drive.
● Aakash: Conduct independent research for the Literature Review (academic sources,
GitHub repos) and share findings.
● Henok: Lead research on Ethical Considerations (GDPR, data privacy, open-source
licensing, potential biases).
Individual Modeling Tasks (Phase 2): Once the core dataset is processed, each person will
copy the base Google Colab notebook, load the processed data from the Shared Drive, and
train all four models on a specific subset of features:
● Person 1 (e.g., Ninaad): Core features + Weather & Temperature Data.
● Person 2 (e.g., Ritvik): Core features + Time of Day, Week, & Seasonality
Indicators.
● Person 3 (e.g., Henok): Core features + Operational Metrics ("Dispatch Down").
● Person 4 (e.g., Aakash): Core features + Special Occasions & Event Spikes.
Note: Feature partition assignments are to be finalized within the next 2 days over Discord.
4. Workflow: Google Colab & GitHub Integration
1. Workspace Setup:
● A shared Google Drive folder and a central GitHub Repository have been
created (Ninaad as admin). All members will be added as Owners/Collaborators
using their institutional accounts.

2. Shared Colab References:
● The finalized EDA and Data Preprocessing notebook will be saved to the Drive.
● Team members will use from google.colab import drive to mount the
drive and import the unified, cleaned dataset directly into their individual
feature-testing notebooks to prevent variable naming discrepancies.

3. Code Commits:
● All completed modeling code will be pushed directly from Colab to the GitHub
repository (File > Save a copy in GitHub).

4. Daily Progress:
● A central Google Document will be used for daily progress tracking. Members
must log updates whenever project work is completed.

5. Final Deliverable & Deadlines
● Target Deadline: November 27th, 2026.
● Report Specifications:
● Maximum 5 pages.

● Maximum ~1,000 words.
● IEEE/Standard 2-column format.
● Must include comparative tables of all models run across the different feature
sets.
