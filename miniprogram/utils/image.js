// 拍品图片显示工具
// 背景：真机调试时服务端图片 URL 是 http:// + 局域网 IP，微信 <image> 组件会拦截。
// 早期方案是把图片转成 base64 放进 data，但 base64 会把数据量放大 4/3：
//   10 张 105KB 的封面 ≈ 1415KB，触发「setData 数据传输长度过长」。
// 现方案：把远程图下载成本地临时文件（tempFilePath），data 里只放短路径；
//   <image> 可直接显示本地文件，同一 URL 有内存缓存，避免重复下载。
// 正式环境是 https 域名，isRemoteHttp 不匹配，原样返回，无需转换。

const { isRemoteHttp } = require('./avatar')

// url -> 本地临时文件路径。仅进程内缓存，小程序重启后重新下载
const cache = Object.create(null)
// 正在下载中的任务也缓存，避免同一张图并发触发多次 downloadFile
const pending = Object.create(null)

/** 远程 http 图片下载为本地临时文件；失败返回空串 */
function remoteToLocalFile(url) {
  if (cache[url]) {
    return Promise.resolve(cache[url])
  }
  if (pending[url]) {
    return pending[url]
  }

  pending[url] = new Promise((resolve) => {
    wx.downloadFile({
      url,
      success: (res) => {
        if (res.statusCode === 200 && res.tempFilePath) {
          cache[url] = res.tempFilePath
          resolve(res.tempFilePath)
        } else {
          resolve('')
        }
      },
      fail: () => resolve('')
    })
  }).then((path) => {
    delete pending[url]
    return path
  })

  return pending[url]
}

/** 单个图片 URL → 可显示值：http 外链转本地临时路径，其余原样。失败返回原 URL */
function displayUrl(url) {
  if (!url || !isRemoteHttp(url)) {
    return Promise.resolve(url || '')
  }
  return remoteToLocalFile(url).then((path) => path || url)
}

/**
 * 批量把列表里指定的图片字段转成可显示值（原地修改，item 本身已是展开后的新对象）。
 * @param list 数据数组
 * @param fieldPaths 字段路径数组，支持普通字段（'coverImage'）和数组下标（'images[0]'）
 * @returns Promise<list>
 */
function decorateList(list, fieldPaths) {
  if (!Array.isArray(list) || !list.length) {
    return Promise.resolve(list)
  }
  const jobs = []
  list.forEach((item) => {
    fieldPaths.forEach((fp) => {
      const m = /^(\w+)\[(\d+)\]$/.exec(fp)
      if (m) {
        const key = m[1]
        const idx = Number(m[2])
        const arr = item[key]
        if (Array.isArray(arr) && arr[idx] && isRemoteHttp(arr[idx])) {
          jobs.push(displayUrl(arr[idx]).then((v) => { if (v) arr[idx] = v }))
        }
      } else if (item[fp] && isRemoteHttp(item[fp])) {
        jobs.push(displayUrl(item[fp]).then((v) => { if (v) item[fp] = v }))
      }
    })
  })
  return Promise.all(jobs).then(() => list)
}

/** 把图片数组转成可显示数组（详情页 swiper 用）：返回新数组，不改动原数组 */
function decorateImages(images) {
  if (!Array.isArray(images) || !images.length) {
    return Promise.resolve(Array.isArray(images) ? images : [])
  }
  return Promise.all(images.map((u) => displayUrl(u)))
}

module.exports = { isRemoteHttp, displayUrl, decorateList, decorateImages }
