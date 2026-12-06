// 后端时间字符串统一解析（本项目前后端同处 Asia/Shanghai，时间按本地时区解释）
//
// 背景：后端历史上用 LocalDateTime.toString() 输出 ISO 格式，例如
//   "2026-11-17T04:02:34"   （带 T；秒为 0 时会省略成 "2026-11-17T04:02"）
// 也有按 "yyyy-MM-dd HH:mm:ss" 输出的字段。
//
// iOS 兼容：iOS 的 new Date("yyyy-MM-dd HH:mm:ss") 不保证可用，开发者工具也会
// 提示只支持 "yyyy/MM/dd" 等形态。这里不再调用字符串版 new Date，
// 改为正则拆出年月日时分秒后，用数值型 new Date(y, m-1, d, h, min, s) 构造，
// iOS / Android / 开发者工具行为一致，也不再触发编译警告。

/**
 * 把后端返回的时间转成毫秒时间戳；无法解析时返回 NaN。
 * @param {string|number|null} value
 * @returns {number} epoch milliseconds，或 NaN
 */
function parseServerTime(value) {
  if (value === null || value === undefined || value === '') {
    return NaN
  }
  if (typeof value === 'number') {
    return value
  }

  const raw = String(value).trim()

  // 统一成易解析形态：T 转空格、去掉毫秒、去掉尾部时区标记
  const s = raw
    .replace('T', ' ')
    .replace(/\.\d+/, '')
    .replace(/\s*(Z|[+-]\d{2}:?\d{2})$/, '')

  // 支持 yyyy-MM-dd / yyyy/MM/dd 与可选的 HH:mm[:ss]
  const m = s.match(
    /^(\d{4})[-\/](\d{1,2})[-\/](\d{1,2})(?:\s+(\d{1,2}):(\d{2})(?::(\d{2}))?)?$/
  )
  if (!m) {
    return NaN
  }

  const year = Number(m[1])
  const month = Number(m[2]) - 1
  const day = Number(m[3])
  const hour = m[4] === undefined ? 0 : Number(m[4])
  const minute = m[5] === undefined ? 0 : Number(m[5])
  const second = m[6] === undefined ? 0 : Number(m[6])

  const date = new Date(year, month, day, hour, minute, second)
  // 数值型 Date 会自动进位（如 13 月滚到下一年），这里反向校验防止脏数据被静默接受
  if (isNaN(date.getTime()) ||
      date.getFullYear() !== year ||
      date.getMonth() !== month ||
      date.getDate() !== day) {
    return NaN
  }
  return date.getTime()
}

/**
 * 展示用：统一把 ISO 的 T 换成空格，可按长度截断（如 slice(0,16)）。
 * 无时区信息，按后端本地时间原样展示。
 */
function formatServerTime(value, length) {
  const s = String(value == null ? '' : value).trim().replace('T', ' ')
  return length ? s.slice(0, length) : s
}

module.exports = { parseServerTime, formatServerTime }
