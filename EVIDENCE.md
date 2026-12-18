# Coursework evidence

## 1. Starting point and Git review


- Starting commit:
  . 806f557f8fef481fe6ab25d27f8ffd7f91311eb5

- Reused lab files, tests and examples:
  . calculator.py
  . calculator_test.py

- Feature branch and PR:
  . Branch: coursework
  . Pull request: https://github.com/AdamDewell/Calculator/pull/4

- Pull request evidence:
  . evidence/PullRequest.png
  . evidence/MergeComplete.png

- Self-review:
  . The changes to batch_calculator worked as intended with the valid tests reporting successsfully and the errors reported with the appropriate response based on the exact error.

## 2. Test failure, diagnosis and fix

- Requirement and retained test:
  . R1 - R3
  . Test file: test_batch_calculator.py
  . Test function: test_process_calculation

- Expected result and actual failure:
  . Expected: process_calculation("add", "7", "5")
  . Return ("OK", 12, "")
  . Actual: NotImplementedError

- Before/fix commits:
  . Before commit - 180dacc172da425518ca20f68d2c01be2d30343b
  . Fix commit - 7d3009172f740a531f1b8731173ca86859ecee65

- Failing/passing local runs:
  . Command: python -m pytest -v
  . Failing: The test failed before I fixed process_calculation, expected ("OK", 12, "") but the function did not return the expected result.
  . Passing: After fixing process_calculation, I ran the same command again and the test passed.
  . Saved logs: evidence/fix-commit.txt
                evidence/local-before.txt

- Failing/passing CI runs:
  . Failed CI URL: https://github.com/AdamDewell/Calculator/actions/runs/45414365289
  . Passed CI URL: https://github.com/AdamDewell/Calculator/actions/runs/48358969602
  . Saved files: evidence/BeforeFixScreenshot.png
                 evidence/FixScreenshot.png

- CI diagnosis:
  . Workflow: Calculator CI
  . Run: Add test for missing batch addition v5
  . Event: Push
  . Branch: coursework
  . Commit: 3661212
  . Status: Failed
  . Duration: 13 seconds
  . Failed step: tests (exit code 1)

- Cause and implementation fix:
  . Cause: The code in the batch calclator didnt work and called NotImplementedError
  . Implementation fix: Updated process_calculation function in batch_calcualtor.py to validate inputs and return expected results.

## 3. Repeatable checks and local hook

- Common check script:
  . Script: scripts/check.sh
  . Invocation used locally: ./scripts/check.sh
  . Invocation used in CI: "./scripts/check.sh" in ".github/workflows/ci.yml"


- Prerequisites and hook installation:
  . Activate the python envirnoment: source /opt/python-venv/sccm-4910/bin/activate
  . Local hook created at .git/hooks/pre-commit
  . Make executabe: chmod +x .git/hooks/pre-commit
  . Hook runs: ./scripts/check.sh

- Blocked commit attempt:
  . Base commit: e6724876ced514b5ffd2de38361a9cd01da889c7
  . Working-tree state: Changed one of the functions in test_batch_calculator so that one of   the tests would fail.
  . Attempted command: git commit -m "Pre commit hook test fail"
  . Result: The pre-commit hook ran the tests nd failed and then blocked the git commit
  . Evidence: evidence/Hook-result-fail-test.png (screenshot)

- Permitted commit after the fix:
  . Fixed the function that wasnt working before in test_batch_calculator.py
  . Ran the command: git commit -m "Pre commit hook test fix after fail"
  . Result: The pre-commit hook ran the tests which all passed and the commit was allowed.
  . Evidence: evidence/Hook-test-fix.png (screenshot)

- Hook limitations and independent CI checks:
  . The pre-commit hook is stored in ".git/hooks/pre-commit" so it isnt shared automatically when the repository is cloned, it runs the test scripts on my computer but it may not on other devices.

## 4. Native and container batch runs

- Native normal/mixed runs:
  . Mixed Command: python3 batch_runner.py data/mixed.csv mixed-results.csv
  . M Output: evidence/mixed-output.txt
  . M Error file: evidence/mixed-errors.txt
  . M Results: mixed-results.csv
  . Normal Command: python3 batch_runner.py data/normal.csv normal-results.csv
  . N Result: 6 tests, 6 passed, 0 failed
  . N Output: "output/normal-reults.csv"
  . N Saved output: evidence/normal-output.txt

- Container build/run commands and image tag:
  . Container build command: docker build -t calculator-batch:latest .
  . Image tag: calculator-batch:latest
  . Run commands: docker run --rm -v "$PWD/output:/app/output" calculator-batch:latest python batch_runner.py /app/data/normal.csv /app/output/normal-results.csv

- Saved container evidence:
  . evidence/docker-build-run-output.png

  + docker run --rm -v "$PWD/output:/app/output" calculator-batch:latest python batch_runner.py /app/data/mixed.csv /app/output/mixed-results.csv


- Input/output transfer:
  . Input CSV files were copied into /app/data/ when the image was built. The output folder was mounted at /app/output making the generated CSV results available outside the container.

- Mixed-run interpretation:
  . Summary: Mixed batch had 8 calculation records. All 8 were processed with 4 calculations succeeding and 4 failing.
  . One error: An error occured at record 2 returning "DIVISION_BY_ZERO". This is because 9 was divided by 0 however divison by 0 is not a valid calculation so the runner recorded an error
  . Later Successful: After record 2 failed the runner continued processing, record 3 (multiplication) worked successfully, record 6 (division) also worked successful even with a decimal value as the answer.

- Python version and Docker environment:
  . OS: Ubuntu 24.04.3 LTS
  . Python 3.12.3
  . Container software: Podman 4.9.3

- Dockerfile main instructions:
  . FROM: selects the python base image
  . WORKDIR: sets the working directory in the image
  . COPY: copies the pyhton files into the image
  . CMD: sets the default command.


## 5. Container checks in CI during development

- Checked-out source commit and CI run:
  . Hash: 69a898139dade430a36e4eb5587ea750e0d0a2b2
  . URL: https://github.com/AdamDewell/Calculator/actions/runs/50192815949

- Saved CI evidence:
  . CI job log: evidence/logs_135656140709/tests/5_Run the tests.txt
  . Smoke-test success screenshot: evidence/smoke-check-success.png

- Test gate, image build and smoke-test outcomes:
  . The CI workflow ran "./scripts/check.sh" with all 15 tests passing it then built the container image "calculator:ci" the smoke check ran the three records in "data/smoke.csv" with all 3 tests passing.

- Smoke fixture and expected-output check:
  . Smoke test uses "data/smoke.csv" as the input and compares "output/smoke-results.csv" to "data/smoke-expected.csv" the comparison checks all three records give the expected results.

- Failure handling:
  . The workflow uses a test script so that if a test fails the script stops the CI and the smoke-check uses set -e to also stop if a command fail. It also uses "diff --strip-trailing-cr -u" to compare actual and expected files, ignoring whitespace after lines, failing the CI if they dont match.

## 6. Reproduction notes

- Development checkout commit:
  . 69a898139dade430a36e4eb5587ea750e0d0a2b2

- Documented setup and commands tried:
  . Refrenced README.md for project set ups and for doing tests, such as "docker build -t calculator-batch:latest ." or "source /opt/pyhton-venv/sccm-4910/bin/activate"

- Outcome and any limitations:
  . The container was bilt and ran succesfully, the batch_calculator tests all passed and before commiting the tests are automatically run with the scripts to stop errors and the smoke checks compare the expected with actual results and stops if there isnt a match. In testing this all worked and my final commit passed all the checks and was able to run on GitHub.
