# DIY 05 · The missing admin button

**Access control** · HTML, CSS, JavaScript and Python 3

> Run only on 127.0.0.1 with fictional data. Keep the lab separate from the exam site and stop it after the demo.

## 1. Build

Create a club site with a guest page and a read-only admin panel showing a fictional draft announcement. Use two test sessions with roles held in Python. Add a local robots.txt that asks crawlers to skip the panel.

## 2. First version

The first version hides the menu link from guests and lists the panel in robots.txt. The server does not check the session role when returning the draft.

## 3. Reproduce the problem

Add a local test that requests the known panel route once with each test session. Record whether the guest receives the same draft as the administrator. Use only your own fictional page.

## 4. Fix

Check the role on the server for both the panel and its data on every request. Deny by default. Keep the crawler rule separate from the permission check.

## 5. Verify

The admin sees the draft. The guest receives 403 without the draft. A signed-out visitor also gets no draft. Removing robots.txt changes none of these results.

## 6. Hand in

Submit your source files, a short README with the local run command and evidence of the same test before and after the fix. Explain which check now prevents the failure.

[Reference](https://www.rfc-editor.org/rfc/rfc9309.html#section-3)
