def get_greetings():
    """Returns hello world and hi"""
    return ["hello world", "hi"]


if __name__ == "__main__":
    greetings = get_greetings()
    for greeting in greetings:
        print(greeting)
