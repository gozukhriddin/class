class Supermarket:
    def __init__(self, items,prices):
        self.items=items
        self.prices=prices
    def per_dey_sum(self,sold_items):
        sum=0
        for inx,i in enumerate(sold_items):
            sum+=self.prices[inx]*i
        return sum
    def per_quntity_item(self,sold_items):
        for inx,i in enumerate(sold_items):
            self.items[inx]-=i
        return self.items
a=Supermarket([110,46,67,74,89],[1000,2000,3000,4000,5000])
print(a.per_dey_sum([10,20,30,40,50]))
print(a.per_quntity_item([10,20,30,40,50]))



    