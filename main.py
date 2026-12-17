"""lowb-lite: 极简 AI 订阅卡网比价 Demo（模拟数据，无网络请求）"""
import random
from dataclasses import dataclass
from datetime import date, timedelta

random.seed(42)

SHOPS = ["shop-a", "shop-b", "shop-c"]
PRODUCTS = {
    "ChatGPT Plus": 20.0,
    "Claude Pro": 20.0,
    "Cursor Pro": 20.0,
    "Gemini Advanced": 20.0,
}


@dataclass
class Offer:
    shop: str
    product: str
    price: float
    in_stock: bool
    seen: date


def fetch_offers(today):
    offers = []
    for product, base in PRODUCTS.items():
        for shop in SHOPS:
            if random.random() < 0.15:
                continue
            price = round(base * random.uniform(0.55, 1.15), 2)
            offers.append(Offer(shop, product, price, random.random() > 0.2, today))
    return offers


def lowest_per_product(offers):
    best = {}
    for o in offers:
        if not o.in_stock:
            continue
        if o.product not in best or o.price < best[o.product].price:
            best[o.product] = o
    return best


def price_history(days=90):
    today = date.today()
    return {today - timedelta(days=i): fetch_offers(today) for i in range(days)}


def main():
    today = date.today()
    offers = fetch_offers(today)
    print(f"[lowb-lite] {today} 抓到 {len(offers)} 条报价 / {len(SHOPS)} 个卡网")
    best = lowest_per_product(offers)
    print("\n== 当前最低有货价 ==")
    for product in PRODUCTS:
        o = best.get(product)
        print(f"{product:<18}{o.price:>8.2f} USD @ {o.shop}" if o else f"{product:<18}  缺货")

    hist = price_history()
    print("\n== 90 天价格区间 ==")
    for product in PRODUCTS:
        prices = [o.price for day in hist.values() for o in day if o.product == product and o.in_stock]
        if prices:
            print(f"{product:<18}min={min(prices):.2f} avg={sum(prices)/len(prices):.2f} max={max(prices):.2f}")


if __name__ == "__main__":
    main()
