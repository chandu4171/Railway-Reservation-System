
class RailwaySystem:

    def __init__(self):
        self.trains = []

    def add_train(self, train):
        self.trains.append(train)

    def search_trains(self, source, destination):

        found = False

        for train in self.trains:

            if (train.source.lower() == source.lower() and
                    train.destination.lower() == destination.lower()):

                train.display_train_details()
                found = True

        if not found:
            print("No trains available for this route.")
