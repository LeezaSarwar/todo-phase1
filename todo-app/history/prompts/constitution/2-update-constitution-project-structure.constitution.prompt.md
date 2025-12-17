---
id: 2
title: "Update Constitution Project Structure"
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
  - "structure"
  - "ui-standards"
  - "testing"
  - "agent-rules"
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - "history/prompts/constitution/2-update-constitution-project-structure.constitution.prompt.md"
tests_yaml: []
prompt_text: |
  /sp.constitution 
  ### 6. Project Structure
  src/
  main.py          # Menu and UI
  task_manager.py  # CRUD operations
  models.py        # Task dataclass
  utils.py         # Validation helpers

  ### 7. UI Standards
  Menu format with numbered options
  Clear prompts and confirmations
  Error messages prefixed with "Error: "
  Success messages with checkmark ✓

  ### 8. Testing Approach
  Manual testing of all features
  Test valid and invalid inputs
  Test edge cases

  ### 9. Agent Rules
  What agents MUST do:
  - Read AGENTS.md first
  - Follow all standards
  - Include type hints
  - Write docstrings

  What agents MUST NOT do:
  - Generate code without specs
  - Skip validation
  - Ignore errors
response_text: |
  Updated the constitution file at .specify/memory/constitution.md to include additional sections:
  
  6. Detailed Project Structure showing the file layout with specific responsibilities
  7. UI Standards defining menu format, prompts, error message prefixes, and success indicators
  8. Testing Approach outlining manual testing requirements
  9. Agent Rules specifying what agents must and must not do when developing
  
  Version has been incremented from 1.0.0 to 1.1.0 to reflect the addition of these new sections.
outcome: "Successfully updated the constitution file with detailed project structure, UI standards, testing approach, and agent rules."
evaluation: "The constitution file has been updated to include all requested sections with specific details. The version has been properly incremented and the sync impact report reflects the changes made."
---
