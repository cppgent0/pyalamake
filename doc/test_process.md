# How to test pyalamake

See [Version Info](doc/version_info.md) for OS and Python information

## Test process

Run the following in order:

<ol>
<li><b>remove out directory</b></li>

This step ensures the output directory has no stale data in it.
It deletes the build_info.py file to ensure its content will be accurate.

```bash
./do_clean full   # to clean out venv and pycaches
./do_clean
```

<br/><li><b>run the do_install</b></li>

see doc/installation.md for first-time information
This step ensures additional utilities are installed correctly

```bash
./do_install full      # do this once and then periodically
./do_install
```

<br/><li><b>Check install</b></li>

```bash
./do_check
```

* **Expected**: no warnings or errors

<br/><li><b>run doxygen</b></li>

This step generates the low-level documentation

```bash
./do_doc
./do_check  # check Doxyfile content
```

* **Expected**: out/doxygen.txt is empty, has no warnings or errors
* **Expected**: out/app-name.pdf contains full low-level documentation

<br/><li><b>run static analysis</b></li>

This steps runs various python tests including PEP8 static analysis

```bash
./do_lint
```

* **Expected**: no warnings or errors to stdout/stderr

<br/><li><b>do_update</b></li>

This step updates any external modules

```bash
./do_update
```

* **Expected**: no warnings or errors to stdout/stderr

<br/><li><b>run app</b></li>

This step ensures that the app runs correctly

```bash
./doit
```

* **Expected**: lib/build_info file is generated
* **Expected**: build_info.py content shows correct versions, branch, commit SHA, etc.
* **Expected**: no failures or other warnings, PASSED only
* **Expected**: out/ver directory is created

<br/><li><b>run verification</b></li>

```bash
./do_ver   # must be done first to clear coverage
./do_ut
```

* **Expected**: out/ver/summary.pdf shows all requirements tested and passed
* **Expected**: out/ver directory is created
* **Expected**: out/coverage/index.html shows 94% or higher coverage

<br/><li><b>repeat these steps on the other OS platforms</b></li>

* **Expected**: all OS platforms should behave the same

</ol>
