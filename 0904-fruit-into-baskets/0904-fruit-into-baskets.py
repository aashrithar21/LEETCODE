class Solution(object):
    def totalFruit(self, fruits):
        l = 0 
        total = 0
        result = 0
        basket = { }
        for r in range(len(fruits)):
            basket[fruits[r]] = basket.get(fruits[r] , 0) + 1
            total += 1
            while len(basket) > 2 :
                basket[fruits[l]] -= 1
                total -= 1
                if basket[fruits[l]] == 0:
                    basket.pop(fruits[l])
                l += 1

            result = max(result , total)     
        return result

            

        

        