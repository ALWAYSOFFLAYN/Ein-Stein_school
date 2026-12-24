# DIY 01 · Bookshop search

**SQL injection** · HTML, CSS, JavaScript and Python 3 + sqlite3

> Run only on 127.0.0.1 with fictional data. Keep the lab separate from the exam site and stop it after the demo.

## 1. Build

Make a page with a surname field, a Search button and a list of matching books. Use Python’s sqlite3 with a temporary in-memory catalogue. Include authors Chen and O'Brien. Use a straight apostrophe.

## 2. First version

In the first version, the search mixes the typed surname with the SQL instructions. The punctuation in a valid name can change how the database reads the query.

## 3. Reproduce the problem

Search for Chen, then O'Brien. Both authors have one book. Record the missing result or controlled error for the second name. Keep the error message on screen generic. A failed search is a clue, so also point out where data and instructions got mixed.

## 4. Fix

Keep the SQL statement fixed. Bind the surname separately with a ? placeholder and a one-item tuple. Preserve legitimate punctuation.

## 5. Verify

Chen and O'Brien each return exactly their own book. A surname absent from the catalogue returns an empty list. Show that the same query structure is used for all three searches.

## 6. Hand in

Submit your source files, a short README with the local run command and evidence of the same test before and after the fix. Explain which check now prevents the failure.

[Reference](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
