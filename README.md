# Failure Agent

An AI-powered agent for analyzing test failures and providing intelligent insights.

## Overview

The Failure Agent automatically fetches failed test cases from the Ordino API and uses OpenAI to analyze and provide structured insights about test failures, including root cause analysis and possible solutions.

## Project Structure

```
failure_agent/
├── src/
│   ├── failure_agent.py      # Main entry point
│   ├── failure_analyzer.py   # Core analysis logic and API calls
│   ├── failure_dao.py        # Data access object for managing test cases
│   └── tests/                # Test files
├── pyproject.toml            # Project configuration
├── requirements.txt          # Python dependencies
└── .env                     # Environment variables (not in repo)
```

## Key Components

### failure_agent.py
Main application entry point that orchestrates the failure analysis process.

### failure_analyzer.py
- `get_project_id()`: Fetches project ID from Ordino API
- `get_failed_test_cases()`: Retrieves failed test cases for a project
- `analyze_failure_by_index()`: Main function to analyze specific failure

### failure_dao.py
Data access layer with the `FailureDAO` class for managing test case data.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create `.env` file with required API keys:
   ```
   ORDINO_API_KEY=your_ordino_api_key
   OPENAI_API_KEY=your_openai_api_key
   ```

3. Run the agent:
   ```bash
   python src/failure_agent.py
   ```

## Features

- ✅ Automatic test failure detection
- ✅ AI-powered root cause analysis  
- ✅ Structured failure reports
- ✅ Clean, production-ready code
- ✅ Proper error handling
