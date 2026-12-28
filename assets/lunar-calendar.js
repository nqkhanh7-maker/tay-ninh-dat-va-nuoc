/*
 * Lịch âm Việt Nam (UTC+7)
 * Tính ngày âm dựa trên thời điểm sóc và kinh độ Mặt Trời.
 * Thuật toán tham khảo phương pháp lịch âm Việt Nam của Hồ Ngọc Đức.
 * Chỉ xử lý ngày/tháng/năm; không cung cấp lịch tiết khí hoặc ngày lễ.
 */
(function (global) {
  'use strict';

  const TIME_ZONE = 'Asia/Ho_Chi_Minh';
  const CAN = ['Giáp', 'Ất', 'Bính', 'Đinh', 'Mậu', 'Kỷ', 'Canh', 'Tân', 'Nhâm', 'Quý'];
  const CHI = ['Tý', 'Sửu', 'Dần', 'Mão', 'Thìn', 'Tỵ', 'Ngọ', 'Mùi', 'Thân', 'Dậu', 'Tuất', 'Hợi'];

  function jdFromDate(dd, mm, yy) {
    const a = Math.floor((14 - mm) / 12);
    const y = yy + 4800 - a;
    const m = mm + 12 * a - 3;
    let jd = dd + Math.floor((153 * m + 2) / 5) + 365 * y + Math.floor(y / 4) - Math.floor(y / 100) + Math.floor(y / 400) - 32045;
    if (jd < 2299161) jd = dd + Math.floor((153 * m + 2) / 5) + 365 * y + Math.floor(y / 4) - 32083;
    return jd;
  }

  function newMoonDay(k, timeZone) {
    const T = k / 1236.85;
    const T2 = T * T;
    const T3 = T2 * T;
    const dr = Math.PI / 180;
    let jd1 = 2415020.75933 + 29.53058868 * k + 0.0001178 * T2 - 0.000000155 * T3;
    jd1 += 0.00033 * Math.sin((166.56 + 132.87 * T - 0.009173 * T2) * dr);
    const M = 359.2242 + 29.10535608 * k - 0.0000333 * T2 - 0.00000347 * T3;
    const Mpr = 306.0253 + 385.81691806 * k + 0.0107306 * T2 + 0.00001236 * T3;
    const F = 21.2964 + 390.67050646 * k - 0.0016528 * T2 - 0.00000239 * T3;
    let C1 = (0.1734 - 0.000393 * T) * Math.sin(M * dr) + 0.0021 * Math.sin(2 * M * dr);
    C1 += -0.4068 * Math.sin(Mpr * dr) + 0.0161 * Math.sin(2 * Mpr * dr) - 0.0004 * Math.sin(3 * Mpr * dr);
    C1 += 0.0104 * Math.sin(2 * F * dr) - 0.0051 * Math.sin((M + Mpr) * dr) - 0.0074 * Math.sin((M - Mpr) * dr);
    C1 += 0.0004 * Math.sin((2 * F + M) * dr) - 0.0004 * Math.sin((2 * F - M) * dr) - 0.0006 * Math.sin((2 * F + Mpr) * dr) + 0.0010 * Math.sin((2 * F - Mpr) * dr) + 0.0005 * Math.sin((2 * Mpr + M) * dr);
    const deltaT = T < -11
      ? 0.001 + 0.000839 * T + 0.0002261 * T2 - 0.00000845 * T3 - 0.000000081 * T * T3
      : -0.000278 + 0.000265 * T + 0.000262 * T2;
    return Math.floor(jd1 + C1 - deltaT + 0.5 + timeZone / 24);
  }

  function sunLongitude(dayNumber, timeZone) {
    const T = (dayNumber - 2451545.5 - timeZone / 24) / 36525;
    const T2 = T * T;
    const dr = Math.PI / 180;
    const M = 357.52910 + 35999.05030 * T - 0.0001559 * T2 - 0.00000048 * T * T2;
    const L0 = 280.46645 + 36000.76983 * T + 0.0003032 * T2;
    let dL = (1.914600 - 0.004817 * T - 0.000014 * T2) * Math.sin(dr * M);
    dL += (0.019993 - 0.000101 * T) * Math.sin(2 * dr * M) + 0.000290 * Math.sin(3 * dr * M);
    let L = (L0 + dL) * dr;
    L -= 2 * Math.PI * Math.floor(L / (2 * Math.PI));
    return Math.floor(L / Math.PI * 6);
  }

  function lunarMonth11(year, timeZone) {
    const off = jdFromDate(31, 12, year) - 2415021;
    const k = Math.floor(off / 29.530588853);
    let nm = newMoonDay(k, timeZone);
    if (sunLongitude(nm, timeZone) >= 9) nm = newMoonDay(k - 1, timeZone);
    return nm;
  }

  function leapMonthOffset(a11, timeZone) {
    const k = Math.floor(0.5 + (a11 - 2415021.076998695) / 29.530588853);
    let last = 0;
    let i = 1;
    let arc = sunLongitude(newMoonDay(k + i, timeZone), timeZone);
    do {
      last = arc;
      i++;
      arc = sunLongitude(newMoonDay(k + i, timeZone), timeZone);
    } while (arc !== last && i < 14);
    return i - 1;
  }

  function solarToLunar(day, month, year, timeZone) {
    const tz = Number.isFinite(timeZone) ? timeZone : 7;
    if (!Number.isInteger(day) || !Number.isInteger(month) || !Number.isInteger(year) || month < 1 || month > 12 || day < 1 || day > 31) {
      throw new TypeError('Ngày dương lịch không hợp lệ.');
    }
    const dayNumber = jdFromDate(day, month, year);
    const k = Math.floor((dayNumber - 2415021.076998695) / 29.530588853);
    let monthStart = newMoonDay(k + 1, tz);
    if (monthStart > dayNumber) monthStart = newMoonDay(k, tz);
    let a11 = lunarMonth11(year, tz);
    let b11 = a11;
    let lunarYear;
    if (a11 >= monthStart) {
      lunarYear = year;
      a11 = lunarMonth11(year - 1, tz);
    } else {
      lunarYear = year + 1;
      b11 = lunarMonth11(year + 1, tz);
    }
    const lunarDay = dayNumber - monthStart + 1;
    const diff = Math.floor((monthStart - a11) / 29);
    let lunarLeap = 0;
    let lunarMonth = diff + 11;
    if (b11 - a11 > 365) {
      const leapOff = leapMonthOffset(a11, tz);
      if (diff >= leapOff) {
        lunarMonth = diff + 10;
        if (diff === leapOff) lunarLeap = 1;
      }
    }
    if (lunarMonth > 12) lunarMonth -= 12;
    if (lunarMonth >= 11 && diff < 4) lunarYear--;
    return { day: lunarDay, month: lunarMonth, year: lunarYear, leap: lunarLeap === 1 };
  }

  function getVietnamDateParts(date) {
    const value = date instanceof Date ? date : new Date();
    const parts = new Intl.DateTimeFormat('en-GB', {
      timeZone: TIME_ZONE, day: '2-digit', month: '2-digit', year: 'numeric'
    }).formatToParts(value);
    const out = {};
    parts.forEach((part) => { if (part.type !== 'literal') out[part.type] = Number(part.value); });
    return { day: out.day, month: out.month, year: out.year };
  }

  function formatVietnamTime(date) {
    return new Intl.DateTimeFormat('vi-VN', {
      timeZone: TIME_ZONE, hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23'
    }).format(date instanceof Date ? date : new Date());
  }

  function canChiYear(year) {
    return CAN[(year + 6) % 10] + ' ' + CHI[(year + 8) % 12];
  }

  function formatLunarDate(lunar, includeYear) {
    const dayText = lunar.day <= 10 ? 'Mùng ' + lunar.day : 'Ngày ' + lunar.day;
    const monthText = 'tháng ' + lunar.month + (lunar.leap ? ' nhuận' : '');
    return dayText + ' ' + monthText + (includeYear === false ? '' : ' năm ' + canChiYear(lunar.year));
  }

  function formatSolarLong(day, month, year) {
    const date = new Date(Date.UTC(year, month - 1, day, 12));
    return new Intl.DateTimeFormat('vi-VN', {
      timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
    }).format(date);
  }

  global.TNWNCalendar = {
    timeZone: TIME_ZONE,
    solarToLunar,
    getVietnamDateParts,
    formatVietnamTime,
    canChiYear,
    formatLunarDate,
    formatSolarLong
  };
})(window);
