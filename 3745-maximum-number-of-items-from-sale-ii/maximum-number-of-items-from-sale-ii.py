class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        min_price = min(price for _, price in items)
        max_factor = max(factor for factor, _ in items)

        freq = [0] * (max_factor + 1)
        for factor, _ in items:
            freq[factor] += 1

        for f in range(1, max_factor + 1):
            if freq[f]:
                for mult in range(2 * f, max_factor + 1, f):
                    freq[f] += freq[mult]

        bonus_by_price = defaultdict(int)
        for factor, price in items:
            max_bonuses = freq[factor] - 1
            if max_bonuses > 0 and price <= 2 * min_price:
                bonus_by_price[price] += max_bonuses

        total_items = 0
        for price in sorted(bonus_by_price):
            available = bonus_by_price[price]
            take = min(available, budget // price)
            total_items += 2 * take
            budget -= take * price

        total_items += budget // min_price
        return total_items