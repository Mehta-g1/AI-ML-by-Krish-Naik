# 🧠 AI-ML & NLP Bootcamp + MLOps Workspace

> **Private Learning & Reference Repository**

This repository is a personal learning workspace containing study notes, lecture PDFs, whiteboard visuals, code implementations, datasets, assignments, trained model artifacts, and a deployed web application from the Udemy course: **[Complete Machine Learning & NLP Bootcamp MLOps Deployment](https://www.udemy.com/course/complete-machine-learning-nlp-bootcamp-mlops-deployment/)** by **Krish Naik**.

---

## 📖 About This Repository

This workspace is a **living repository** designed as both an active study environment and a long-term technical reference. I am **not learning the course in sequence** — this repo is continuously updated as I explore and complete different topics based on immediate interest and project needs. The local workspace has a folder for every one of the course's 64 sections, using the original section numbers and titles. Empty folders are intentionally not tracked by Git, so they will not appear on GitHub until they contain files.

### How the Workspace Is Organized

Each numbered folder corresponds to a course section and typically combines two kinds of material:

- **Course reference materials** — instructor notebooks (often named with `by_sir` or `+`-separated titles), annotated lecture PDFs, whiteboard images (`PNG`), and assignment prompt notebooks.
- **Hands-on practice & projects** — personal re-implementations, solved assignments, experiments with real and synthetic datasets, pickled models, and end-to-end applications.

### What Is Covered

#### 1. Python Engineering & Databases (Sections 14–17)
- **SQLite3 Database Management (`14_Working with sqlite3`)** — Connecting to SQLite databases, executing CRUD queries, working with local `.db` files (`sales_data.db`, `test.db`, `backup.db`), and assignment notebooks with complete solutions.
- **Logging in Python (`15_Logging in Python`)** — Log levels, custom formatters, file and stream handlers (`app.py`, `logs/logger.py`), generated log output samples (`.log`), multiple-logger configurations, and logging assignment questions and solutions.
- **Concurrency (`16_Python multi Threading and Multi Processing`)** — Standalone Python scripts contrasting basic and advanced `threading` vs. `multiprocessing` patterns, including real-world examples for I/O-bound web scraping (`usecase_multithreading.py` using `requests` and `BeautifulSoup`) and CPU-bound factorial computation (`factorial_multiprocessing.py` using `multiprocessing.Pool`).
- **Memory Management (`17_Memory Management with Python`)** — Jupyter notebook exploring Python reference counting, garbage collection, and memory management best practices.

#### 1B. Streamlit Web Applications (Section 19)
- **Streamlit Fundamentals (`19_Getting Started with Streamlit Web Framework`)** — Introductory notebook and scripts covering app titles and text, Pandas DataFrames, Streamlit charts, text inputs, sliders, select boxes, and CSV file uploads.

#### 2. Statistics, Probability & Feature Engineering (Sections 20–22 & 24)
- **Statistics Foundations (`20_Gatting Started With Statistics`)** — Visual whiteboard notes and PDF reference guides covering population vs. sample, measures of central tendency, measures of dispersion, sample variance, standard deviation, variables and random variables, histograms, percentiles and quartiles, the 5-number summary, and correlation coefficients.
- **Introduction to Probability (`21_Introduction to Probability`)** — Lecture PDFs covering core probability rules: the Addition Rule (`13-Probability+Addition+rule.pdf`) and the Multiplication Rule (`14-+Probability+Multiplication+Rule.pdf`).
- **Probability Distribution Functions (`22_Probability Distribution Function for Data`)** — Comprehensive PDF notes on PDF/PMF/CDF, Bernoulli, Binomial, Poisson, Normal (Gaussian), Standard Normal & Z-score, Uniform, Log-Normal, Power Law, and Pareto distributions, plus the Central Limit Theorem and statistical estimates.
- **Feature Engineering (`24_feature Engineering`)** — Notebooks covering why data is missing (MCAR, MAR, MNAR), missing-value imputation strategies (such as mean value imputation), and techniques for handling imbalanced datasets (including down-sampling).

#### 3. Supervised Machine Learning & End-to-End Lifecycle (Sections 29, 31, 34, 35)
- **Linear Regression & Full ML Lifecycle (`29_Steps By Step Project Implementation With LifeCycle OF ML Project`)** — Simple linear regression (`height-weight.csv`), multiple linear regression (training, assumptions, and pickling), and an end-to-end **Algerian Forest Fires FWI (Fire Weather Index)** regression project covering data cleaning, EDA, feature scaling with `StandardScaler`, cross-validated Ridge/Lasso/Linear Regression training, saved `.pkl` artifacts, and a Flask deployment (`web app/`).
- **Support Vector Machines (`31_support vector machines`)** — Lecture PDFs and parallel instructor/personal notebooks for Support Vector Classification (`SVC`), SVM kernel intuition and comparison (linear, polynomial, RBF, sigmoid), and Support Vector Regression (`SVR`) on the Seaborn `tips` dataset with `GridSearchCV` hyperparameter tuning.
- **Decision Trees (`34_Descision Tree Classifier and Regressor`)** — Theory PDFs on Decision Tree classification, numerical feature splits, and regression, paired with visual diagrams (`dataset.jpg`, `output.png`), an introductory walkthrough (`1_descision.ipynb`), practical prepruning and `GridSearchCV` tuning on the Iris dataset, and diabetes regression using `sklearn.datasets.load_diabetes`.
- **Random Forest (`35_Random Forest Machine Learning`)** — Reference PDFs on out-of-bag (OOB) evaluation and Random Forest regression, alongside the `Travel.csv` dataset and the `Holyday_package_prediction.ipynb` notebook (currently covering problem statement, data collection, categorical standardization, missing-value imputation, and initial feature cleanup).

#### 4. Developer Tooling (Section 47)
- **Git & GitHub (`47_Git for beginners`)** — Practice notebooks running core Git commands (`init`, `status`, `add`, `commit`, `remote`, `branch`, `push`, `log`) plus the GitHub Education Git cheat sheet PDF.

### Module Summary

The table below highlights modules that currently have study materials in the repository; it is not the complete course section list.

| Section | Directory | Focus Area | Highlights |
| :---: | :--- | :--- | :--- |
| 14 | `14_Working with sqlite3` | Python & Databases | SQLite3 notebook, assignment Q&A, `.db` files (`sales_data.db`, `test.db`, `backup.db`) |
| 15 | `15_Logging in Python` | Python Engineering | Custom loggers, handlers, multi-logger notebook, assignments |
| 16 | `16_Python multi Threading and Multi Processing` | Concurrency | Threading/multiprocessing scripts, scraping & factorial use cases |
| 17 | `17_Memory Management with Python` | Python Internals | Reference counting, garbage collection, best practices |
| 19 | `19_Getting Started with Streamlit Web Framework` | Web UI Development | Streamlit intro app, widgets, charts, and CSV uploads |
| 20 | `20_Gatting Started With Statistics` | Statistics | 12 PDF/PNG visual guides (central tendency to correlation) |
| 21 | `21_Introduction to Probability` | Probability | 2 PDF guides: Addition Rule & Multiplication Rule |
| 22 | `22_Probability Distribution Function for Data` | Probability Distributions | 12 PDF guides (PDF/PMF/CDF, major distributions, CLT & estimates) |
| 24 | `24_feature Engineering` | Preprocessing | Missing value mechanisms/imputation, imbalanced datasets |
| 29 | `29_Steps By Step Project Implementation With LifeCycle OF ML Project` | Regression & MLOps | Simple/multiple regression, Algerian Forest Fires project & Flask app |
| 31 | `31_support vector machines` | Supervised ML | SVC, kernels (linear/poly/RBF/sigmoid), SVR + `GridSearchCV` |
| 34 | `34_Descision Tree Classifier and Regressor` | Supervised ML | Classifier/regressor PDFs, Iris tuning, Diabetes prediction |
| 35 | `35_Random Forest Machine Learning` | Ensemble Learning | OOB evaluation & RF regression PDFs, `Travel.csv`, Holiday Package notebook (in progress) |
| 47 | `47_Git for beginners` | Version Control | Git workflow notebooks and cheat sheet PDF |

### Complete Course Section Folder Index

These are the local folder names corresponding to the Udemy curriculum. GitHub only displays folders that contain tracked files; empty folders remain local until study materials are added.

| Section | Folder |
| :---: | :--- |
| 1 | `1_Getting Started` |
| 2 | `2_Python Programming Language` |
| 3 | `3_Python Control Flow` |
| 4 | `4_Inbuilt Data Structures In Python` |
| 5 | `5_Functions In Python` |
| 6 | `6_Function Practice Question` |
| 7 | `7_Inbuilt Data Structure - Practice Question` |
| 8 | `8_Importing Creating Modules And Packages` |
| 9 | `9_File Handling In Python` |
| 10 | `10_Exception Handling In Python` |
| 11 | `11_OOPS Concepts With Classes And Objects` |
| 12 | `12_Advance Python` |
| 13 | `13_Data Analysis With Python` |
| 14 | `14_Working with sqlite3` |
| 15 | `15_Logging in Python` |
| 16 | `16_Python multi Threading and Multi Processing` |
| 17 | `17_Memory Management with Python` |
| 18 | `18_Getting Started With Flask Framework` |
| 19 | `19_Getting Started with Streamlit Web Framework` |
| 20 | `20_Gatting Started With Statistics` |
| 21 | `21_Introduction to Probability` |
| 22 | `22_Probability Distribution Function for Data` |
| 23 | `23_Inferential Statistics` |
| 24 | `24_feature Engineering` |
| 25 | `25_Exploratory Data Analysis and Feature Engineering` |
| 26 | `26_Introduction To Machine Learning` |
| 27 | `27_Understanding Complete Linear Regression Indepth Intuition And Practicals` |
| 28 | `28_Ridge,Lasso And ElasticNet ML ALgorithms` |
| 29 | `29_Steps By Step Project Implementation With LifeCycle OF ML Project` |
| 30 | `30_Logistic Regression` |
| 31 | `31_support vector machines` |
| 32 | `32_Naive Bayes Theorem` |
| 33 | `33_K Nearest Neighbour ML Algorithm` |
| 34 | `34_Descision Tree Classifier and Regressor` |
| 35 | `35_Random Forest Machine Learning` |
| 36 | `36_Adaboost Machine Learning Algorithm` |
| 37 | `37_Gradient Boosting` |
| 38 | `38_Xgboost Machine Learning Algorithms` |
| 39 | `39_Unsupervised Machine Learning` |
| 40 | `40_PCA` |
| 41 | `41_K Means Clustering Unsupervised ML` |
| 42 | `42_Hierarichal Clustering` |
| 43 | `43_DBSCAN Clustering` |
| 44 | `44_Silhoutte Clustering` |
| 45 | `45_Anomaly Detection Machine Learning Algorithms` |
| 46 | `46_Dockers For Beginners` |
| 47 | `47_Git for beginners` |
| 48 | `48_End To End Machine Learning Project With AWS,Azure Deployment` |
| 49 | `49_End To End MLOPS Projects With ETL Pipelines- Building Network Security System` |
| 50 | `50_MLFlow Dagshub and BentoML-Complete ML Project Lifecycle` |
| 51 | `51_NLP for Machine Learning` |
| 52 | `52_Deep Learning` |
| 53 | `53_End to End Deep Learning Project Using ANN` |
| 54 | `54_NLP With Deep Learning` |
| 55 | `55_Simple RNN Indepth Intuition` |
| 56 | `56_End To End Deep Learning Project With Simple RNN` |
| 57 | `57_LSTM And GRU RNN Indepth Intuition` |
| 58 | `58_LSTM And GRU End To End Deep Learning Project- Predicting Next Word` |
| 59 | `59_Bidirectional RNN Architecture And Indepth Intuition` |
| 60 | `60_Encoder Decoder -Sequence To Sequence Architecture` |
| 61 | `61_Attention Mechanism- Seq2Seq Networks` |
| 62 | `62_Transformers` |
| 63 | `63_Claude Code- Vibe Coding For Developers` |
| 64 | `64_Role Play` |

---

## 🚀 Featured Project: FWI Prediction Web App

Inside [`29_Steps By Step Project Implementation With LifeCycle OF ML Project/web app/`](29_Steps%20By%20Step%20Project%20Implementation%20With%20LifeCycle%20OF%20ML%20Project/web%20app/) is a Flask web application that predicts the **Fire Weather Index (FWI)** from 9 weather and environmental inputs (`Temperature`, `RH`, `Ws`, `Rain`, `FFMC`, `DMC`, `ISI`, `Classes`, `Region`) using a serialized `StandardScaler` (`scaler.pkl`) and trained regression model (`linreg.pkl`).

- **Live Deployment:** [https://fwi.pythonanywhere.com/predictdata](https://fwi.pythonanywhere.com/predictdata)
- **Routes:** `/` (landing page) and `/predictdata` (`GET`/`POST` prediction form)
- **Reported Notebook Metrics** (from `web app/README.md`):
  - **Linear Regression:** MSE ≈ `0.5050`, R² ≈ `0.9806`
  - **Ridge Regression:** MAE ≈ `0.5192`, R² ≈ `0.9801`
  - **Lasso Regression:** MAE ≈ `1.0094`, R² ≈ `0.9431`
- See the [web app README](29_Steps%20By%20Step%20Project%20Implementation%20With%20LifeCycle%20OF%20ML%20Project/web%20app/README.md) for sample dataset test inputs and deployment details.

---

## 📁 Repository Structure

```text
AI-ML by Krish Naik/
├── 14_Working with sqlite3/
│   ├── Module_SQLite3_Assignments_Questions.ipynb
│   ├── Module_SQLite3_Assignments_Solution.ipynb
│   ├── backup.db
│   ├── sales_data.db
│   ├── sqlite3.ipynb
│   └── test.db
├── 15_Logging in Python/
│   ├── logs/
│   │   ├── app.log
│   │   ├── app.py
│   │   └── logger.py
│   ├── Module_Logging_Assignments_Questions.ipynb
│   ├── Module_Logging_Assignments_Solutions.ipynb
│   ├── app.py
│   ├── app.log
│   ├── app1.log
│   ├── logging.ipynb
│   └── multiple_logger.ipynb
├── 16_Python multi Threading and Multi Processing/
│   ├── MultiProcessing.py
│   ├── advance_multi_processing.py
│   ├── advance_multi_threading.py
│   ├── factorial_multiprocessing.py
│   ├── multithreading.py
│   └── usecase_multithreading.py
├── 17_Memory Management with Python/
│   └── memory_manage.ipynb
├── 19_Getting Started with Streamlit Web Framework/
│   ├── app.py                                  # Basic Streamlit title, text, DataFrame, and chart example
│   ├── classification.py                       # Classification app practice
│   ├── streamlit.ipynb                         # Streamlit fundamentals notebook
│   ├── uploaded_data.csv                       # Sample CSV uploaded through the app
│   └── widgets.py                              # Text input, slider, select box, and file uploader examples
├── 20_Gatting Started With Statistics/
│   ├── 1_Whiteboard.png
│   ├── 3-PopulationVSsample#01.png
│   ├── 4-Measure+OF+Central+Tendency#01.png
│   ├── 5+-+Measure+of+Dispersion+#01.png
│   ├── 6_sample+variance.pdf
│   ├── 7-Standard+Deviation#01.png
│   ├── 8_variable.pdf
│   ├── 9_Random+variable.pdf
│   ├── 10-Histograms.pdf
│   ├── 11-Percentiles+And+Quartiles.pdf
│   ├── 12-5+number+summary.pdf
│   └── 13_Correlation+And+Coefficient.pdf
├── 21_Introduction to Probability/
│   ├── 13-Probability+Addition+rule.pdf
│   └── 14-+Probability+Multiplication+Rule.pdf
├── 22_Probability Distribution Function for Data/
│   ├── 2-finalpdf,pmf,cdf.pdf
│   ├── 3-Bernoulli+Distribution.pdf
│   ├── 4-Binomial+Distribution.pdf
│   ├── 5-Poisson+Distribution.pdf
│   ├── 6-Normal+Guassian+Distribution.pdf
│   ├── 7-Standard+Normal+Distribution+And+Z+score.pdf
│   ├── 8-Uniform+Distribution.pdf
│   ├── 9-Log+Normal+Distribution.pdf
│   ├── 10-Power+Law+Distribution.pdf
│   ├── 11-Pareto+Distribution.pdf
│   ├── 12-Central+Limit+Theorem.pdf
│   └── 13-Estimates.pdf
├── 24_feature Engineering/
│   ├── 1.0-+Handling+Missing+values+(1).ipynb
│   ├── 1.0.ipynb
│   ├── 2.0-Handling+Imbalance+Dataset.ipynb
│   └── 2.0.ipynb                             # Empty placeholder notebook
├── 29_Steps By Step Project Implementation With LifeCycle OF ML Project/
│   ├── models/
│   │   ├── linreg.pkl
│   │   ├── regressior.pkl
│   │   └── scaler.pkl
│   ├── web app/                              # Standalone Flask FWI prediction app
│   │   ├── datasets/
│   │   │   └── Cleaned dataset.csv
│   │   ├── models/
│   │   │   ├── linreg.pkl
│   │   │   └── scaler.pkl
│   │   ├── notebooks/
│   │   │   ├── 3_basic_regression_model.ipynb
│   │   │   └── 4_model_training.ipynb
│   │   ├── templates/
│   │   │   ├── home.html
│   │   │   └── index.html
│   │   ├── README.md
│   │   ├── application.py
│   │   └── requirements.txt                  # Pinned app deployment dependencies
│   ├── 1-Simple+Linear+Regression.ipynb
│   ├── 1_basic_linear_regression.ipynb
│   ├── 2-Multiple+Linear+Regression.ipynb
│   ├── 2_multiple_linear_regression.ipynb
│   ├── 3_basic_regression_model.ipynb
│   ├── 4_model_training.ipynb
│   ├── Algerian_forest_fires_dataset_UPDATE.csv
│   ├── Cleaned dataset.csv
│   └── height-weight.csv
├── 31_support vector machines/
│   ├── 1.by_sir_Basic+SVC+Implementation.ipynb
│   ├── 2.by_sir_SVM+Kernels+Implementation.ipynb
│   ├── 3.by_sir_Support+Vector+Regression+Implementation.ipynb
│   ├── 6.1-SVR.pdf
│   ├── 6.2-SVM+Kernels.pdf
│   ├── Support+Vector+Classifier.pdf
│   ├── SVC.ipynb
│   ├── SVR.ipynb
│   └── svm_kernels.ipynb
├── 34_Descision Tree Classifier and Regressor/
│   ├── 1_Decision+Tree+Classifier+.pdf
│   ├── 1_descision.ipynb
│   ├── 2_Decision+Tree+split+For+Numerical+Features.pdf
│   ├── 3_Decision+Tree+Regressor.pdf
│   ├── Decision+Tree+Classifier+Practical+Implementation.ipynb
│   ├── Diabetes_Prediction_Using_DT.ipynb
│   ├── dataset.jpg
│   └── output.png
├── 35_Random Forest Machine Learning/
│   ├── 12.2-Out+of+bag+evaluation.pdf
│   ├── Holyday_package_prediction.ipynb      # Data cleaning & imputation in progress
│   ├── RandomForest+Regression.pdf
│   └── Travel.csv
├── 47_Git for beginners/
│   ├── 1_git.ipynb
│   ├── 2_git.ipynb
│   └── git-cheat-sheet-education.pdf
├── README.md                                 # Repository documentation & overview
└── requirements.txt                          # Full workspace Python dependencies
```

> **Note:** The tree above shows representative tracked files, not every local section directory. Empty section folders, local environment folders (such as `.myenv/`), and notebook/Python caches (`.ipynb_checkpoints/`, `__pycache__/`) are omitted. Git does not track empty folders; add files to a section before expecting it to appear on GitHub.

---

## 🧰 Tech Stack & Key Dependencies

The root `requirements.txt` manages the full learning environment, including:

| Category | Libraries (minimum versions in `requirements.txt`) |
| :--- | :--- |
| **Data & Numerical Computing** | `numpy>=2.5.5`, `pandas>=3.1.2`, `scipy>=1.18.1`, `openpyxl>=3.1.5` |
| **Machine Learning** | `scikit-learn>=1.10.0`, `joblib>=1.6.0` |
| **Visualization** | `matplotlib>=3.11.2`, `seaborn>=0.13.2`, `plotly>=7.2.0` |
| **Web, UI & Scraping** | `Streamlit>=1.69.0`, `Flask>=3.1.3`, `Jinja2>=3.1.6`, `requests>=2.34.2`, `beautifulsoup4>=4.15.0` |
| **Interactive Notebooks** | `jupyterlab>=4.7.0`, `notebook>=7.7.0`, `ipykernel>=7.4.0`, `ipython>=9.19.1` |

*(The `web app/` folder maintains its own minimal `requirements.txt` pinned specifically for deploying the Flask app.)*

---

## 🛠️ Local Environment Setup

### 1. Main Learning Workspace

1. **Create (if needed) and activate the virtual environment**:
   ```bash
   # Windows (PowerShell) — this workspace uses .myenv
   .\.myenv\Scripts\Activate.ps1

   # Linux / macOS
   source .myenv/bin/activate
   ```
   *(If setting up from scratch: `python -m venv .myenv` before activating.)*

2. **Install workspace dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch JupyterLab or Notebook**:
   ```bash
   jupyter lab
   ```

### 2. Running the FWI Flask Web App Locally

1. **Navigate to the web app directory**:
   ```bash
   cd "29_Steps By Step Project Implementation With LifeCycle OF ML Project/web app"
   ```
2. **Install app-specific dependencies** (recommended in its own virtual environment):
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1   # Windows PowerShell
   pip install -r requirements.txt
   ```
3. **Run the Flask server**:
   ```bash
   python application.py
   ```
4. **Open in browser**: `http://127.0.0.1:5000/` (prediction form at `/predictdata`).

### 3. Running a Streamlit Example

From the repository root:

```bash
cd "19_Getting Started with Streamlit Web Framework"
streamlit run app.py
```

Streamlit will provide a local URL, usually `http://localhost:8501`. To try the widgets and CSV uploader, run `streamlit run widgets.py` instead.

---

## 📝 Notes & Conventions

- **Non-sequential, evolving repository:** I am not progressing through the course strictly in order. Folder prefixes follow the Udemy course section numbers. Empty section folders are local-only; they become visible to Git/GitHub when they contain files.
- **Original vs. personal notebooks:** Files containing `by_sir` or `+`-separated names are course reference notebooks/PDFs, while simpler filenames (e.g., `SVC.ipynb`, `SVR.ipynb`, `1_basic_linear_regression.ipynb`) are personal practice implementations.
- **Embedded sub-repo:** `29_Steps By Step Project Implementation With LifeCycle OF ML Project/web app/` contains its own standalone README, `requirements.txt`, and deployment setup for PythonAnywhere.
