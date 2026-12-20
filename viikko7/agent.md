**Report:**
- The agent came up with a working solution, I ensured that by giving clear and direct prompts, describing what exactly needs to be done, a planning session made this even easier; and also by testing the application and running tests myself.
- My guidance was only needed mostly to explain any new changes to be made before any new implementation step.
- The tests were comprehensive enough for a simple application like this
- The code produced by AI was pretty understandable, the architecture was clear and orderly. Besides adding competely new files like in /templates and /tests, the agent stuck to the original code logic, mostly adding onto it.
- The agent followed the prompt file mostly, I ensured that by going through its review and asking it to check itself after the fact. Overall: the code review was substantially compliant, but minor wording and strict no-file-modification concerns reduce it to mostly, not fully, compliant. Some findings from the review:
    - Debug server with debug=True: a security risk.
    - Legacy improved-AI class duplicates game logic.
    - Games are stored in a global in-memory dictionary: scalability and    concurrency issues.
    - Tests miss invalid inputs and several error cases.
    The findings are relevant to security, design, and test coverage.
- I learned how to use AI agents more efficiently, use its tools to better the project's logic, UI and tests, and how to review the project using /katselmointi. 