# 数字区间正则表达式文档

> 本文档由 regex_gen.py 自动生成

## 正则表达式列表

| 名称 | 区间 | 小数位 | 正则表达式 | 描述 |
|------|------|--------|------------|------|
| age | 0 ~ 150 | 0 | `^(([0-9])|([1-9][0-9]{1})|(1(([0-4][0-9]{1})|(50))))$` | 用户年龄 |
| port | 1 ~ 65535 | 0 | `^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|((1(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))|([1-5][0-9]{4})|(6(([0-4][0-9]{3})|(5(([0-4][0-9]{2})|(5(([0-2][0-9]{1})|(3[0-5])))))))))$` | 网络端口号 |
| percent | 0.0 ~ 100.0 | 2 | `^(((([1-9])|((1[0-9])|([1-8][0-9]{1})|(9[0-9])))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(100(\.0{1,2})?))$` | 百分比 |
| price | 0.0 ~ 999999.99 | 2 | `^(((([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|([1-9][0-9]{4})|((1(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))))|([1-8][0-9]{5})|(9(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))))))))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(999999\.(([0-8][0-9]{1})|(9[0-9]))))$` | 商品价格 |
| score | 0.0 ~ 10.0 | 1 | `^((([1-9])(\.[0-9]{1,1})?)|(0(\.[0-9]{1,1})?)|(10(\.0{1,1})?))$` | 评分 |
| quantity | 1 ~ 9999 | 0 | `^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|((1(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))|([1-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))$` | 商品数量 |
| discount | 0.0 ~ 0.99 | 2 | `^((0\.(([0-8][0-9]{1})|(9[0-9]))))$` | 折扣率 |
| weight | 0.01 ~ 999.99 | 2 | `^(((([1-9])|([1-9][0-9]{1})|((1(([0-8][0-9]{1})|(9[0-9])))|([1-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))(\.[0-9]{1,2})?)|(0\.(([0-8][0-9]{1})|(9[0-9])))|(999\.(([0-8][0-9]{1})|(9[0-9]))))$` | 重量(kg) |
| year | 1900 ~ 2100 | 0 | `^((1(9(([0-8][0-9]{1})|(9[0-9]))))|(1[0-9]{3})|(2((0[0-9]{2})|(100))))$` | 年份 |
| month | 1 ~ 12 | 0 | `^(([1-9])|(1[0-2]))$` | 月份 |
| day | 1 ~ 31 | 0 | `^(([1-9])|((1[0-9])|([1-2][0-9]{1})|(3[01])))$` | 日期 |
| hour | 0 ~ 23 | 0 | `^(([0-9])|((1[0-9])|(1[0-9]{1})|(2[0-3])))$` | 小时 |
| minute | 0 ~ 59 | 0 | `^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$` | 分钟 |
| second | 0 ~ 59 | 0 | `^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$` | 秒 |
| latitude | -90.0 ~ 90.0 | 6 | `^(((-(([1-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9])))|(([0-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9]))))(\.[0-9]{1,6})?)|(-90(\.0{1,6})?)|(90(\.0{1,6})?))$` | 纬度 |
| longitude | -180.0 ~ 180.0 | 6 | `^(((-(([1-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9]))))|(([0-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9])))))(\.[0-9]{1,6})?)|(-180(\.0{1,6})?)|(180(\.0{1,6})?))$` | 经度 |

## Python 校验代码

### age

```python
def validate_age(value):
    """校验age: 0 ~ 150"""
    pattern = r"^(([0-9])|([1-9][0-9]{1})|(1(([0-4][0-9]{1})|(50))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 150.0
```

### port

```python
def validate_port(value):
    """校验port: 1 ~ 65535"""
    pattern = r"^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|((1(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))|([1-5][0-9]{4})|(6(([0-4][0-9]{3})|(5(([0-4][0-9]{2})|(5(([0-2][0-9]{1})|(3[0-5])))))))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 65535.0
```

### percent

```python
def validate_percent(value):
    """校验percent: 0.0 ~ 100.0"""
    pattern = r"^(((([1-9])|((1[0-9])|([1-8][0-9]{1})|(9[0-9])))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(100(\.0{1,2})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 100.0
```

### price

```python
def validate_price(value):
    """校验price: 0.0 ~ 999999.99"""
    pattern = r"^(((([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|([1-9][0-9]{4})|((1(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))))|([1-8][0-9]{5})|(9(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))))))))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(999999\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 999999.99
```

### score

```python
def validate_score(value):
    """校验score: 0.0 ~ 10.0"""
    pattern = r"^((([1-9])(\.[0-9]{1,1})?)|(0(\.[0-9]{1,1})?)|(10(\.0{1,1})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 10.0
```

### quantity

```python
def validate_quantity(value):
    """校验quantity: 1 ~ 9999"""
    pattern = r"^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|((1(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))|([1-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 9999.0
```

### discount

```python
def validate_discount(value):
    """校验discount: 0.0 ~ 0.99"""
    pattern = r"^((0\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 0.99
```

### weight

```python
def validate_weight(value):
    """校验weight: 0.01 ~ 999.99"""
    pattern = r"^(((([1-9])|([1-9][0-9]{1})|((1(([0-8][0-9]{1})|(9[0-9])))|([1-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))(\.[0-9]{1,2})?)|(0\.(([0-8][0-9]{1})|(9[0-9])))|(999\.(([0-8][0-9]{1})|(9[0-9]))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.01 <= num <= 999.99
```

### year

```python
def validate_year(value):
    """校验year: 1900 ~ 2100"""
    pattern = r"^((1(9(([0-8][0-9]{1})|(9[0-9]))))|(1[0-9]{3})|(2((0[0-9]{2})|(100))))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1900.0 <= num <= 2100.0
```

### month

```python
def validate_month(value):
    """校验month: 1 ~ 12"""
    pattern = r"^(([1-9])|(1[0-2]))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 12.0
```

### day

```python
def validate_day(value):
    """校验day: 1 ~ 31"""
    pattern = r"^(([1-9])|((1[0-9])|([1-2][0-9]{1})|(3[01])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 1.0 <= num <= 31.0
```

### hour

```python
def validate_hour(value):
    """校验hour: 0 ~ 23"""
    pattern = r"^(([0-9])|((1[0-9])|(1[0-9]{1})|(2[0-3])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 23.0
```

### minute

```python
def validate_minute(value):
    """校验minute: 0 ~ 59"""
    pattern = r"^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 59.0
```

### second

```python
def validate_second(value):
    """校验second: 0 ~ 59"""
    pattern = r"^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return 0.0 <= num <= 59.0
```

### latitude

```python
def validate_latitude(value):
    """校验latitude: -90.0 ~ 90.0"""
    pattern = r"^(((-(([1-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9])))|(([0-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9]))))(\.[0-9]{1,6})?)|(-90(\.0{1,6})?)|(90(\.0{1,6})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return -90.0 <= num <= 90.0
```

### longitude

```python
def validate_longitude(value):
    """校验longitude: -180.0 ~ 180.0"""
    pattern = r"^(((-(([1-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9]))))|(([0-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9])))))(\.[0-9]{1,6})?)|(-180(\.0{1,6})?)|(180(\.0{1,6})?))$"
    if not re.match(pattern, str(value)):
        return False
    num = float(value)
    return -180.0 <= num <= 180.0
```


## JavaScript 校验代码

### age

```javascript
function validateAge(value) {
    // 校验age: 0 ~ 150
    const pattern = /^(([0-9])|([1-9][0-9]{1})|(1(([0-4][0-9]{1})|(50))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 150.0;
}
```

### port

```javascript
function validatePort(value) {
    // 校验port: 1 ~ 65535
    const pattern = /^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|((1(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))|([1-5][0-9]{4})|(6(([0-4][0-9]{3})|(5(([0-4][0-9]{2})|(5(([0-2][0-9]{1})|(3[0-5])))))))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 65535.0;
}
```

### percent

```javascript
function validatePercent(value) {
    // 校验percent: 0.0 ~ 100.0
    const pattern = /^(((([1-9])|((1[0-9])|([1-8][0-9]{1})|(9[0-9])))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(100(\.0{1,2})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 100.0;
}
```

### price

```javascript
function validatePrice(value) {
    // 校验price: 0.0 ~ 999999.99
    const pattern = /^(((([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|([1-9][0-9]{4})|((1(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))))|([1-8][0-9]{5})|(9(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))))))))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(999999\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 999999.99;
}
```

### score

```javascript
function validateScore(value) {
    // 校验score: 0.0 ~ 10.0
    const pattern = /^((([1-9])(\.[0-9]{1,1})?)|(0(\.[0-9]{1,1})?)|(10(\.0{1,1})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 10.0;
}
```

### quantity

```javascript
function validateQuantity(value) {
    // 校验quantity: 1 ~ 9999
    const pattern = /^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|((1(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))|([1-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 9999.0;
}
```

### discount

```javascript
function validateDiscount(value) {
    // 校验discount: 0.0 ~ 0.99
    const pattern = /^((0\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 0.99;
}
```

### weight

```javascript
function validateWeight(value) {
    // 校验weight: 0.01 ~ 999.99
    const pattern = /^(((([1-9])|([1-9][0-9]{1})|((1(([0-8][0-9]{1})|(9[0-9])))|([1-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))(\.[0-9]{1,2})?)|(0\.(([0-8][0-9]{1})|(9[0-9])))|(999\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.01 && num <= 999.99;
}
```

### year

```javascript
function validateYear(value) {
    // 校验year: 1900 ~ 2100
    const pattern = /^((1(9(([0-8][0-9]{1})|(9[0-9]))))|(1[0-9]{3})|(2((0[0-9]{2})|(100))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1900.0 && num <= 2100.0;
}
```

### month

```javascript
function validateMonth(value) {
    // 校验month: 1 ~ 12
    const pattern = /^(([1-9])|(1[0-2]))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 12.0;
}
```

### day

```javascript
function validateDay(value) {
    // 校验day: 1 ~ 31
    const pattern = /^(([1-9])|((1[0-9])|([1-2][0-9]{1})|(3[01])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 31.0;
}
```

### hour

```javascript
function validateHour(value) {
    // 校验hour: 0 ~ 23
    const pattern = /^(([0-9])|((1[0-9])|(1[0-9]{1})|(2[0-3])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 23.0;
}
```

### minute

```javascript
function validateMinute(value) {
    // 校验minute: 0 ~ 59
    const pattern = /^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 59.0;
}
```

### second

```javascript
function validateSecond(value) {
    // 校验second: 0 ~ 59
    const pattern = /^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 59.0;
}
```

### latitude

```javascript
function validateLatitude(value) {
    // 校验latitude: -90.0 ~ 90.0
    const pattern = /^(((-(([1-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9])))|(([0-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9]))))(\.[0-9]{1,6})?)|(-90(\.0{1,6})?)|(90(\.0{1,6})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= -90.0 && num <= 90.0;
}
```

### longitude

```javascript
function validateLongitude(value) {
    // 校验longitude: -180.0 ~ 180.0
    const pattern = /^(((-(([1-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9]))))|(([0-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9])))))(\.[0-9]{1,6})?)|(-180(\.0{1,6})?)|(180(\.0{1,6})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= -180.0 && num <= 180.0;
}
```
