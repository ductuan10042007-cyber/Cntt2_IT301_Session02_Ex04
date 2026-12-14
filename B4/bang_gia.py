def top_prices(prices, k):
    ranked = sorted(prices, reverse=True)
    return ranked[:k]


def average_price(prices):
    if len(prices) == 0:
        return None

    total = 0

    for p in prices:
        total += p

    return total / len(prices)


def cheapest_after_discount(prices, percent):
    cheapest = None

    for p in prices:
        discounted = p * (100 - percent) // 100

        if cheapest is None or discounted < cheapest:
            cheapest = discounted

    return cheapest


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 459000, 189000]

    print("Giá niêm yết:", prices)
    print("3 giá cao nhất:", top_prices(prices, 3))
    print("Giá niêm yết sau khi lập top:", prices)
    print("Giá trung bình:", average_price(prices))
    print("Rẻ nhất sau khi giảm 10%:", cheapest_after_discount(prices, 10))
    print("Giá niêm yết sau khi tính giảm giá:", prices)
    print("Giá trung bình của gian hàng mới:", average_price([]))