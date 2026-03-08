class AC:
    def make_cool(self):
        pass
    def make_hot(self):
        pass
    def rl_wind(self):
        pass
class Meide(AC):
    def make_cool(self):
        print('美的制冷')
    def make_hot(self):
        print('美的制热')
    def rl_wind(self):
        print('美的左右摆风')
if __name__ == '__main__':
    m = Meide()
    m.make_cool()
    m.make_hot()