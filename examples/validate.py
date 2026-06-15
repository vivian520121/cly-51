# 自动生成的数字校验函数
import re


def validate_age(value):
    """校验age: 0 ~ 150"""
    pattern = r"^(([0-9])|([1-9][0-9]{1})|(1(([0-4][0-9]{1})|(50))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 150.0


def validate_port(value):
    """校验port: 1 ~ 65535"""
    pattern = r"^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|((1(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))|([1-5][0-9]{4})|(6(([0-4][0-9]{3})|(5(([0-4][0-9]{2})|(5(([0-2][0-9]{1})|(3[0-5])))))))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 65535.0


def validate_percent(value):
    """校验percent: 0.0 ~ 100.0"""
    pattern = r"^(((([1-9])|((1[0-9])|([1-8][0-9]{1})|(9[0-9])))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(100(\.0{1,2})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 100.0


def validate_price(value):
    """校验price: 0.0 ~ 999999.99"""
    pattern = r"^(((([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|([1-9][0-9]{4})|((1(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))))|([1-8][0-9]{5})|(9(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))))))))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(999999\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 999999.99


def validate_score(value):
    """校验score: 0.0 ~ 10.0"""
    pattern = r"^((([1-9])(\.[0-9]{1,1})?)|(0(\.[0-9]{1,1})?)|(10(\.0{1,1})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 10.0


def validate_quantity(value):
    """校验quantity: 1 ~ 9999"""
    pattern = r"^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|((1(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))|([1-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 9999.0


def validate_discount(value):
    """校验discount: 0.0 ~ 0.99"""
    pattern = r"^((0\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 0.99


def validate_weight(value):
    """校验weight: 0.01 ~ 999.99"""
    pattern = r"^(((([1-9])|([1-9][0-9]{1})|((1(([0-8][0-9]{1})|(9[0-9])))|([1-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))(\.[0-9]{1,2})?)|(0\.(([0-8][0-9]{1})|(9[0-9])))|(999\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.01 <= num <= 999.99


def validate_year(value):
    """校验year: 1900 ~ 2100"""
    pattern = r"^((1(9(([0-8][0-9]{1})|(9[0-9]))))|(1[0-9]{3})|(2((0[0-9]{2})|(100))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1900.0 <= num <= 2100.0


def validate_month(value):
    """校验month: 1 ~ 12"""
    pattern = r"^(([1-9])|(1[0-2]))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 12.0


def validate_day(value):
    """校验day: 1 ~ 31"""
    pattern = r"^(([1-9])|((1[0-9])|([1-2][0-9]{1})|(3[01])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 31.0


def validate_hour(value):
    """校验hour: 0 ~ 23"""
    pattern = r"^(([0-9])|((1[0-9])|(1[0-9]{1})|(2[0-3])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 23.0


def validate_minute(value):
    """校验minute: 0 ~ 59"""
    pattern = r"^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 59.0


def validate_second(value):
    """校验second: 0 ~ 59"""
    pattern = r"^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 59.0


def validate_latitude(value):
    """校验latitude: -90.0 ~ 90.0"""
    pattern = r"^(((-(([1-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9])))|(([0-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9]))))(\.[0-9]{1,6})?)|(-90(\.0{1,6})?)|(90(\.0{1,6})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return -90.0 <= num <= 90.0


def validate_longitude(value):
    """校验longitude: -180.0 ~ 180.0"""
    pattern = r"^(((-(([1-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9]))))|(([0-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9])))))(\.[0-9]{1,6})?)|(-180(\.0{1,6})?)|(180(\.0{1,6})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return -180.0 <= num <= 180.0
