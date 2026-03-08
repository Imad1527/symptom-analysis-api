# Symptom Analysis API

## Overview

The Symptom Analysis API is a simple backend service that analyzes a user's symptom description and classifies it into a relevant medical category. Based on the predicted category, the API also recommends the appropriate type of doctor.

The goal of this project is to demonstrate how basic Natural Language Processing (NLP) techniques can be used to interpret user-provided symptom descriptions and map them to medical specialties.

This project was built as part of a technical assignment to showcase backend API development, NLP-based classification, and clean project architecture.

---

## Features

* Accepts symptom descriptions through a REST API
* Classifies symptoms into a medical category using NLP
* Recommends the appropriate doctor specialization
* Interactive API documentation using Swagger UI
* Containerized using Docker for easy deployment
* Simple and clean backend architecture

---

## Example

### Request

POST `/analyze`

```json
{
  "text": "I have chest pain"
}
```

### Response

```json
{
  "category": "cardiology",
  "doctor": "Cardiologist"
}
```

---

## Technologies Used

### Programming Language

* Python

### Backend Framework

* FastAPI

### Machine Learning / NLP

* Scikit-learn
* TF-IDF Vectorization
* Logistic Regression Classifier

### Data Handling

* JSON for storing training symptom data

### API Documentation

* FastAPI Swagger UI

### Containerization

* Docker

### Development Tools

* Uvicorn (ASGI server)
* Virtual Environment (venv)

---

## Project Structure

```
symptom-analysis-api
│
├── app
│   ├── main.py
│   ├── classifier.py
│   ├── schemas.py
│   └── model.py
│
├── data
│   └── symptoms.json
│
├── Dockerfile
├── requirements.txt
└── README.md
```

### File Description

**main.py**
Defines the FastAPI application and API endpoints.

**classifier.py**
Implements the NLP-based classification logic using TF-IDF and Logistic Regression.

**schemas.py**
Defines request schemas using Pydantic models.

**model.py**
Contains the mapping between medical categories and recommended doctors.

**symptoms.json**
Dataset containing example symptoms mapped to medical categories.

---

## How the System Works

1. A user sends a symptom description to the `/analyze` endpoint.
2. The input text is converted into numerical features using **TF-IDF vectorization**.
3. A **Logistic Regression model** predicts the most relevant medical category.
4. The predicted category is mapped to a doctor specialization.
5. The API returns the category and doctor recommendation.

---

## Running the Project Locally

### 1. Clone the Repository

```
git clone <your-repository-link>
cd symptom-analysis-api
```

### 2. Create a Virtual Environment

```
python -m venv venv
```

### 3. Activate the Environment

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

### 4. Install Dependencies

```
pip install -r requirements.txt
```

### 5. Run the API Server

```
uvicorn app.main:app --reload
```

The API will start at:

```
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI automatically generates interactive documentation.

Open:

```
http://127.0.0.1:8000/docs
```

You can test the API directly from this interface.

---

## Running with Docker

### Build the Docker Image

```
docker build -t symptom-api .
```

### Run the Container

```
docker run -p 8000:8000 symptom-api
```

The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Future Improvements

Some possible improvements to this system include:

* Using larger medical datasets for better classification accuracy
* Implementing semantic similarity using embeddings
* Adding authentication for API access
* Deploying the API using cloud services
* Building a simple frontend interface for user interaction

---

## Conclusion

This project demonstrates how a simple NLP pipeline can be integrated into a backend API to perform symptom classification and doctor recommendation. The system is designed to be lightweight, easy to run, and easy to extend with more advanced AI techniques in the future.
