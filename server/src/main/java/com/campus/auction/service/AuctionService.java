package com.campus.auction.service;

import com.campus.auction.vo.AuctionDetailVO;
import com.campus.auction.vo.AuctionListVO;

import java.util.List;
import java.util.Map;

public interface AuctionService {

    /**
     * 大厅列表：分页 + 分类筛选 + 关键词搜索，只查 ONGOING
     *
     * @param keyword 拍品标题关键词，可空；空/空白时不参与过滤
     */
    Map<String, Object> pageList(int page, int size, Long categoryId, Long schoolId, String keyword);

    /**
     * 拍卖详情：拍品信息 + 出价记录（倒序）
     */
    AuctionDetailVO detail(Long auctionId);

    /**
     * 竞价实时态（轮询专用）：currentPrice / bidCount / endTime / status
     */
    Map<String, Object> live(Long auctionId);
}
