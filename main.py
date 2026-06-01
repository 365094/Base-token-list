tokens = [
    {
        "name": "Ethereum",
        "symbol": "ETH",
        "address": "native",
        "category": "Native token"
    },
    {
        "name": "USD Coin",
        "symbol": "USDC",
        "address": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
        "category": "Stablecoin"
    },
    {
        "name": "Brett",
        "symbol": "BRETT",
        "address": "0x532f27101965dd16442E59d40670FaF5eBB142E4",
        "category": "Meme coin"
    }
]


def main():
    print("=== Base Token List ===")
    for token in tokens:
        print(f"{token['symbol']} - {token['category']} - {token['address']}")


if __name__ == "__main__":
    main()
