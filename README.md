# password-reset-demo

A small password-reset service with one real bug, for testing AuraFix.

## Run the tests

```
pip install -r requirements.txt
python -m pytest
```

Some tests fail on purpose until the bug is fixed.

## The bug report

Password reset links keep working long after they should expire. A link issued
with a 15-minute lifetime still lets you reset the password 30 minutes later.
