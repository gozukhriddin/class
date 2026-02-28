class Bank():
    def __init__(self, kridit, precent):
        self.kridit = kridit
        self.precent = precent
    def per_year_sum(self):
        sum=0
        for inx,k in enumerate(self.kridit):
            sum+=k*(self.precent[inx]/100)
        return sum
a=Bank([1000,2000,3000],[10,20,30])
print(a.per_year_sum())