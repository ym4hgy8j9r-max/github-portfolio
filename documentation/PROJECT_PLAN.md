# Cybersecurity Study Assistant – Project Plan

## 1. Problem Statement

Cybersecurity has a lot of different topics that can be difficult to understand, especially when learning something new. Sometimes finding a simple explanation takes more time than expected. I wanted to create a program that would make studying these topics a little easier.

The Cybersecurity Study Assistant lets users type in questions about cybersecurity and receive explanations from an AI model. The goal is to give students another way to review topics and learn at their own pace.

## 2. Project Objectives

The main goal of this project is to build a simple program that can help with studying cybersecurity.

Some things I wanted the program to do were:

- Let users type in their own questions.
- Provide explanations using AI.
- Allow more than one question during a session.
- Display helpful messages if something goes wrong.
- Keep the API key private instead of putting it directly in the code.
- Make the program easy to run through a command prompt or terminal.

## 3. Functional Requirements

The program needs to be able to:

- Accept questions about cybersecurity.
- Send those questions to the OpenAI API.
- Display the answers in the terminal.
- Let users continue asking questions.
- Allow users to exit when they are finished.
- Notify users if an API key is missing.
- Handle API and connection errors.

## 4. System Features

The program has a few main features that make it useful for studying.

- Users can ask questions about cybersecurity topics.
- AI generates explanations based on the questions entered.
- Users can ask multiple questions without restarting the program.
- The program displays error messages when the API key is missing or a request fails.
- The API key is stored as an environment variable instead of being written into the program.
- The application is intended for educational use and authorized cybersecurity practice.

## 5. Software Design

I decided to keep the design simple and use a command-line interface instead of building a full website or graphical application.

When the program starts, it displays a welcome message and asks the user to enter a question. The program then checks for the API key and sends the question to the OpenAI API. Once a response is received, it displays the answer in the terminal.

The user can continue asking questions until they decide to exit. I also included error handling so the program can display a message if the API key is missing or the request does not work.

## 6. Technology Stack

These are the main technologies used for the project:

- Python – Used to write the application.
- OpenAI API – Used to generate answers.
- GPT-4o-mini – The AI model used by the program.
- JSON – Used to handle API data.
- urllib – Used to send requests to the API.
- os – Used to access the API key.
- Git and GitHub – Used to save and manage project changes.
- Python unittest – Used to test parts of the application.

## 7. Development Timeline

I worked through the project in several stages:

1. **Planning:** Chose the Cybersecurity Study Assistant idea and decided what I wanted it to do.
2. **Requirements:** Listed the features and requirements for the application.
3. **Programming:** Worked on the Python code and connected it to the OpenAI API.
4. **Error handling:** Added messages for missing API keys and failed requests.
5. **Documentation:** Created the README, requirements file, and AI Usage Log.
6. **Testing:** Ran the program and performed three automated tests.
7. **GitHub:** Uploaded the project files and used commits to keep track of changes.
8. **Final review:** Organized the files and captured screenshots of the program and test results.

## Conclusion

Overall, this project gave me experience with using Python and connecting an application to an AI service. I also got to work with error handling, testing, and GitHub. There are still improvements I would like to make in the future, such as adding a graphical interface and including more cybersecurity study topics.