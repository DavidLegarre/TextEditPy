class CLIMenu:
    def run(self):
        self.__loop()

    def __loop(self):
        while True:
            option = input("Select 1 option: o) Open, r) read, e) exit:\n")

            match option.lower():
                case "o":
                    print("opening")
                case "r":
                    print("read")
                case "e":
                    print("break")
                    break
                case _:
                    raise ValueError("wrong key")
