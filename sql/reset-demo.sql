-- ============================================================
-- 答辩演示数据「一键追加」脚本（2026-12-06）
-- 用途：大厅拍品全部到期结算后，往大厅补充一批可演示的拍品与出价。
-- 特性：
--   1. 只追加，不删除任何现有用户 / 订单 / 出价 / 拍品；
--   2. 幂等：用 NOT EXISTS 判重，重复执行不会产生重复数据（答辩当天可放心多次跑）；
--   3. 全部带 school_id=1（河南理工），已认证用户按本校过滤也能看到；
--   4. 拍品标题刻意含「考研 / 单车 / 台灯」等词，方便现场演示搜索。
-- 执行方式：双击 scripts/reset-demo.bat，或手动：
--   mysql -uroot -p campus_auction < sql/reset-demo.sql
-- 注意：金额单位为「分」，例如 1500 = ¥15.00。
-- ============================================================

SET NAMES utf8mb4;

-- ---------- 1) 演示用户（幂等）----------
-- 用 INSERT IGNORE 靠 uk_openid / uk_phone 唯一索引去重，重复执行不会有第二条。
-- 卖家：固定 openid，已认证河南理工，便于发布侧演示。
INSERT IGNORE INTO t_user (openid, nickname, phone, school_id, auth_status, real_name, student_no, credit_score, balance, status)
VALUES ('demo_seller_wlt', '王学长（演示卖家）', '13800000001', 1, 'APPROVED', '王同学', '20210001', 100, 10000, 0);

-- 买家 A：用于出价演示（领先）
INSERT IGNORE INTO t_user (openid, nickname, phone, school_id, auth_status, real_name, student_no, credit_score, balance, status)
VALUES ('demo_buyer_ledge', '李同学（演示买家）', '13800000002', 1, 'APPROVED', '李同学', '20210002', 100, 10000, 0);

-- 买家 B：用于出价演示（被超越）
INSERT IGNORE INTO t_user (openid, nickname, phone, school_id, auth_status, real_name, student_no, credit_score, balance, status)
VALUES ('demo_buyer_zhao', '赵同学（演示买家）', '13800000003', 1, 'APPROVED', '赵同学', '20210003', 100, 10000, 0);

-- 记住三个演示用户的 id，后面出价引用
SET @seller := (SELECT id FROM t_user WHERE openid = 'demo_seller_wlt');
SET @buyer_a := (SELECT id FROM t_user WHERE openid = 'demo_buyer_ledge');
SET @buyer_b := (SELECT id FROM t_user WHERE openid = 'demo_buyer_zhao');

-- ---------- 2) 五件演示拍品（幂等）----------
-- 用 title 判重，重复执行不会产生第二条。
INSERT INTO t_item (seller_id, school_id, category_id, title, description, images, `condition`, status)
SELECT @seller, 1, 1, '演示：考研数学复习全书（九成新）',
       '毕业季转让，笔记齐全，可直接出价体验竞价流程。',
       JSON_ARRAY('/uploads/demo-book1.jpg'), '九成新', 'ON_SALE'
WHERE NOT EXISTS (SELECT 1 FROM (SELECT title FROM t_item WHERE title = '演示：考研数学复习全书（九成新）') x);

INSERT INTO t_item (seller_id, school_id, category_id, title, description, images, `condition`, status)
SELECT @seller, 1, 2, '演示：闲置蓝牙耳机（几乎全新）',
       '买来没用几次，音质正常，配件齐全。',
       JSON_ARRAY('/uploads/demo-earphone.jpg'), '全新', 'ON_SALE'
WHERE NOT EXISTS (SELECT 1 FROM (SELECT title FROM t_item WHERE title = '演示：闲置蓝牙耳机（几乎全新）') x);

INSERT INTO t_item (seller_id, school_id, category_id, title, description, images, `condition`, status)
SELECT @seller, 1, 3, '演示：宿舍小台灯（护眼款）',
       '可折叠，亮度三档，搬宿舍出掉。',
       JSON_ARRAY('/uploads/demo-lamp.jpg'), '八成新', 'ON_SALE'
WHERE NOT EXISTS (SELECT 1 FROM (SELECT title FROM t_item WHERE title = '演示：宿舍小台灯（护眼款）') x);

INSERT INTO t_item (seller_id, school_id, category_id, title, description, images, `condition`, status)
SELECT @seller, 1, 4, '演示：二手折叠自行车（校园单车）',
       '校园代步神器，车况良好，可当场试骑。',
       JSON_ARRAY('/uploads/demo-bike.jpg'), '八成新', 'ON_SALE'
WHERE NOT EXISTS (SELECT 1 FROM (SELECT title FROM t_item WHERE title = '演示：二手折叠自行车（校园单车）') x);

INSERT INTO t_item (seller_id, school_id, category_id, title, description, images, `condition`, status)
SELECT @seller, 1, 5, '演示：学院纪念卫衣（L码）',
       '毕业纪念款，只穿过两次，L 码。',
       JSON_ARRAY('/uploads/demo-hoodie.jpg'), '九成新', 'ON_SALE'
WHERE NOT EXISTS (SELECT 1 FROM (SELECT title FROM t_item WHERE title = '演示：学院纪念卫衣（L码）') x);

-- ---------- 3) 五场进行中的拍卖（幂等）----------
-- 通过 item_id 判重；结束时间分别为 30 分钟 / 1 小时 / 2 小时 ... 制造不同紧迫感。
INSERT INTO t_auction (item_id, seller_id, school_id, start_price, `increment`, buyout_price, deposit,
                       duration_minutes, start_time, end_time, original_end_time, extend_count,
                       current_price, current_winner_id, bid_count, status, version)
SELECT i.id, @seller, 1, 1000, 100, NULL, 1000, 30,
       NOW(), DATE_ADD(NOW(), INTERVAL 30 MINUTE), DATE_ADD(NOW(), INTERVAL 30 MINUTE), 0,
       1000, NULL, 0, 'ONGOING', 0
FROM t_item i WHERE i.title = '演示：考研数学复习全书（九成新）'
  AND NOT EXISTS (SELECT 1 FROM (SELECT a.item_id FROM t_auction a WHERE a.item_id = i.id) x);

INSERT INTO t_auction (item_id, seller_id, school_id, start_price, `increment`, buyout_price, deposit,
                       duration_minutes, start_time, end_time, original_end_time, extend_count,
                       current_price, current_winner_id, bid_count, status, version)
SELECT i.id, @seller, 1, 3000, 200, NULL, 1000, 60,
       NOW(), DATE_ADD(NOW(), INTERVAL 1 HOUR), DATE_ADD(NOW(), INTERVAL 1 HOUR), 0,
       3000, NULL, 0, 'ONGOING', 0
FROM t_item i WHERE i.title = '演示：闲置蓝牙耳机（几乎全新）'
  AND NOT EXISTS (SELECT 1 FROM (SELECT a.item_id FROM t_auction a WHERE a.item_id = i.id) x);

INSERT INTO t_auction (item_id, seller_id, school_id, start_price, `increment`, buyout_price, deposit,
                       duration_minutes, start_time, end_time, original_end_time, extend_count,
                       current_price, current_winner_id, bid_count, status, version)
SELECT i.id, @seller, 1, 1500, 100, NULL, 1000, 90,
       NOW(), DATE_ADD(NOW(), INTERVAL 90 MINUTE), DATE_ADD(NOW(), INTERVAL 90 MINUTE), 0,
       1500, NULL, 0, 'ONGOING', 0
FROM t_item i WHERE i.title = '演示：宿舍小台灯（护眼款）'
  AND NOT EXISTS (SELECT 1 FROM (SELECT a.item_id FROM t_auction a WHERE a.item_id = i.id) x);

INSERT INTO t_auction (item_id, seller_id, school_id, start_price, `increment`, buyout_price, deposit,
                       duration_minutes, start_time, end_time, original_end_time, extend_count,
                       current_price, current_winner_id, bid_count, status, version)
SELECT i.id, @seller, 1, 8000, 500, NULL, 1000, 120,
       NOW(), DATE_ADD(NOW(), INTERVAL 2 HOUR), DATE_ADD(NOW(), INTERVAL 2 HOUR), 0,
       8000, NULL, 0, 'ONGOING', 0
FROM t_item i WHERE i.title = '演示：二手折叠自行车（校园单车）'
  AND NOT EXISTS (SELECT 1 FROM (SELECT a.item_id FROM t_auction a WHERE a.item_id = i.id) x);

INSERT INTO t_auction (item_id, seller_id, school_id, start_price, `increment`, buyout_price, deposit,
                       duration_minutes, start_time, end_time, original_end_time, extend_count,
                       current_price, current_winner_id, bid_count, status, version)
SELECT i.id, @seller, 1, 2000, 100, NULL, 1000, 180,
       NOW(), DATE_ADD(NOW(), INTERVAL 3 HOUR), DATE_ADD(NOW(), INTERVAL 3 HOUR), 0,
       2000, NULL, 0, 'ONGOING', 0
FROM t_item i WHERE i.title = '演示：学院纪念卫衣（L码）'
  AND NOT EXISTS (SELECT 1 FROM (SELECT a.item_id FROM t_auction a WHERE a.item_id = i.id) x);

-- ---------- 4) 出价记录：让第一件拍品有领先/被超越状态，演示时间线 ----------
-- 用 (auction_id, user_id, price) 判重，重复执行不重复插。
-- 先把拍卖 id 取出来
SET @auc1 := (SELECT a.id FROM t_auction a JOIN t_item i ON a.item_id = i.id
              WHERE i.title = '演示：考研数学复习全书（九成新）' LIMIT 1);

-- 买家 B 先出价 1000 → 被超越
INSERT INTO t_bid_record (auction_id, user_id, price, bid_time, status)
SELECT @auc1, @buyer_b, 1000, DATE_SUB(NOW(), INTERVAL 10 MINUTE), 'OUTBID'
WHERE @auc1 IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM (SELECT id FROM t_bid_record
                                  WHERE auction_id = @auc1 AND user_id = @buyer_b AND price = 1000) x);

-- 买家 A 后出价 1100 → 领先
INSERT INTO t_bid_record (auction_id, user_id, price, bid_time, status)
SELECT @auc1, @buyer_a, 1100, DATE_SUB(NOW(), INTERVAL 3 MINUTE), 'LEADING'
WHERE @auc1 IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM (SELECT id FROM t_bid_record
                                  WHERE auction_id = @auc1 AND user_id = @buyer_a AND price = 1100) x);

-- 同步第一场拍卖的当前价与领先者（与出价记录一致）
UPDATE t_auction
SET current_price = 1100, current_winner_id = @buyer_a, bid_count = 2
WHERE id = @auc1 AND current_price = 1000;

-- ---------- 5) 结果自检 ----------
SELECT '演示拍品数（应为 5）' AS check_item, COUNT(*) AS n
  FROM t_item WHERE title LIKE '演示：%';
SELECT '进行中拍卖（应 ≥5）' AS check_auction, COUNT(*) AS n
  FROM t_auction WHERE status = 'ONGOING' AND school_id = 1;
SELECT '演示出价记录（应为 2）' AS check_bid, COUNT(*) AS n
  FROM t_bid_record WHERE auction_id = @auc1;
