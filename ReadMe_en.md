
# Triage Assessment Tool

## Purpose

This application streamlines the testing and evaluation process of different Large Language Models (LLMs) for patient triage. It enables experimentation with various prompt types and implements folding validation to assess model performance in clinical scenarios.

## Technologies Used

- **Python**: The entire application is built in Python for simplicity and ease of use.
- **Streamlit**: Provides a straightforward user interface.
- **Modular Design**: Each module handles a specific task:
  - Reading patient information
  - Creating and storing prompts
  - Building prompts with patient data
  - Executing LLM queries
  - Evaluating model performance

*Note: The application is designed for study purposes and may not scale for production use.*

## Installation

1. Clone this repository:
	```pwsh
	git clone https://github.com/LuizHRF/triage_assessment_tool.git
	```
2. Navigate to the project folder:
	```pwsh
	cd triage_assessment_tool
	```
3. Install the required Python packages:
	```pwsh
	pip install -r requirements.txt
	```

## How to Use

1. **Upload Patient Data**: Import a CSV file containing patient information.
2. **Select Parameters**: Choose the desired settings for your evaluation.
3. **Run Main Function**: Start the assessment process.
4. **Manage Prompts**: View registered prompts or create new ones as needed.

### Launching

To launch the application, run:
```pwsh
streamlit run Interface/Root.py
```

Then, follow the instructions in the web interface to upload your data and start the evaluation.

## Disclaimer

This tool was developed for academic study, including a final course paper and scientific initiation project.