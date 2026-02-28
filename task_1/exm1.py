class Array_cal():
    def __init__(self,arr):
        self.n=len(arr)
        self.arr = arr
    def sum(self):
        s=0
        for i in self.arr:
            s+=i    
        return s
    def mul(self):
        m=1
        for i in self.arr:
            m*=i    
        return m
    def avg(self):
        s=0
        for i in self.arr:
            s+=i    
        return s/self.n
    
    def max(self):
        m=self.arr[0]
        for i in self.arr:
            if i>m:
                m=i
        return m
    
    def min(self):
        m=self.arr[0]
        for i in self.arr:
            if i<m:
                m=i
        return m
    
    def max_index(self):        
        return self.arr.index(self.max())
    
    def sort(self):
        for i in range(self.n):
            for j in range(0,self.n-i-1):
                if self.arr[j]>self.arr[j+1]:
                    self.arr[j],self.arr[j+1]=self.arr[j+1],self.arr[j]
        return self.arr
    def neg_and_pos_num(self):
        neg,pos=0,0
        for i in self.arr:
            if i<0:
                neg+=1
            elif i>0:
                pos+=1
        return neg,pos
    
    def per_k(self,k):
        new_arr=[0]*self.n
        for i in range(self.n):
                new_arr[(i+k)%self.n]=self.arr[i]
        return new_arr
    
    def nex_k(self,k):
        new_arr=[0]*self.n
        for i in range(self.n):
                new_arr[(self.n-k+i)%self.n]=self.arr[i] 
        return new_arr
    
    def reverse(self):
        return self.arr[::-1]

    def K_game(self,k):
        new_arr=list(range(1,self.n+1))
        win=None
        n=0
        while new_arr:
            n=(n+k-1)%len(new_arr)
            win=new_arr.pop(n)
        return win
    
a=Array_cal([1,2,3,4,5,6])
print(a.sum())
print(a.mul())
print(a.avg())
print(a.max())
print(a.min())
print(a.max_index())
print(a.sort())
print(a.neg_and_pos_num())
print(a.per_k(3))
print(a.nex_k(3))
print(a.reverse())
print(a.K_game(3))