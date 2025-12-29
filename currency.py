class Exchange:
    def __init__(self):
        self.rate = {}


    def convert(self, currency, target_symbol):
        pair = (currency.symbol, target_symbol)
        rate = self.rate[pair]
        currency_new = Currency(currency.amount * rate, target_symbol)
        return currency_new


    def set_rate(self, s_from, s_to, rate):
        self.rate[(s_from, s_to)] = rate


            
class currency:
    UAH = "UAH"
    USD = "USD"


class Currency:
    def __init__(self, amount=0, symbol=currency.UAH):
        self.amount = amount
        self.symbol = symbol

    def to_string(self):
        return f'{self.amount:.2f} {self.symbol}'

    def __str__(self):
        return self.to_string()


a = Currency(100, currency.USD)
print(a)   


ex = Exchange()
ex.set_rate("USD", "UAH", 42)
c = ex.convert(a, currency.UAH)
print(c)