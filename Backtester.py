class Backtest:
    def __init__(self, data , strategy_cls ,cash = 100000 ):
        self.data = data.reset_index(drop=True)
        self.strategy =  strategy_cls(self.data , cash= cash)
    
    def run(self):
        # part 1 : running the users init , setting indicators and stuff
        self.strategy.init()
        
        # part 2 : we will run the next for every data point
        for i in range(len(self.data)):
            self.strategy.i = i
            self.strategy.next()

        # liquidating any remaining position to wrap backtesting 
        if self.strategy.position > 0:
            price = self.data["close"].iloc[-1]
            self.strategy.cash += self.strategy.position * price
            self.strategy.trades.append((self.data["datetime"].iloc[-1] , "SELL" , float(price), float(self.strategy.cash) ))
            position = 0
        
        return {
            "final_value": self.strategy.cash,
            "trades": self.strategy.trades
        }