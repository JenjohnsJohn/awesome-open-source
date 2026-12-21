# Awesome Open Source

Review the contributor path before publishing a project.

## Decision

A minimal launch needs usage and licensing information. A project inviting patches also benefits from contribution steps and a private reporting route. Read each file after checking its presence.

## Reading path

1. [Plan a launch](https://opensource.guide/starting-a-project/)
2. [Maintain a project](https://opensource.guide/best-practices/)
3. [Test the contributor experience](https://opensource.guide/how-to-contribute/)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def gaps(files, accepting=True):
    required = {"LICENSE", "README.md"}
    if accepting:
        required.update(["CONTRIBUTING.md", "SECURITY.md"])
    return sorted(required.difference(files))

assert gaps(["LICENSE","README.md"],False) == []
assert gaps(["LICENSE","README.md"]) == ["CONTRIBUTING.md","SECURITY.md"]
assert gaps([],False) == ["LICENSE","README.md"]
```

## Limitations

Root-level filenames only. A complete inventory cannot establish the quality or legal effect of a document. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
