# DIY 04 · School club sign-in

**Weak passwords** · HTML, CSS, JavaScript and Python 3

> Run only on 127.0.0.1 with fictional data. Keep the lab separate from the exam site and stop it after the demo.

## 1. Build

Build a sign-up form and a sign-in page for one made-up club member. Use a temporary local account, a masked password field and a standard password-hashing library. Never save or log the plain password.

## 2. First version

The first registration form accepts even a very short password. The account can sign in successfully with that weak choice.

## 3. Reproduce the problem

Register the fictional member with a throwaway four-character test value and sign in once. Record the fact that registration succeeded. Keep the value out of screenshots and reports.

## 4. Fix

Check the password on the server before creating the account. For this single-factor exercise require at least 15 characters, allow spaces and reject a short local list of common choices. Show a helpful sign-up message.

## 5. Verify

The short choice and a long example on your blocked list are refused. A fresh test passphrase works. A wrong sign-in returns one generic error. Delete the temporary account after the demo.

## 6. Hand in

Submit your source files, a short README with the local run command and evidence of the same test before and after the fix. Explain which check now prevents the failure.

[Reference](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html#implement-proper-password-strength-controls)
