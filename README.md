# Academic Research Network (ARN) Ontology

## Introduction

The Academic Research Network (ARN) is a semantic framework designed to bridge the gap between aspiring researchers and the academic community. The ontology structures the messy reality of academia into a machine-readable knowledge graph, where research interests evolve, labs span multiple departments, and expertise is inherited through collaboration.

## Problem Statement

For undergraduates and postgraduates, the path to higher studies is hindered by massive information fragmentation:

- **Search Fatigue**: Students must manually crawl dozens of university websites to find labs, professors, alumni networks, and verify research interests
- **Lack of Semantic Depth**: Traditional databases cannot model complex relationships like "Professor A is an expert in a sub-field of a lab's focus"
- **Relationship Complexity**: Calculating "indirect" relationships (e.g., finding second-degree collaborators) is nearly impossible in standard databases

ARN solves this by providing a semantically meaningful structure where relationships are inferred, not just stored.

## Setup & Configuration

### Prerequisites
- Python 3.8+
- Apache Jena Fuseki Server running locally
- Git configured with user credentials

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd Academic_Research_Network_Ontology
   ```

2. **Configure Git (if not already done):**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

3. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ensure Fuseki Server is running:**
   
   **Start Fuseki Server (Windows Command Prompt):**
   ```cmd
   cd path\to\apache-jena-fuseki
   fuseki-server
   ```
   
   - Verify it's running at `http://localhost:3030`
   - Load the `ProfessorsKG` dataset by uploading `ProfessorsOntology.ttl` through the Fuseki web UI

5. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

The app will open at `http://localhost:8501`

## Features

- Query academic relationships through competency questions
- Explore professor expertise and collaborations
- Discover research institutions and their research output
- Identify potential supervisors and research opportunities

## Project Structure

- `app.py` - Streamlit web interface
- `queries.json` - Pre-defined SPARQL competency questions
- `requirements.txt` - Python dependencies
- `ProfessorsOntology.ttl` - The define ontology (Using Protege)

---

*Developed for Semantic Web Mini Project 2026*
