class RepositoryAnalytics:
    def __init__(self, df):
        self.df = df

    def total_repositories(self):
        return len(self.df)

    def average_value(self, column):
        return round(self.df[column].mean(), 2)

    def highest_value(self, column):
        return self.df[column].max()

    def average_by_category(self, category, column):
        return self.df.groupby(category)[column].mean()