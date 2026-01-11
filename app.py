""" File for App class """


class App:
    """ Generic console app """

    def __init__(self, name: str):
        self.name = name

    def show_name(self):
        """ This method is called on the first iteration of the program """

        print("-" * 50)
        print(f"{self.name:^50}")
        print("-" * 50)

    def run(self):
        """ Runs the application """

        self.show_name()
