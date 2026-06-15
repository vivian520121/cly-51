// 自动生成的数字校验函数

function validateAge(value) {
    // 校验age: 0 ~ 150
    const pattern = /^(([0-9])|([1-9][0-9]{1})|(1(([0-4][0-9]{1})|(50))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 150.0;
}

function validatePort(value) {
    // 校验port: 1 ~ 65535
    const pattern = /^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|((1(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))|([1-5][0-9]{4})|(6(([0-4][0-9]{3})|(5(([0-4][0-9]{2})|(5(([0-2][0-9]{1})|(3[0-5])))))))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 65535.0;
}

function validatePercent(value) {
    // 校验percent: 0.0 ~ 100.0
    const pattern = /^(((([1-9])|((1[0-9])|([1-8][0-9]{1})|(9[0-9])))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(100(\.0{1,2})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 100.0;
}

function validatePrice(value) {
    // 校验price: 0.0 ~ 999999.99
    const pattern = /^(((([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|([1-9][0-9]{3})|([1-9][0-9]{4})|((1(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))))|([1-8][0-9]{5})|(9(([0-8][0-9]{4})|(9(([0-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))))))))(\.[0-9]{1,2})?)|(0(\.[0-9]{1,2})?)|(999999\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 999999.99;
}

function validateScore(value) {
    // 校验score: 0.0 ~ 10.0
    const pattern = /^((([1-9])(\.[0-9]{1,1})?)|(0(\.[0-9]{1,1})?)|(10(\.0{1,1})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 10.0;
}

function validateQuantity(value) {
    // 校验quantity: 1 ~ 9999
    const pattern = /^(([1-9])|([1-9][0-9]{1})|([1-9][0-9]{2})|((1(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))|([1-8][0-9]{3})|(9(([0-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-9])))))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 9999.0;
}

function validateDiscount(value) {
    // 校验discount: 0.0 ~ 0.99
    const pattern = /^((0\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 0.99;
}

function validateWeight(value) {
    // 校验weight: 0.01 ~ 999.99
    const pattern = /^(((([1-9])|([1-9][0-9]{1})|((1(([0-8][0-9]{1})|(9[0-9])))|([1-8][0-9]{2})|(9(([0-8][0-9]{1})|(9[0-8])))))(\.[0-9]{1,2})?)|(0\.(([0-8][0-9]{1})|(9[0-9])))|(999\.(([0-8][0-9]{1})|(9[0-9]))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.01 && num <= 999.99;
}

function validateYear(value) {
    // 校验year: 1900 ~ 2100
    const pattern = /^((1(9(([0-8][0-9]{1})|(9[0-9]))))|(1[0-9]{3})|(2((0[0-9]{2})|(100))))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1900.0 && num <= 2100.0;
}

function validateMonth(value) {
    // 校验month: 1 ~ 12
    const pattern = /^(([1-9])|(1[0-2]))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 12.0;
}

function validateDay(value) {
    // 校验day: 1 ~ 31
    const pattern = /^(([1-9])|((1[0-9])|([1-2][0-9]{1})|(3[01])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 1.0 && num <= 31.0;
}

function validateHour(value) {
    // 校验hour: 0 ~ 23
    const pattern = /^(([0-9])|((1[0-9])|(1[0-9]{1})|(2[0-3])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 23.0;
}

function validateMinute(value) {
    // 校验minute: 0 ~ 59
    const pattern = /^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 59.0;
}

function validateSecond(value) {
    // 校验second: 0 ~ 59
    const pattern = /^(([0-9])|((1[0-9])|([1-4][0-9]{1})|(5[0-9])))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= 0.0 && num <= 59.0;
}

function validateLatitude(value) {
    // 校验latitude: -90.0 ~ 90.0
    const pattern = /^(((-(([1-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9])))|(([0-9])|((1[0-9])|([1-7][0-9]{1})|(8[0-9]))))(\.[0-9]{1,6})?)|(-90(\.0{1,6})?)|(90(\.0{1,6})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= -90.0 && num <= 90.0;
}

function validateLongitude(value) {
    // 校验longitude: -180.0 ~ 180.0
    const pattern = /^(((-(([1-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9]))))|(([0-9])|([1-9][0-9]{1})|(1(([0-6][0-9]{1})|(7[0-9])))))(\.[0-9]{1,6})?)|(-180(\.0{1,6})?)|(180(\.0{1,6})?))$/;
    if (!pattern.test(String(value))) {
        return false;
    }
    const num = parseFloat(value);
    return num >= -180.0 && num <= 180.0;
}
