# Project Scope: AI-Powered Data Analytics Assistant

**Author:** Mayomi Latasha
**Date:** 2 December 2026

## 1. Purpose

This project builds an AI-powered application that lets people ask questions about a structured dataset in plain English. The application gives accurate answers that show where they came from, so users do not need to write SQL.

The first version uses the Brazilian E-Commerce Public Dataset by Olist to build and test the core features. The application combines data engineering, SQL querying, document retrieval (RAG) and a pretrained large language model (LLM). Together these interpret a question, find the right information, do the calculation and explain the result.

## 2. Intended users

**Main user:** a business owner or analyst who wants quick answers about their orders, sales and deliveries without writing SQL.

**Also useful for:** students, researchers and data enthusiasts who want to explore a dataset without advanced technical skills.

## 3. Example questions

Each question has one clear answer, so the assistant can be tested against it. The definitions below say exactly what each question means.

### Numbers questions (answered by running SQL on the data)

1. **How many orders were placed in total?**
   Count every order, whatever its status. Expected answer from my exploration: 99,441.
2. **What percentage of delivered orders arrived after the estimated delivery date?**
   Use delivered orders that have a delivery date. Expected answer from my exploration: 6.8%.
3. **Which product categories earned the most revenue?**
   Revenue is the sum of item prices, without shipping costs. Count delivered orders only. Show category names in English using the translation table.
4. **What is the average value of a delivered order?**
   Order value is the total of the item prices in that order, without shipping costs.
5. **Which Brazilian states have the most customers?**
   Count unique customers using `customer_unique_id`, not `customer_id`, because `customer_id` changes with every order.
6. **What is the average review score?**
   Use the reviews table.
7. **Which payment method is used most often?**
   Use the payments table.

### Document questions (answered from supporting text)

8. **What does each order status mean?**
   The answer comes from a short document I write for this project.
9. **What is the difference between the estimated and the actual delivery date?**
10. **What data does the dataset contain, and how are its tables linked?**

### Questions the assistant should decline

11. **What will sales be next month?**
    The first version does not predict, so it should say so clearly and not guess.

## 4. Out of scope for the 12-week build

These will not be built during this project:

- Changing, deleting or adding records. The database is read-only.
- Running any SQL a user types in, or giving users direct access to the database.
- Training a large language model from scratch. The project uses pretrained models.
- Answering questions that need information that is not in the dataset or its supporting documents.

## 5. Data

- **Dataset:** Brazilian E-Commerce Public Dataset by Olist (Kaggle).
- **Licence:** CC BY-NC-SA 4.0.
- **Changes made:** The data is cleaned, checked and turned into analysis-ready tables.
- **Storage:** DuckDB and Parquet.
- **Supporting documents:** The dataset description, a data dictionary and short notes I write about the tables, statuses and definitions.
- **Use:** Non-commercial, for learning and my portfolio. The original dataset is credited and my changes are stated.
