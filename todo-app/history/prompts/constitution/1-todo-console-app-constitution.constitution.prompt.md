---
id: 1
title: "Todo Console App Constitution"
stage: constitution
date_iso: "2025-12-16"
surface: "agent"
model: "default"
feature: "none"
branch: "main"
user: "user"
command: "/sp.constitution"
labels:
  - "constitution"
  - "todo-app"
  - "specification"
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - "history/prompts/constitution/1-todo-console-app-constitution.constitution.prompt.md"
tests_yaml: []
prompt_text: |
  /sp.constitution  Create an AGENTS.md constitution file for my Phase I Todo Console App.

  ## Project Details
  - Python 3.13+ console application
  - In-memory todo list (no database)
  - 5 features: Add, Delete, Update, View, Mark Complete tasks

  ## Constitution Requirements

  Write a comprehensive AGENTS.md that includes:

  ### 1. Project Purpose
  Brief description of this Phase I console app

  ### 2. Core Principles
  - Spec-Driven Development (no code without specs)
  - Simplicity and readability
  - Type safety (type hints required)
  - Error handling
  - User-friendly messages

  ### 3. Technical Constraints
  - Python 3.13+
  - Standard library only
  - In-memory storage (list)
  - No external dependencies

  ### 4. Task Data Model
  Define the Task structure:
  - id (int, auto-increment)
  - title (str, 1-200 chars, required)
  - description (str or None, max 1000 chars)
  - completed (bool, default False)
  - created_at (datetime)
  - updated_at (datetime or None)

  ### 5. Code Standards
  - Type hints on all functions
  - Docstrings required
  - Snake_case naming
  - Functions under 50 lines
  - Clear error messages

  ### 6. Project Structure
response_text: |
  Created a comprehensive constitution file for the Todo Console App at .specify/memory/constitution.md with the following sections:
  
  1. Project Purpose - Describes the Python 3.13+ console application with in-memory todo list
  2. Core Principles - Defined 5 core principles: Spec-Driven Development, Simplicity and Readability, Type Safety, Comprehensive Error Handling, and User-Friendly Experience
  3. Technical Constraints - Specified Python 3.13+, standard library only, in-memory storage, no external dependencies
  4. Task Data Model - Defined the Task structure with id, title, description, completed, created_at, and updated_at fields
  5. Code Standards - Documented requirements for type hints, docstrings, naming conventions, function length, and error messages
  6. Project Structure - Outlined the organization with separation of concerns
outcome: "Successfully created the constitution file at .specify/memory/constitution.md with all required sections and guidelines for the Todo Console App project."
evaluation: "The constitution file has been created with all requested sections and follows the template structure. All requirements from the user have been addressed."
---
