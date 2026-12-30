
# AI-Powered Enterprise Document Evaluation System

## Project Overview

This project builds an AI-powered enterprise document assistant
using Retrieval-Augmented Generation (RAG).

The system answers employee questions using company policy documents
and evaluates answer quality using an LLM-as-a-Judge approach.

## Objectives

- Build a document-based question-answering system.
- Retrieve relevant information using semantic search.
- Generate grounded answers using a local LLM.
- Evaluate correctness and faithfulness.
- Test whether the system abstains when information is unavailable.
- Analyse evaluation results using Python, Pandas and SQL.

## Technologies Used

- Python
- Pandas
- NumPy
- Sentence Transformers
- FAISS
- Ollama
- Qwen 2.5
- SQLite
- Matplotlib

## Project Architecture

1. Load enterprise policy documents.
2. Clean and split documents into chunks.
3. Generate text embeddings.
4. Store embeddings in FAISS.
5. Retrieve relevant document chunks.
6. Generate answers using Qwen through Ollama.
7. Evaluate answers using an LLM judge.
8. Analyse correctness, faithfulness and abstention.
9. Save reports and visualisations.

## Evaluation Dataset

The prototype benchmark contains:

- 15 total questions
- 10 answerable questions
- 5 unanswerable questions

## Preliminary Evaluation Results

- Answerable response rate: 100%
- Correct abstention rate: 100%
- Average LLM-judge correctness: 5/5
- Average LLM-judge faithfulness: 5/5

These are preliminary results from a small test dataset.
The same local LLM generates and judges answers, so independent
human validation is required.

## Project Structure

```text
AI_Enterprise_Document_Evaluation/
|
|-- data/
|   |-- documents/
|   |-- evaluation/
|
|-- notebooks/
|   |-- 01_document_processing.ipynb
|
|-- results/
|
|-- README.md
