class Evaluation:

    def __init__(self):
        self.total_searches = 0
        self.successful_searches = 0
        self.failed_searches = 0

    def success(self):
        self.total_searches += 1
        self.successful_searches += 1

    def failure(self):
        self.total_searches += 1
        self.failed_searches += 1

    def report(self):

        if self.total_searches == 0:
            accuracy = 0
        else:
            accuracy = (
                self.successful_searches / self.total_searches
            ) * 100

        return {
            "Total Searches": self.total_searches,
            "Successful Searches": self.successful_searches,
            "Failed Searches": self.failed_searches,
            "Accuracy": round(accuracy, 2)
        }