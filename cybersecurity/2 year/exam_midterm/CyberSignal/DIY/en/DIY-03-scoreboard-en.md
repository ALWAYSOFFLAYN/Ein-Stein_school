# DIY 03 · Three lights, one score

**Client-side trust** · HTML, CSS, JavaScript and Python 3

> Run only on 127.0.0.1 with fictional data. Keep the lab separate from the exam site and stop it after the demo.

## 1. Build

Build a three-round game. Each round lights one of three buttons. A correct click earns one point. Add a score display and a small leaderboard for a fictional player.

## 2. First version

In the first version, the browser sends its final score as plain text in a POST request. Python accepts that number without checking the rounds.

## 3. Reproduce the problem

Play three rounds and score two points. Add a local test mode that accidentally reports the maximum of three for the same play. If the leaderboard shows three, capture the mismatch. Both numbers are in range.

## 4. Fix

Let Python remember each round’s target, accept one choice per round and calculate the final score. A round can be counted only once. The browser only displays the total returned by Python.

## 5. Verify

Two correct clicks always give two points, even with the test mode on. Submitting the last round twice gives no extra point. A perfect run still earns three.

## 6. Hand in

Submit your source files, a short README with the local run command and evidence of the same test before and after the fix. Explain which check now prevents the failure.

[Reference](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html)
