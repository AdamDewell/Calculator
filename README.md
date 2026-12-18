Description:
This project extends the original calculator to include error detection, automated tests are run with results and error messages saved in dedicated output files with error information, further more advanced tests with negatives and whitespaces aswell as smoke checks and more added to the GitHub CI.


Acceptance:
- Supports addition, subtraction, multiplication and division
- Accepts negatives and decimal numbers
- Allows for whitespace in inputs
- Handles errors and produces a relevent message
- Handles divison by zero
- Handles invalid numbers and unknown operations


Software Needed:
- Ubuntu 24.04.3
- Python 3.12.3
- pytest
- Git
- Docker
- Podman 4.9.3


Setup instructions:
-First clone repository -   git clone https://github.com/AdamDewell/Calculator.git
                            cd Calculator

-Create/Activate python -   python3 -m venv .venv
                            source .venv/bin/activate

-Install the test dependencies - python -m pip install -r requirements-dev.txt


Run tests and process CSV batches:
-Run shared test script - ./scripts/check.sh

-Create output directory - mkdir -p output

-Run the batch - python3 batch_runner.py data/normal.csv output/normal-results.csv

-Run mixed batch - python3 batch_runner.py data/mixed.csv output/mixed-results.csv


Pre-commit hook set up:
-Create hook - nano .git/hooks/pre-commit

-Add content - #!/bin/sh
               ./scripts/check.sh

-Make executable - chmod +x .git/hooks/pre-commit


Build and run container:
-Build container image - docker build -t calculator-batch:latest .

-Run normal batch - docker run --rm -v "$PWD/output:/app/output" calculator-batch:latest python batch_runner.py /app/data/normal.csv /app/output/normal-results.csv

-Run mixed batch - docker run --rm -v "$PWD/output:/app/output" calculator-batch:latest python batch_runner.py /app/data/mixed.csv /app/output/mixed-results.csv


Add container smoke check:
-Build container image - docker build -t calculator:ci .

-Run smoke check - ./scripts/smoke_check.sh


Release Notes:
- Extended the original calculator code to account for whitespace in batch calculator

- Batch calcualtor has been tested and works for negative and deciaml numbers - proven via test_batch_calculator

- Added error messages when a specific error is made such as division by zero

- Added automatic tests via scripts which also automatically run before git commits

- Added a shared test script and local pre-commit hook

- Added GitHub CI automated checks for example a container smoke test

- Added batch execution

- Added docker container build


Reuse acknowledgments:
- Certain files and code was supplied by the coursework such as the batch_runner.py file which was used aswell as my original calculator.py file which i was updating before the coursework has begun, I extended the supplied codes however didnt extend my own calculator code from before the coursework. I used resources such as pytest and github as required by the brief. I also used the internet at times when stuck on certain errors mainly geeksforgeeks.


AI acknowledgment:
- ChatGPT was used at times to help me understand specific tasks or if I was very stuck on a certain error - theres were noramlly errors I was having with using the virtual machine on my own personal laptop.
