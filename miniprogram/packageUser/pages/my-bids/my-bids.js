// 我的出价：把每条出价渲染成时间线节点，突出领先/被超越/中标状态流转
const { request } = require('../../../utils/request')
const imageUtil = require('../../../utils/image')
const { parseServerTime, formatServerTime } = require('../../../utils/time')

const MY_STATUS = {
  LEADING: { text: '领先中', cls: 'leading', point: '领先' },
  OUTBID: { text: '被超越', cls: 'outbid', point: '被超越' },
  WINNING: { text: '已中标', cls: 'winning', point: '中标' }
}

const AUCTION_STATUS = {
  ONGOING: '拍卖中',
  FINISHED: '已成交',
  FAILED: '已流拍',
  CANCELLED: '已取消'
}

Page({
  data: {
    list: [],
    loading: true
  },

  onShow() {
    this.loadList()
  },

  loadList() {
    request({
      url: '/api/v1/bids/mine',
      method: 'GET'
    }).then((list) => {
      const fen2yuan = (fen) => ((fen || 0) / 100).toFixed(2)
      const decorated = (list || []).map(item => {
        const status = MY_STATUS[item.myStatus]
        // 差价：当前价 - 我的出价。>0 表示已被别人抬价，时间线上作补充说明
        const gapFen = (item.currentPrice || 0) - (item.myPrice || 0)
        // 出价时间：后端 TimeUtil.str 输出，统一去掉 T 只留到分钟
        const bidTimeText = formatServerTime(item.bidTime, 16)
        // 拍卖倒计时：只对进行中的拍品计算，结束的显示拍卖终态
        let countdownText = ''
        if (item.auctionStatus === 'ONGOING') {
          const endMs = parseServerTime(item.endTime)
          const diff = endMs - Date.now()
          if (!isNaN(diff) && diff > 0) {
            const sec = Math.floor(diff / 1000)
            const h = Math.floor(sec / 3600)
            const m = Math.floor((sec % 3600) / 60)
            const s = sec % 60
            countdownText = h > 0
              ? `${h}小时${m}分后结束`
              : `${m}分${String(s).padStart(2, '0')}秒后结束`
          } else {
            countdownText = '即将结束'
          }
        }
        return {
          ...item,
          myPriceYuan: fen2yuan(item.myPrice),
          currentPriceYuan: fen2yuan(item.currentPrice),
          gapYuan: fen2yuan(Math.max(gapFen, 0)),
          hasGap: gapFen > 0,
          myStatusText: status ? status.text : item.myStatus,
          myStatusClass: status ? status.cls : '',
          pointText: status ? status.point : '出价',
          bidTimeText,
          countdownText,
          auctionStatusText: AUCTION_STATUS[item.auctionStatus] || item.auctionStatus || ''
        }
      })
      imageUtil.decorateList(decorated, ['coverImage']).then(() => {
        this.setData({ list: decorated, loading: false })
      })
    }).catch(() => {
      this.setData({ loading: false })
    })
  },

  onBidTap(e) {
    wx.navigateTo({ url: `/pages/detail/detail?id=${e.currentTarget.dataset.id}` })
  }
})
