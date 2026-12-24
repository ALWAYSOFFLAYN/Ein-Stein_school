# DIY 02 · A gallery with a boundary

**Path traversal** · HTML, CSS, JavaScript and Python 3

> Run only on 127.0.0.1 with fictional data. Keep the lab separate from the exam site and stop it after the demo.

## 1. Build

Make a gallery with a breadcrumb trail, an Up button and a preview. Use an imaginary folder tree in a Python dictionary. Put two postcards in Gallery and one pretend staff note beside Gallery. Use no real files.

## 2. First version

In the first version, moving up from Gallery leaves the permitted folder. The preview trusts the selected location without checking that it belongs to Gallery.

## 3. Reproduce the problem

Start inside Gallery. Move up once at its top level with the test control. Record whether the pretend staff note becomes visible. The viewer should stay inside Gallery.

## 4. Fix

Have Python accept only IDs from the public postcard list. Check the ID for every preview request. Disable Up at the top level and reject selections outside the list on the server.

## 5. Verify

Both postcards still open. Moving up at the boundary stays in Gallery. A local test for an unknown or staff-only ID is refused and the response contains no note.

## 6. Hand in

Submit your source files, a short README with the local run command and evidence of the same test before and after the fix. Explain which check now prevents the failure.

[Reference](https://docs.python.org/3/library/pathlib.html#pure-paths)
