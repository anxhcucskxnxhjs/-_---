class Deal:
    def __init__(self, value):
        self.held = value
        self.wallets = {"client": 0, "worker": 0}
        self.state = "reserved"

    def dispute(self):
        if self.state != "reserved":
            raise ValueError("Нет активного резерва")
        self.state = "disputed"

    def resolve(self, role, recipient):
        if role != "arbiter" or self.state != "disputed":
            raise ValueError("Решение отклонено")
        self.wallets[recipient] += self.held
        self.held = 0
        self.state = "closed"

for recipient in ("worker", "client"):
    d = Deal(3000)
    d.dispute()
    assert d.state == "disputed" and d.held == 3000
    print("Открыт спор, резерв:", d.held)
    try:
        d.resolve("client", recipient)
    except ValueError:
        assert d.held == 3000
        print("Решение заказчика отклонено")
    d.resolve("arbiter", recipient)
    assert d.wallets[recipient] == 3000 and d.held == 0
    print(recipient, d.wallets, "резерв:", d.held)
    try:
        d.resolve("arbiter", recipient)
    except ValueError:
        assert d.wallets[recipient] == 3000
        print("Повторная выплата отклонена")
