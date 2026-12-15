class WeekDayError(Exception):
    pass


class Weeker:
    __days = ['Pzt', 'Sal', 'Çrş', 'Prş', 'Cum', 'Cts', 'Paz']

    def __init__(self, day):
        if day not in self.__days:
            raise WeekDayError

        self.__day = self.__days.index(day)

    def __str__(self):
        return self.__days[self.__day]

    def add_days(self, n):
        self.__day = (self.__day + n) % 7

    def subtract_days(self, n):
        self.__day = (self.__day - n) % 7


try:
    weekday = Weeker('Pzt')
    print(weekday)

    weekday.add_days(15)
    print(weekday)

    weekday.subtract_days(23)
    print(weekday)

    weekday = Weeker('Pazartesi')

except WeekDayError:
    print("Üzgünüm sana bu şekilde hizmet edemem.")
