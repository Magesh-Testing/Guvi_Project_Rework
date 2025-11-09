# EdTech Platform Web Application 

Website Link: https://www.guvi.in/

## Test Objective
Launching Guvi website and testing start automation, login functionality and shutdown using pytest framework with a page object model POM Pattern. 
Here's a professional `README.md` template for the GitHub repository of a project titled **"Guvi"**.

---

# Guvi Site using pytest and Selenium

## Project Overview

This project is a test automation suite for an Guvi website, developed using `pytest` and `Selenium`. The main objective is to automate functional testing for various critical flows in Guvi application, such as user authentication, navigation, validation. By using `pytest` and `Selenium`, the suite ensures that the site operates as expected and offers a seamless experience to users.

## Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Setup and Installation](#setup-and-installation)
- [Running Tests](#running-tests)
- [Project Structure](#project-structure)

## Features

- **Automated Login Tests**: Verifies user login functionality, including positive and negative scenarios.
- **Dobby**: Ensures the visibility of Dobby assistant.
- **Signup through Login Page**: Checks Login in Signup.
- **Login through Signup Page**: Checks Signup in Login.

## Tech Stack

- **Programming Language**: Python
- **Test Framework**: pytest
- **Automation Tool**: Selenium WebDriver
- **Reporting**: pytest-html
- **Browser Compatibility**: Chrome, Firefox, and optionally, Edge
- **CI/CD Integration**: GitHub Actions

## Setup and Installation

To set up and run this project locally, follow these steps:

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Guvi_Project.git
   cd Guvi_Project
   ```

2. **Create a Virtual Environment** (optional but recommended):
   ```bash
   python3 -m venv env
   source env/bin/activate  # For Windows, use `env\Scripts\activate`
   ```

3. **Set Up Environment Variables**:
   - Create a `.env` file in the root directory to store sensitive information such as login credentials and URLs. Example:
     ```
     BASE_URL=https://example.com
     USER_EMAIL=test@example.com
     USER_PASSWORD=yourpassword
     ```

## Running Tests

To execute tests, use the following commands:

1. **Run All Tests**:
   ```bash
   pytest
   ```

2. **Generate HTML Report**:
   ```bash
   pytest --html=report.html
   ```

3. **Run Tests by Marker** (e.g., only "login" tests):
   ```bash
   pytest -m login
   ```

4. **Headless Browser Execution**:
   - You can set up tests to run in headless mode by configuring the `pytest.ini` file or directly in your test script.

## Project Structure

```
Guvi_Project/
├── pages/           	       		# Page Object Models for each page  
|      ├── homePage.py         		# Login tests
├── test_data/        	       		# Folder for data driven testing framework  
|      ├── user_credentials.xlsx        # Spreadsheet for valid and invalid credentials
├── .env                       		# Environment variables
├── test_guvi_project.py		# Testcase file
├── config.ini                 		# pytest configuration
├── conftest.py                		# Project dependencies
└── README.md                  		# Project documentation
```