# Backend

This is a FastAPI backend built with SQLModel and data wrangling Python libraries.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-cc0000?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E42464?style=for-the-badge&logo=pydantic&logoColor=white)
![Jupyter Notebooks](https://img.shields.io/badge/Jupyter_Notebooks-f37626?style=for-the-badge&logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-f7931e?style=for-the-badge&logo=scikit-learn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📚 Table of Contents

- [1. Getting Started](#-1-getting-started)
    - [1.1. Set a Virtual Environment](#-11-set-a-virtual-environment)
    - [1.2. Installation](#-12-installation)
    - [1.3. Set Environment Variables](#-13-set-environment-variables)
- [2. Running the Application](#️-2-running-the-application)
    - [2.1. Development Mode](#-21-development-mode)
    - [2.2. Production Mode](#-22-production-mode)
    - [2.3. API Endpoints Overview](#-23-api-endpoints-overview)
    - [2.4. Populate Database (If needed)](#-24-populate-database-if-needed)
- [3. Deployment](#-3-deployment)
- [4. Project Structure](#️-4-project-structure)
- [5. Data Sources](#-5-data-sources)

## 🚀 1. Getting Started

### 📁 1.1. Set a Virtual Environment

For more detailed info about virtual environments, [click here](https://fastapi.tiangolo.com/virtual-environments/#create-a-virtual-environment).

**1.** Create a virtual environment with `venv`:

```bash
python -m venv .venv
```

If the default Python command is `py` instead of `python`, use this instead:

```bash
py -m venv .venv
```

> 💡 **Note:** You only need to do this once — or whenever you want to start from scratch.

**2.** Activate the virtual environment.

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

> 💡 **Note:** If you need it, you can close this mode writing `deactivate` in the terminal.

**3.** (Optional) Check that the virtual environment is active.

On Windows PowerShell:

```powershell
Get-Command python
```

On Linux, macOS or Windows Bash:

```bash
which python
```

If it shows the python binary at `.venv\Scripts\python` inside the project, then it worked.

### 📦 1.2. Installation

**1.** Upgrade `pip`. 

Make sure the virtual environment is active, and then run:

```bash
python -m pip install --upgrade pip
```

**2.** Install packages.

Do this once when installing or upgrading the packages the project needs:

```bash
pip install -r requirements.txt
```

If something goes wrong during installation, `pip` will usually display helpful error messages to guide you in troubleshooting the problem.

### 🌱 1.3. Set Environment Variables

**1.** Copy the example file `.env.example` to create your own `.env` file inside the `api` folder.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On Linux, macOS or Windows Bash:

```bash
cp .env.example .env
```

Alternatively, you can manually create a `.env` file there.

**2.** Open the `.env` file and add the necessary environment variables. Replace the placeholders according to your preferences and information.

```bash
SECRET_KEY=your-strong-secret-key-for-authentication
JWT_SIGNING_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DB_INITIAL_POPULATION_SECRET=your-strong-secret-for-initial-population
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=biotadashDB
DB_ECHO=False
```

> 💡 **Notes:**
> - You can generate a strong, random `SECRET KEY` with `openssl rand -hex 32` (if you have OpenSSL installed), or alternatively with Python: `python -c "import secrets; print(secrets.token_hex(32))"`
> - You can adjust `JWT_SIGNING_ALGORITHM` and `ACCESS_TOKEN_EXPIRE_MINUTES` according to your security and session requirements.
> - `DB_INITIAL_POPULATION_SECRET` acts as a password required to initialize the database. This is especially important if the database starts empty.
> - Make sure to set your relational database connection parameters: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`, and `POSTGRES_DB`.
> - `DB_ECHO` controls whether all database operations are logged. Set it to `True` (case-insensitive) to enable logging.

**3.** Save the file and ensure that, when you run the server later, no warnings appear on the console with the format:
`Warning: <VARIABLE> environment variable not set.`

## ⚙️ 2. Running the Application

For more info with a full example from the FastAPI documentation, [click here](https://fastapi.tiangolo.com/#example).

### 💻 2.1. Development Mode

Make sure the virtual environment is active, and then start the development server:

```bash
fastapi dev main.py
```

The server will run at http://127.0.0.1:8000/

The interactive API documentation will be at http://127.0.0.1:8000/docs

The alternative API documentation will be at http://127.0.0.1:8000/redoc

If the database is empty or not populated, go to [this section](#-23-populate-database-if-needed)

### 🛠️ 2.2. Production Mode

Make sure the virtual environment is active, and then start the production server:

```bash
fastapi run main.py
```

The server will run at http://0.0.0.0:8000/

The interactive API documentation will be at http://0.0.0.0:8000/docs

The alternative API documentation will be at http://0.0.0.0:8000/redoc

If the database is empty or not populated, go to [this section](#-23-populate-database-if-needed)

### 🔗 2.3. API Endpoints Overview

Here is a preview of the available API endpoints provided by the application:

![Endpoints](../docs/assets/endpoints.png)

### 🐘 2.4. Populate Database (If needed)

You can trigger the initial data population by sending a request to the following endpoint. Do not forget to send your own `DB_INITIAL_POPULATION_SECRET`: 

**Development mode:** http://127.0.0.1:8000/database/load-initial-data?secret=your-strong-secret-for-initial-population

**Production mode:** http://0.0.0.0:8000/database/load-initial-data?secret=your-strong-secret-for-initial-population

Alternatively, you can use FastAPI’s interactive documentation at `/docs`.

![Load initial data endpoint](../docs/assets/load-initial-data.png)

> 💡 **Note:** This process takes between 3 and 4 minutes. To confirm it completed successfully, check the logs for the message: `Database populated successfully`.

## 🐋 3. Deployment

> ⚠️ **Warning:** This will only build the application without establishing a database connection or populating data. To handle those tasks, use Docker Compose as provided in the repository folder.

The containerized application can be deployed to any platform that supports Docker.

To build using Docker:

```bash
docker build -t bio-api .
```

Then, run the container:

```bash
docker run -p 8000:80 --env-file .env --name bio-api-container bio-api
```

The app will run on port 8000.

## 🗃️ 4. Project Structure

Each main responsibility of the backend is grouped into a dedicated package or folder:

```text
api/
├── controllers/               # Routers as controllers
│   └── auth/                  # Authentication dependencies and logic
├── data_ingestion/            # Load curated data into the database
├── data_processing/           # Load, transform and enrich raw data
│   ├── data/                  # 📄 Raw or intermediate data files (plain text or CSV files)
│   └── exploration_notebooks/ # 🔬 Jupyter notebooks for EDA and validation of each data file
├── entities/                  # Models representing database tables
│   ├── dimensions/            # Models for dimension tables
│   └── fact_tables/           # Models for fact tables
├── persistence/               # Database setup, session management and engine config
├── repositories/              # Custom query logic and data access layer
│   ├── dimensions/            # Repositories for dimension tables
│   └── fact_tables/           # Repositories for fact tables
├── services/                  # Business logic and higher-level orchestration
├── .env.example               # Example environment file with all required variables
├── main.py                    # FastAPI application entry point
├── README.md                  # You are here
└── requirements.txt           # Python dependencies
```

## 🧾 5. Data Sources

De la Cuesta-Zuluaga, J., Corrales-Agudelo, V., Velásquez-Mejía, E. P., Carmona, J. A.,
Abad, J. M., & Escobar, J. S. (2018). Gut microbiota is associated with obesity
and cardiometabolic disease in a population in the midst of Westernization.
_Scientific Reports_, 8, 11356. https://doi.org/10.1038/s41598-018-29687-x

Escobar, J. S. (2018). Westernization [GitHub repository]. _GitHub_. https://github.com/jsescobar/westernization/tree/master/files

García-Vega,  ́A. S., Corrales-Agudelo, V., Reyes, A., & Escobar, J. S. (2020). Diet Quality, Food Groups and Nutrients Associated with the Gut Microbiota in a Nonwestern Population. Nutrients, 12(10), 2938. https://doi.org/10.3390/nu12102938

National Center for Biotechnology Information (NCBI). BioProject PRJNA417579. _BioProject_. https://www.ncbi.nlm.nih.gov/bioproject/?term=PRJNA417579

