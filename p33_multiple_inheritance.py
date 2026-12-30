class Writer:
    def write(self):
        print("Writing notes.")


class Speaker:
    def speak(self):
        print("Explaining the notes.")


class Presenter(Writer, Speaker):
    pass


presenter = Presenter()
presenter.write()
presenter.speak()
