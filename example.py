def gaps(files, accepting=True):
    required = {"LICENSE", "README.md"}
    if accepting:
        required.update(["CONTRIBUTING.md", "SECURITY.md"])
    return sorted(required.difference(files))


if __name__ == "__main__":
    assert gaps(["LICENSE","README.md"],False) == []
    assert gaps(["LICENSE","README.md"]) == ["CONTRIBUTING.md","SECURITY.md"]
    assert gaps([],False) == ["LICENSE","README.md"]
    print("All examples passed")
