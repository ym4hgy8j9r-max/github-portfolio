# AI-Assisted Development Prompt Log

This log documents how AI assistance was used during the development and refinement of the Cybersecurity Study Assistant. Each entry summarizes the prompt, AI response, student review or refinement, and resulting implementation.

## Prompt 1: Project Planning
**Prompt:** Help me plan a simple Python cybersecurity study assistant that uses an AI API to answer cybersecurity questions for educational purposes.

**AI Response:** Suggested a command-line application that accepts questions, sends them to an AI API, displays responses, and provides clear setup instructions.

**Student Modifications/Refinements:** Kept the project as a command-line program to make it manageable and focused on the assignment requirements.

**Final Implementation:** A Python command-line Cybersecurity Study Assistant.

## Prompt 2: API Implementation
**Prompt:** Help implement a Python program that sends a user's cybersecurity question to the OpenAI API and prints the response.

**AI Response:** Provided an example of making an API request and displaying the generated response.

**Student Modifications/Refinements:** Used the existing project structure and adapted the example to the program's input and output flow.

**Final Implementation:** The application sends user questions to the AI API and displays answers in the terminal.

## Prompt 3: Error Handling
**Prompt:** What error handling should a Python application include when it relies on an API?

**AI Response:** Recommended handling missing credentials, connection problems, and unsuccessful API responses.

**Student Modifications/Refinements:** Applied error handling relevant to the application's API request and setup.

**Final Implementation:** The program displays messages for missing API keys and API or connection errors.

## Prompt 4: Code Review
**Prompt:** Review the structure of a small Python command-line AI application and suggest ways to make the code easier to maintain.

**AI Response:** Recommended keeping the program simple, using clear variable names, and organizing the request and user-input flow.

**Student Modifications/Refinements:** Reviewed suggestions and retained a straightforward structure appropriate for the project's size.

**Final Implementation:** The application uses a simple, readable command-line flow.

## Prompt 5: Safety and Educational Scope
**Prompt:** Help define a safe educational scope for a cybersecurity study assistant that answers cybersecurity questions.

**AI Response:** Suggested emphasizing learning, defensive cybersecurity, and authorized lab environments.

**Student Modifications/Refinements:** Kept the assistant focused on educational explanations and authorized practice.

**Final Implementation:** The program's prompt emphasizes educational cybersecurity and safe, authorized use.

## Prompt 6: Testing Strategy
**Prompt:** Suggest test cases for a Python command-line application that uses an AI API.

**AI Response:** Suggested testing ordinary questions, multiple questions in one session, exiting the program, missing credentials, and API failures.

**Student Modifications/Refinements:** Used these cases as a checklist while testing the program's expected behavior.

**Final Implementation:** Testing focuses on input, response display, exit behavior, missing API credentials, and error handling.

## Prompt 7: Documentation Improvement
**Prompt:** What sections should a README include to help users install and run a small Python AI application?

**AI Response:** Recommended an overview, features, installation, usage examples, screenshots, technologies, and future improvements.

**Student Modifications/Refinements:** Organized the README to cover the project, setup, example questions, screenshots, and planned enhancements.

**Final Implementation:** The README includes project information and instructions for running the assistant, along with screenshots and future enhancements sections.

## Prompt 8: Requirements Analysis
**Prompt:** Help identify functional and non-functional requirements for a simple AI-powered cybersecurity study assistant.

**AI Response:** Suggested requirements covering question input, AI responses, multiple questions, error handling, usability, credential protection, and educational scope.

**Student Modifications/Refinements:** Selected requirements that fit the existing application and documented assumptions and limitations.

**Final Implementation:** Added a `requirements.md` file documenting requirements, assumptions, scope, technologies, and limitations.

## Prompt 9: Security Review
**Prompt:** Review basic security considerations for a Python application that uses an AI API key.

**AI Response:** Recommended avoiding hard-coded secrets, using environment variables, and being careful when sharing or committing credentials.

**Student Modifications/Refinements:** Followed the environment-variable approach for the API key and reviewed the project files for credential handling.

**Final Implementation:** The application reads the API key from an environment variable rather than embedding it in the source code.

## Prompt 10: Future Development
**Prompt:** Suggest realistic future improvements for a command-line cybersecurity study assistant.

**AI Response:** Suggested a graphical interface, expanded topics, improved response formatting, additional educational resources, and improved testing.

**Student Modifications/Refinements:** Selected enhancements that could be added later without expanding the current project beyond its scope.

**Final Implementation:** Documented potential improvements in the README's Future Enhancements section.

---

**Note:** This log is a summary of AI-assisted development activities. Review and adjust each entry so it accurately reflects the prompts, responses, decisions, and work actually completed for the project before submitting.
