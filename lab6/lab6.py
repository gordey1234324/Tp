
import logging
import unittest
from decimal import Decimal
from unittest.mock import patch
log = logging.getLogger()


class BankAccount:
    def __init__(self, accN: str, balans: float = 0.0):
        self.accN = accN
        self._balans = Decimal(str(balans))
        if not self._balans.is_finite() or self._balans < 0:
            raise ValueError("неправильный начальный баланс")

    @staticmethod

    def _positive_amount(amount: float) -> Decimal:
        value = Decimal(str(amount))
        if not value.is_finite() or value <= 0:
            raise ValueError("сумма должна быть >0")
        return value

    def deposit(self, amount: float) -> None:
        self._balans += self._positive_amount(amount)
        log.info("пополнение %s на %s", self.accN, amount)

    def withdraw(self, amount: float) -> None:
        value = self._positive_amount(amount)
        if value > self._balans:
            raise ValueError("Insufficient funds")
        self._balans -= value
        log.info("снятие с счёта %s на %s", self.accN, amount)

    def getBalance(self) -> float:
        return float(self._balans)


class BankAccountTests(unittest.TestCase):
    def test_create_account(self):
        self.assertEqual(BankAccount("A").getBalance(), 0.0)
        acc = BankAccount("B", 25.5)
        self.assertEqual(acc.accN, "B")
        self.assertEqual(acc.getBalance(), 25.5)

    def test_invalid_initial_balance(self):
        for balans in (-1, float("nan"), float("inf")):
            with self.subTest(balans=balans), self.assertRaises(ValueError):
                BankAccount("A", balans)

    def test_deposit(self):
        acc = BankAccount("A", 100)
        acc.deposit(20.5)
        self.assertEqual(acc.getBalance(), 120.5)

    def test_withdraw(self):
        acc = BankAccount("A", 100)
        acc.withdraw(25)
        self.assertEqual(acc.getBalance(), 75)
        acc.withdraw(75)
        self.assertEqual(acc.getBalance(), 0)

    def test_insufficient_funds(self):
        acc = BankAccount("A", 50)
        with self.assertRaisesRegex(ValueError, "^Insufficient funds$"):
            acc.withdraw(51)
        self.assertEqual(acc.getBalance(), 50)

    def test_invalid_amounts(self):
        acc = BankAccount("A", 50)
        for operation in (acc.deposit, acc.withdraw):
            for amount in (0, -1, float("inf"), float("nan")):
                with self.subTest(method=operation.__name__, amount=amount):
                    with self.assertRaises(ValueError):
                        operation(amount)
                    self.assertEqual(acc.getBalance(), 50)

    def test_balance_after_operations(self):
        acc = BankAccount("A")
        acc.deposit(0.1)
        acc.deposit(0.2)
        acc.withdraw(0.3)
        self.assertEqual(acc.getBalance(), 0.0)

    def test_transaction_log(self):
        acc = BankAccount("A", 10)
        with patch.object(log, "info") as mock_info:
            acc.deposit(5)
            mock_info.assert_called_once_with("пополнение %s на %s", "A", 5)
            mock_info.reset_mock()
            acc.withdraw(3)
            mock_info.assert_called_once_with("снятие с счёта %s на %s", "A", 3)
            mock_info.reset_mock()
            with self.assertRaises(ValueError):
                acc.withdraw(100)
            mock_info.assert_not_called()
unittest.main(verbosity=2)