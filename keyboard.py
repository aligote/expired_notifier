# keyboard.py
def get_tariff_keyboard() -> dict:
    return {
        "inline_keyboard": [
            [{"text": "1 месяц - 250 рублей", "callback_data": "one_month"}],
            [{"text": "3 месяца - 650 рублей", "callback_data": "three_month"}],
            [{"text": "3 месяца (2 устройства) - 1090 рублей", "callback_data": "three_month_2"}],
            [{"text": "6 месяцев - 1190 рублей", "callback_data": "six_month"}],
            [{"text": "6 месяцев (2 устройства) - 2040 рублей", "callback_data": "six_month_2"}],
            [{"text": "12 месяцев - 2190 рублей", "callback_data": "twelve_month"}],
            [{"text": "12 месяцев (2 устройства) - 3360 рублей", "callback_data": "twelve_month_2"}],
            [{"text": "Назад", "callback_data": "return_back"}]
        ]
    }
