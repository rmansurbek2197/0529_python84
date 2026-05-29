class SleepAnalyzer:
    def __init__(self):
        self.sleep_data = []

    def add_sleep_data(self, date, hours_slept, quality):
        self.sleep_data.append({
            'date': date,
            'hours_slept': hours_slept,
            'quality': quality
        })

    def calculate_average_sleep(self):
        total_hours = sum(data['hours_slept'] for data in self.sleep_data)
        return total_hours / len(self.sleep_data)

    def calculate_average_quality(self):
        total_quality = sum(data['quality'] for data in self.sleep_data)
        return total_quality / len(self.sleep_data)

    def get_sleep_data_by_date(self, date):
        return [data for data in self.sleep_data if data['date'] == date]

    def get_sleep_data_by_quality(self, quality):
        return [data for data in self.sleep_data if data['quality'] == quality]

    def get_sleep_data_by_hours_slept(self, hours_slept):
        return [data for data in self.sleep_data if data['hours_slept'] == hours_slept]

class User:
    def __init__(self, name):
        self.name = name
        self.sleep_analyzer = SleepAnalyzer()

    def add_sleep_data(self, date, hours_slept, quality):
        self.sleep_analyzer.add_sleep_data(date, hours_slept, quality)

    def calculate_average_sleep(self):
        return self.sleep_analyzer.calculate_average_sleep()

    def calculate_average_quality(self):
        return self.sleep_analyzer.calculate_average_quality()

    def get_sleep_data_by_date(self, date):
        return self.sleep_analyzer.get_sleep_data_by_date(date)

    def get_sleep_data_by_quality(self, quality):
        return self.sleep_analyzer.get_sleep_data_by_quality(quality)

    def get_sleep_data_by_hours_slept(self, hours_slept):
        return self.sleep_analyzer.get_sleep_data_by_hours_slept(hours_slept)

def main():
    user1 = User('John')
    user1.add_sleep_data('2022-01-01', 8, 5)
    user1.add_sleep_data('2022-01-02', 7, 4)
    user1.add_sleep_data('2022-01-03', 9, 5)

    print(user1.calculate_average_sleep())
    print(user1.calculate_average_quality())
    print(user1.get_sleep_data_by_date('2022-01-01'))
    print(user1.get_sleep_data_by_quality(5))
    print(user1.get_sleep_data_by_hours_slept(8))

if __name__ == '__main__':
    main()