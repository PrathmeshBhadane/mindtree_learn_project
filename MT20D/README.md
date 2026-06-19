# MindGuard: AI-Powered Mental Health Analysis System

MindGuard is a full-stack mental health monitoring and support web application built with **Flask** (Python) and **SQLite**. It leverages natural language processing (NLP), linguistic feature extraction, and rule-based diagnostics to analyze social media or journal entries, detect depression risk levels, identify underlying emotional states, flag crisis indicators, and provide automated wellness reports and recommendations.

---

## 📖 Table of Contents
1. [Core Mental Health & NLP Concepts (Educational)](#-core-mental-health--nlp-concepts-educational)
2. [System Architecture & Data Flows](#-system-architecture--data-flows)
3. [Repository Directory Structure & Modules](#-repository-directory-structure--modules)
4. [Database Architecture & Models](#-database-architecture--models)
5. [Installation & Getting Started](#-installation--getting-started)
6. [Generating Wellness Reports (PDF)](#-generating-wellness-reports-pdf)
7. [Academic Appendices & Dissertation Files](#-academic-appendices--dissertation-files)

---

## 📖 Core Mental Health & NLP Concepts (Educational)

If you are new to the MindGuard codebase, this section introduces the core concepts and technologies driving the application:

### 1. Natural Language Processing (NLP)
At its core, MindGuard reads raw user text and extracts meaning. It uses **NLTK (Natural Language Toolkit)** to perform text preprocessing, which involves:
*   **Tokenization**: Splitting a continuous paragraph of text into individual units (words or sentences).
*   **Text Cleaning**: Lowercasing words, removing punctuation, and stripping out special characters.
*   **Stop Word Removal**: Filtering out extremely common words (e.g., "the", "is", "at") that do not carry specific sentiment or emotional weight.
*   **Linguistic Features**: Counting pronouns (like "I", "me", "my"—often highly correlated with self-referential reflection in depressive states) and tracking the density of emotional keywords.

### 2. Lexicon-Based Emotion Detection
Rather than relying solely on deep learning, MindGuard uses a **lexicon-based approach** to determine emotional profiles. 
*   **The Lexicon**: The database stores an `EmotionLexicon` mapping specific words to emotional profiles (e.g., "sadness", "joy", "anger", "fear", "disgust", "surprise").
*   **How it Works**: When a user inputs text, the `EmotionDetector` matches tokenized words against this database table and computes a percentage distribution of the dominant emotions present in the text.

### 3. Depression Risk Scoring (Predictive Modeling)
The `DepressionPredictor` combines linguistic features (word counts, pronoun usage, emotional word densities) and scores them. It assigns a **Depression Score** from `0.0` (Minimal risk) to `1.0` (Severe/Crisis risk). The score determines the user's risk level:
*   **Minimal/Low**: Healthy status.
*   **Moderate**: Subtle indicators of emotional distress.
*   **High/Crisis**: Triggers safety nets and redirects users to a specialized crisis resources dashboard.

### 4. Heuristic-Based Crisis Identification
A dedicated `CrisisSystem` checks text for specific self-harm, suicide, or emergency-related keywords. If these high-severity indicators are present:
1.  The system flags an **Immediate Intervention** status.
2.  The application redirects the user to the `Crisis Resource` dashboard immediately, bypassing standard demo dashboards to prioritize safety.

---

## 📐 System Architecture & Data Flows

MindGuard is structured as a Model-View-Controller (MVC) style monolithic web application.

### 1. Main System Architecture
This diagram outlines how different layers of the application communicate, from the web browser (Client) down to the SQLite database.

```mermaid
graph TD
    subgraph Client [Client-Side Browser]
        UI[HTML, Bootstrap, Vanilla CSS, JS]
    end

    subgraph Backend [Flask Web Application]
        Routes[routes.py / Controller]
        App[app.py / Application Setup]
        DB_Manager[data_manager.py / Seed Data]
        
        subgraph NLPEngine [Multimodal AI & NLP Engine]
            NLP[nlp_engine.py / Preprocessor]
            Emotion[emotion_detector.py / Emotion Lexicon Parser]
            Depression[depression_predictor.py / Risk Classifier]
            Crisis[crisis_intervention.py / Safety Flag System]
        end
        
        subgraph MultiModal [Simulated Multimodal Analyzers]
            Face[facial_analyzer.py]
            Voice[voice_analyzer.py]
            Heart[heart_rate_analyzer.py]
        end
    end

    subgraph Storage [Database]
        SQLite[(SQLite Database / sqlite:///mindguard.db)]
    end

    UI -->|1. Submit Text / Responses| Routes
    Routes -->|2. Instantiate / Initialize| App
    Routes -->|3. Clean & Tokenize| NLP
    NLP -->|4. Retrieve Lexicon| SQLite
    Routes -->|5. Match Lexicons| Emotion
    Routes -->|6. Calculate Score| Depression
    Routes -->|7. Check Keywords| Crisis
    Routes -->|8. Save Session| SQLite
    Routes -->|9. Render / Serve Webpage| UI
```

### 2. User Analysis Workflow
This diagram represents the step-by-step workflow that takes place when a user types text in the live demo input box.

```mermaid
flowchart TD
    Start([User inputs text & clicks Analyze]) --> Tokenize[NLP Tokenization & Preprocessing]
    Tokenize --> CheckCrisis{Are Crisis Keywords Present?}
    
    %% Crisis Path
    CheckCrisis -- Yes --> FlagCrisis[Flag Immediate Intervention]
    FlagCrisis --> SaveSession[Save Session to DB]
    SaveSession --> RedirectCrisis[Redirect to /crisis/<session_id>]
    
    %% Non-Crisis Path
    CheckCrisis -- No --> CalcEmotions[Map Lexicon Emotion Scores]
    CalcEmotions --> PredictDepression[Calculate Depression Score & Risk Level]
    PredictDepression --> SaveNormalSession[Save Session to DB]
    SaveNormalSession --> RenderResults[Render Results & PDF Download Link on Dashboard]
    
    RedirectCrisis --> End([Display Emergency Helplines & Coping Strategies])
    RenderResults --> End
```

---

## 📂 Repository Directory Structure & Module Descriptions

The project codebase is organized as follows:

```
MT20D/
├── app.py                      # Initializes Flask app, registers configurations & database setup
├── main.py                     # Entry point of the app (sets environment variables and runs server)
├── models.py                   # Declares SQLAlchemy database tables (User, AnalysisSession, Lexicon, etc.)
├── routes.py                   # Handles HTTP Route mappings (serves pages, handles form submittals, generates PDFs)
├── nlp_engine.py               # Houses NLP text cleaning, tokenization, and sentence segmenting
├── depression_predictor.py     # Contains classifiers estimating depression scores and features
├── emotion_detector.py         # Matches tokenized text to SQL lexicon maps to determine mood percentages
├── crisis_intervention.py       # Scans input text for self-harm keywords and hosts helpline resources
├── data_manager.py             # Re-seeds SQLite database with default vocabularies and mockup session metrics
├── facial_analyzer.py          # Simulates facial expression analysis metrics from survey questionnaires
├── voice_analyzer.py           # Simulates speech acoustics and tone metrics from voice check surveys
├── heart_rate_analyzer.py      # Simulates physiological stress metrics from input heart rates
├── templates/                  # Directory containing HTML structures (Jinja2 templates)
│   ├── base.html               # Main website shell/header
│   ├── dashboard.html          # Visual charts overview of overall system metrics
│   ├── reports.html            # Lists history logs and triggers details modals
│   ├── live_demo.html          # Live input box playground for analyzing arbitrary text
│   ├── wellness_journey.html   # Multi-step mental health assessment surveys
│   └── crisis.html             # High-priority helpline dashboard for flags cases
└── static/                     # Houses frontend stylesheets (style.css) and JavaScript assets (main.js)
```

### Detailed File Explanations (What Each File Does)

#### 🐍 Python Backend Core Modules

*   **`app.py`**: The central application bootstrap script. It configures the Flask environment parameters (such as the SQLite database connection details and secret keys), initializes the SQLAlchemy database manager, registers global template utility filters like `tojson` so Jinja can render JS variables, and imports the HTTP routing controller to handle traffic.
*   **`main.py`**: The execution entry point of the project. If run directly, it starts Flask's WSGI development server on all address interfaces (`0.0.0.0`) and port `5000` with debugger mode enabled.
*   **`models.py`**: Defines the SQLite database structure using SQLAlchemy ORM classes. Key database tables include `User` (patient registries), `AnalysisSession` (text processing runs and score logs), `EmotionLexicon` (word-to-emotion index mapping), `DepressionLexicon` (clinical term weight mapping), `CrisisKeywords` (highly severe self-harm words), and separate tables to log simulated physical symptoms (voice, facial expression, and heart rate data).
*   **`routes.py`**: Handles incoming web traffic mapping. It contains route functions rendering the dashboard, history tables, surveys, and analysis pages. It also exposes standard AJAX API endpoints (such as `/api/analysis/<int:session_id>`) for Javascript fetching and handles the **ReportLab PDF generation** download streams.
*   **`nlp_engine.py`**: Houses the text preprocessing pipeline. It takes raw text inputs and performs string normalization: converting to lower case, expanding contractions (e.g. "we've" to "we have"), removing punctuation marks, tokenizing into discrete word list arrays, and filtering out non-essential English "stop words". It also calculates readability metrics (sentence count, capitalization ratios, etc.).
*   **`depression_predictor.py`**: Implements the main depression scoring logic. It scans preprocessed text arrays for keywords matching the `DepressionLexicon` database table, cross-references any matched term's clinical relevance weight, checks for crisis keywords, scales the outputs to calculate a normalized risk score from `0.0` to `1.0`, and dynamically returns customized clinical recommendations.
*   **`emotion_detector.py`**: Responsible for mapping emotional characteristics. It compares preprocessed tokens against the six basic emotion lexicons stored in the database, applies mathematical adjustments for context modifiers (intensifiers like "very" or negations like "not"), and outputs a percentage breakdown of the user's emotional state (Joy, Sadness, Anger, Fear, Disgust, Surprise).
*   **`crisis_intervention.py`**: The application's automated safety net. It runs high-severity regex checks looking for suicidal or self-harming keywords. If triggered, it overrides standard results, generates emergency action instructions, gathers active crisis resources (988 lifeline numbers, text line identifiers), and generates a personalized printable Safety Plan template.
*   **`data_manager.py`**: Seeds the database. When the SQLite database (`mindguard.db` or `depression_prediction.db`) is first initialized, this module executes SQL insertion commands to populate the default lexicon vocabulary mappings and inserts mock historical session records to pre-populate the dashboard graphs.
*   **`facial_analyzer.py`**: Simulates computer-vision facial monitoring. Since webcams are not physically accessed, it takes survey answers regarding facial indicators (like smile frequencies, facial tension, and eye-contact comfort), maps weights to each answer, and returns a calculated expression wellness index.
*   **`voice_analyzer.py`**: Simulates speech acoustics. It evaluates voice surveys (speaking pace shifts, speech clarity, trembling, and hesitations) to generate a numeric voice stress score.
*   **`heart_rate_analyzer.py`**: Simulates physiological data. It parses inputs regarding resting heart rates and stress-related somatic symptoms (chest tightness, breathing anomalies, physical shaking) to compute a composite cardiovascular stress score.

#### 🌐 HTML Jinja Templates (`/templates`)

*   **`base.html`**: The main parent shell layout containing the navigation headers, common styling link configurations, footer blocks, and the shared Bootstrap and FontAwesome script extensions.
*   **`dashboard.html`**: The central application landing page. It displays aggregate statistics, timeline charts showing risk progress over time, and a breakdown of overall user logs.
*   **`live_demo.html`**: The main sandbox environment. Users type text into an input box to test the real-time emotion mapping, depression risk scoring, and crisis detection models.
*   **`reports.html`**: The historical session ledger. It queries the database for all previous analysis runs, list them in a structured table, and features detail overlay modals with built-in PDF download buttons.
*   **`wellness_journey.html`**: The multimodal portal. Hosts the multi-step mental health questionnaire, combining life stressors, depression assessments, and voice/facial/physiological inputs.
*   **`crisis.html`**: A high-priority dashboard. If the NLP engine detects suicidal keywords, the user is immediately redirected here to view helpline details and access emergency support.

#### 🎨 Static Asset Files (`/static`)

*   **`static/css/style.css`**: Defines styling definitions, layout grids, indicator badges, and the custom dark/blue color scheme.
*   **`static/js/main.js`**: Drives frontend interactivity. It runs AJAX requests to send text to the server, parses backend JSON responses, initiates interactive charts using Chart.js, and controls the navigation modal actions.

---

## 🗄️ Database Architecture & Models

MindGuard uses **SQLAlchemy ORM** to connect to SQLite. The primary database tables defined in `models.py` are:

1.  **`User`**: Represents user accounts.
2.  **`AnalysisSession`**: Represents a single text submission. This model stores:
    *   `input_text`: The raw text submitted by the user.
    *   `depression_score`: The calculated risk percentage.
    *   `risk_level`: The mapped category (`minimal`, `low`, `moderate`, `high`, `crisis`).
    *   `emotions`: JSON object containing the percentage representation of each emotion.
    *   `depression_indicators`: JSON representation of detected linguistic triggers.
    *   `detailed_analysis`: Holds secondary parameters used for advanced reports.
3.  **`EmotionLexicon`**: The dictionary of emotion-mapped keywords initialized at startup.
4.  **`Indicator`**: Stores psychological triggers monitored by the predictive system.

---

## 🚀 Installation & Getting Started

Follow these steps to set up and run MindGuard locally:

### 1. Prerequisites
Ensure you have **Python 3.8+** installed. You can verify your version by running:
```bash
python --version
```

### 2. Set Up a Virtual Environment
Create and activate a virtual environment to manage dependencies:
```bash
# Create the environment
python -m venv venv

# Activate it (Windows PowerShell)
.\venv\Scripts\activate

# Activate it (Windows Command Prompt)
.\venv\Scripts\activate.bat

# Activate it (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
Install all package requirements listed in the build setup:
```bash
python -m pip install flask flask-sqlalchemy gunicorn matplotlib nltk numpy psycopg2-binary pytest reportlab scikit-learn seaborn sqlalchemy python-docx
```

### 4. Configure Environment Variables
Set the required configuration variables in your active terminal session:
```powershell
# PowerShell
$env:SESSION_SECRET="your-secret-key-here-min-32-chars"
$env:DATABASE_URL="sqlite:///mindguard.db"
```
```cmd
# Command Prompt
set SESSION_SECRET=your-secret-key-here-min-32-chars
set DATABASE_URL=sqlite:///mindguard.db
```

### 5. Initialize the Database
Generate your database tables and seed them with the default emotion lexicons:
```bash
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database initialized')"
```

### 6. Run the Application
Start the development server:
```bash
python -m flask --app main run --host 0.0.0.0 --port 5000
```
Open your web browser and go to **`http://127.0.0.1:5000`** to interact with the application.

---

## 📄 Generating Wellness Reports (PDF)

MindGuard features an automated PDF generator powered by **ReportLab**. 

*   **Wellness Journey Report**: Generates a PDF summarizing multi-step user surveys, risk levels, stress factors, self-reflection answers, and emergency resources. Accessible from the Wellness Journey Results page.
*   **Individual Analysis Report**: Generates a detailed breakdown of a single text analysis session from your History logs, listing words, dominant emotions, and risk severity indexes. Accessible from the **Reports** history list by clicking the eye icon (View Details) and then selecting **Download Report**.

---

## 🎓 Academic Appendices & Dissertation Files

This repository contains auxiliary `.md` and `.docx` files. These files represent segments of the project's **M.Tech Dissertation / Thesis Documentation** structure, providing institutional audits and verification templates:

*   **`Appendix_13_1_Source_Code.md`**: Holds a flat-text representation of the primary Python scripts (`main.py`, `app.py`, `models.py`, `nlp_engine.py`, `depression_predictor.py`, `crisis_intervention.py`) for paper-based thesis archiving.
*   **`Appendix_13_2_Screenshots.md`**: Acts as a comprehensive catalog mapping application interfaces (e.g., Radar charts, risk gauges, multi-modal feedback screens) to the figures needed in the final written report.
*   **`Appendix_13_3_Configuration.md`**: Houses technical setup specifications, environmental flag directories, security-policy templates, Docker container blueprints, and Nginx proxy configs.
*   **`Appendix_13_4_Algorithm_Traceability.md`**: Connects mathematical and logical concepts described in the thesis (such as Lexicon Extraction, Speech Tension Indexing, etc.) directly to the specific python files and lines implementing them.
*   **`Section_6_Expected_Outcomes.md`**: Details expected system accuracies, test outcomes, confusion matrix logs, and performance validation standards.
*   **`Installrion_Guide.docx` / `Installtion_Guide.txt`**: Original setups containing terminal installation routines, environment key targets, and basic deployment instructions.
