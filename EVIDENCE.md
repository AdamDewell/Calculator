# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

<<<<<<< HEAD

- Starting commit:
  . 806f557f8fef481fe6ab25d27f8ffd7f91311eb5

- Reused lab files, tests and examples: 
  . calculator.py
  . calculator_test.py

- Feature branch and PR:
  . Branch: coursework
  . Pull request: Not created yet

- Self-review: 
  . The changes to batch_calculator worked as intended with the valid tests reporting successsfully and the errors reported with the appropriate response based on the exact error.
=======
806f557f8fef481fe6ab25d27f8ffd7f91311eb5
m
- Starting commit: [hash before coursework changes]
- Reused lab files, tests and examples: [identify and acknowledge]
- Feature branch and PR: [name, URL and saved PR file in evidence/]
- Self-review: [what you checked in the diff and the outcome]
>>>>>>> origin/main

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

<<<<<<< HEAD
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
=======
- Requirement and retained test: [R number, test file/function]
- Expected result and actual failure: [your explanation]
- Before/fix commits: [hashes]
- Failing/passing local runs: [commands, outcomes and saved log paths]
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
- CI diagnosis: [event, runner, job, failed step and useful log message]
- Cause and implementation fix: [explain what changed and why]
>>>>>>> origin/main

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

<<<<<<< HEAD
- Native normal/mixed runs:
  . Command: python3 batch_runner.py data/mixed.csv mixed-results.csv
  . Output: evidence/mixed-output.txt
  . Error file: evidence/mixed-errors.txt
  . Results: mixed-results.csv

- Container build/run commands and image tag: [README reference or commands]

- Input/output transfer: [how files enter and leave the container]

- Mixed-run interpretation: [summary, one error and later successful records]
  . Summary: Mixed batch had 8 calculation records. All 8 were processed with 4 calculations succeeding and 4 failing.
  . Error: An error occured at record 2 returning "DIVISION_BY_ZERO". This is because 9 was divided by 0 however divison by 0 is not a valid calculation so the runner recorded an error
  . Later Successful: After record 2 failed the runner continued processing, record 3 (multiplication) worked successfully, record 6 (division) also worked successful even with a decimal value as the answer.

=======
- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
>>>>>>> origin/main
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
