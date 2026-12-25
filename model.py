def cash_after(growth, months=12, cash=3000000, burn=180000):
    if growth <= -1 or months < 0 or cash < 0 or burn <= 0:
        raise ValueError("Invalid inputs")
    return max(0,cash-sum(burn*(1+growth)**m for m in range(months)))

def scenarios():
    return [cash_after(g)/1000 for g in [-.03,-.01,0,.01,.03]]

if __name__ == "__main__":
    print(scenarios())
