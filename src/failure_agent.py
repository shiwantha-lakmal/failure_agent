import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from failure_analyzer import analyze_failure_by_index

load_dotenv(override=True)

# Get failed test data
failed_test_0 = analyze_failure_by_index(0)
if not failed_test_0:
    print("No failed test found")
    exit(1)


openai_client = OpenAI()

request = json.dumps(failed_test_0, indent=2)
request += """

Convert the above test case data into the following JSON format:
{
  "test_case": "<simplified test case name>",
  "status": "<status>",
  "summary": "<one-liner problem statement for quick reasoning>",
  "failure_reason": "<brief summary of the error>",
  "test_steps": [
    "<extract individual steps from the error message>"
  ],
  "failed_step": "<specific test step that failed, mapping to human intent>",
  "file_path": "<file path>",
  "failed_function": "<failed step/function>",
  "stack_trace_location": {
    "page_object": "<page object method and line number>",
    "test_file": "<test file and line number>"
  },
  "analysisRequest": {
    "objective": "<identify the root cause of the test failure>",
    "possibleCauses": [
      "<list potential reasons for the failure based on error analysis>",
      "<consider timing issues, selector problems, data issues, etc.>"
    ]
  }
}

Requirements:
- Extract test steps from the error message
- Simplify the test case name (remove redundant parts)
- Create a concise one-liner summary for quick understanding
- Create a brief failure reason summary
- Parse stack trace to identify specific locations
- Identify the specific test step that failed (map to human-readable intent)
- Analyze the error to identify possible causes (timing, selectors, data, DOM changes)
- Return only the JSON object, no additional text"""

message = [{"role": "user", "content": request}]

try:
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=message
    )
    root_cause = response.choices[0].message.content
    print(root_cause)
except:
    print("OpenAI API error")
    exit(1)
