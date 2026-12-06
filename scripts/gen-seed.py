# -*- coding: utf-8 -*-
"""Generate realistic seed SQL for CampusAuction. All amounts in fen (cents)."""
import random
from datetime import datetime, timedelta

random.seed(20261206)
NOW = datetime(2026, 12, 6, 19, 32, 53)
OUT = r"E:\campus-auction\sql\seed-realistic.sql"

def q(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"

def d(dt):
    return q(dt.strftime("%Y-%m-%d %H:%M:%S")) if dt else "NULL"

def ago(days=0, hours=0, minutes=0):
    return NOW - timedelta(days=days, hours=hours, minutes=minutes)

lines = []
def add(sql):
    lines.append(sql)

def insert(table, cols, rows):
    add("INSERT INTO %s (%s) VALUES" % (table, ",".join("`" + c + "`" for c in cols)))
    for i, row in enumerate(rows):
        tail = ";" if i == len(rows) - 1 else ","
        add("  (" + ",".join(q(v) for v in row) + ")" + tail)
    add("")

add("-- ============================================================")
add("-- 真实感演示数据（2026-12-06 生成）")
add("-- 金额单位：分。全部数据仅用于毕业设计答辩演示，非真实个人信息")
add("-- 执行前会 TRUNCATE 全部 16 张表，请先备份")
add("-- ============================================================")
add("SET NAMES utf8mb4;")
add("SET FOREIGN_KEY_CHECKS = 0;")
add("USE campus_auction;")
for t in ["t_subscribe", "t_notification", "t_favorite", "t_report", "t_review",
          "t_credit_log", "t_account_log", "t_order", "t_bid_record", "t_auction",
          "t_item", "t_school_auth", "t_category", "t_school", "t_admin", "t_user"]:
    add("TRUNCATE TABLE %s;" % t)
add("SET FOREIGN_KEY_CHECKS = 1;")
add("")

# ---------------- 学校 / 分类 / 管理员 ----------------
insert("t_school", ["id", "name", "short_name", "status", "sort", "create_time"], [
    (1, "河南理工大学", "河南理工", 1, 1, ago(120)),
    (2, "河南职业技术学院", "河南职院", 1, 2, ago(120)),
    (3, "郑州大学", "郑大", 1, 3, ago(120)),
    (4, "河南大学", "河大", 1, 4, ago(120)),
    (5, "河南财经政法大学", "河南财大", 1, 5, ago(120)),
    (6, "华北水利水电大学", "华水", 1, 6, ago(120)),
])

insert("t_category", ["id", "name", "parent_id", "sort", "create_time"], [
    (1, "教材书籍", 0, 1, ago(120)),
    (2, "数码电子", 0, 2, ago(120)),
    (3, "生活用品", 0, 3, ago(120)),
    (4, "运动器材", 0, 4, ago(120)),
    (5, "服饰鞋包", 0, 5, ago(120)),
    (6, "乐器", 0, 6, ago(120)),
    (7, "其他", 0, 7, ago(120)),
])

add("INSERT INTO t_admin (username,password_hash,role,status,create_time) VALUES")
add("  ('admin',SHA2('admin123',256),0,0," + d(ago(120)) + ");")
add("")

# ---------------- 用户 ----------------
# id, openid, nickname, real_name, student_no, phone, school_id, auth_status, credit, balance, created_days_ago
user_defs = [
    (1, "mock-openid-zjw01", "嘉威", "张家威", "3122020101", "17603848360", 1, "APPROVED", 100, 9000, 55),
    (2, "mock-openid-wsr02", "王学长", "王浩然", "3122020102", "13837561201", 1, "APPROVED", 100, 8800, 52),
    (3, "mock-openid-lxm03", "林小满", "林满", "3122020103", "13938451202", 1, "APPROVED", 100, 9200, 49),
    (4, "mock-openid-cjs04", "陈同学", "陈嘉树", "3122020104", "15038261203", 1, "APPROVED", 100, 8600, 46),
    (5, "mock-openid-lzy05", "阿泽", "李泽宇", "3122020105", "18638561204", 1, "APPROVED", 100, 9000, 43),
    (6, "mock-openid-llm06", "小鹿", "陆鹿鸣", "3122020106", "17638261205", 1, "APPROVED", 100, 9400, 40),
    (7, "mock-openid-lx07", "考研人小李", "李想", "3122020107", "13839261206", 1, "APPROVED", 100, 8200, 38),
    (8, "mock-openid-gzx08", "郭同学", "郭子轩", "3122020108", "13938261207", 1, "APPROVED", 100, 9000, 35),
    (9, "mock-openid-fxt09", "饭团", "范晓彤", "3122020109", "15039261208", 1, "APPROVED", 100, 9600, 32),
    (10, "mock-openid-zr10", "老张", "张睿", "3122020110", "18639261209", 1, "APPROVED", 100, 9000, 30),
    (11, "mock-openid-lym11", "郑大刘同学", "刘一鸣", "2022010211", "13838261210", 3, "APPROVED", 100, 9000, 28),
    (12, "mock-openid-zk12", "可可", "周可", "2022010212", "13939261211", 3, "APPROVED", 100, 9000, 26),
    (13, "mock-openid-ww13", "河大文文", "王文", "2021010313", "15039261212", 4, "APPROVED", 100, 9000, 24),
    (14, "mock-openid-zm14", "小水电", "赵淼", "2022010414", "18639261213", 6, "APPROVED", 100, 9000, 22),
    (15, "mock-openid-sh15", "职院孙浩", "孙浩", "2022010515", "13839261214", 2, "APPROVED", 100, 9000, 20),
    (16, "mock-openid-qdd16", "小财", "钱多多", "2022010616", "13938261215", 5, "APPROVED", 100, 9000, 18),
    (17, "mock-openid-xn17", "许诺", "许诺", "3122020117", "15038261216", 1, "PENDING", 100, 10000, 2),
    (18, "mock-openid-hh18", "何欢", "何欢", "", "18638261217", None, "NONE", 100, 10000, 1),
    (19, "mock-openid-cyx19", "陈雨欣", "陈雨欣", "2022010319", "13839261218", 3, "APPROVED", 100, 9000, 25),
    (20, "mock-openid-wy20", "吴悠", "吴悠", "2022010320", "13938261219", 3, "APPROVED", 100, 9000, 23),
    (21, "mock-openid-zt21", "张婷", "张婷", "2021010321", "15038261220", 4, "APPROVED", 100, 9000, 21),
    (22, "mock-openid-lh22", "李浩", "李浩", "2021010322", "18638261221", 4, "APPROVED", 100, 9000, 19),
    (23, "mock-openid-sy23", "沈阳", "沈阳", "2022010423", "13839261222", 6, "APPROVED", 100, 9000, 17),
    (24, "mock-openid-xy24", "徐阳", "徐阳", "2022010424", "13938261223", 6, "APPROVED", 100, 9000, 15),
    (25, "mock-openid-gy25", "高宇", "高宇", "2022010525", "15039261224", 2, "APPROVED", 100, 9000, 13),
    (26, "mock-openid-fy26", "方莹", "方莹", "2022010526", "18639261225", 2, "APPROVED", 100, 9000, 11),
    (27, "mock-openid-hm27", "黄敏", "黄敏", "2022010627", "13839261226", 5, "APPROVED", 100, 9000, 9),
    (28, "mock-openid-lw28", "罗伟", "罗伟", "2022010628", "13938261227", 5, "APPROVED", 100, 9000, 7),
]

user_rows = []
for (uid, op, nick, real, sno, phone, sid, st, credit, bal, days) in user_defs:
    created = ago(days=days)
    auth_time = ago(days=days - 1) if st == "APPROVED" else None
    card = "/images/placeholder.png" if st == "APPROVED" else None
    user_rows.append((uid, op, nick, "/images/avatar-default.png", phone, sid, st,
                      real if st == "APPROVED" else None,
                      sno if st == "APPROVED" else None,
                      card, auth_time, credit, bal, 0, created, created))
insert("t_user", ["id", "openid", "nickname", "avatar", "phone", "school_id", "auth_status",
                  "real_name", "student_no", "student_card", "auth_time", "credit_score",
                  "balance", "status", "create_time", "update_time"], user_rows)

# ---------------- 认证申请（供管理员审核演示） ----------------
insert("t_school_auth", ["id", "user_id", "school_id", "real_name", "student_no", "student_card",
                         "status", "reviewer_id", "review_time", "create_time", "update_time"], [
    (1, 17, 1, "许诺", "3122020117", "/images/placeholder.png", "PENDING", None, None, ago(hours=6), ago(hours=6)),
    (2, 2, 1, "王浩然", "3122020102", "/images/placeholder.png", "APPROVED", 1, ago(days=50), ago(days=52), ago(days=50)),
    (3, 3, 1, "林满", "3122020103", "/images/placeholder.png", "APPROVED", 1, ago(days=47), ago(days=49), ago(days=47)),
    (4, 18, 1, "何欢", "2022010199", "/images/placeholder.png", "REJECTED", 1, ago(days=1), ago(days=1), ago(days=1)),
])

# ---------------- 拍品 ----------------
# id, seller, school, category, title, description, condition, start_price(fen), ai_min, ai_max, days_ago
item_defs = [
    (1, 2, 1, 1, "考研数学全套资料（张宇+李永乐）", "高数18讲、线代辅导讲义、概率论，自己考完研留下的，写划不多，无缺页。张宇闭关修炼那本有笔记，介意的同学慎拍。图书馆或宿舍楼下面交。", "九成新", 3000, 2800, 4200, 12),
    (2, 3, 1, 2, "AirPods 二代（配无线充电盒）", "用了两年，电池还行，单边续航大概4小时。耳塞换过新的，盒子有轻微划痕。支持验机，焦作校区面交。", "九成新", 28000, 25000, 32000, 10),
    (3, 4, 1, 4, "二手折叠自行车（校园单车）", "捷安特折叠款，骑了两年，刹车和变速都正常，轮胎去年换过。有轻微掉漆，不影响骑。宿舍楼下试车。", "八成新", 12000, 10000, 15000, 9),
    (4, 5, 1, 3, "宿舍护眼小台灯（充电款）", "三档色温，充一次能用一周。毕业带不走，灯罩干净无破损。附赠充电线。", "九成新", 2500, 2000, 3500, 8),
    (5, 6, 1, 5, "学院风卫衣 L码 藏青色", "去年双十一买的，穿了两次，洗过一次。没有起球没有变形，L码偏大，175左右都能穿。", "九成新", 4500, 4000, 6000, 8),
    (6, 7, 1, 2, "机械键盘 87键 茶轴", "自己组的一把，茶轴手感很舒服，键帽换过PBT。灯光正常，无失灵键。附送拔键器和备用键帽。", "九成新", 12000, 10000, 15000, 7),
    (7, 8, 1, 1, "雅思红宝书+剑桥真题套装", "考雅思用的，真题只做了两套，词汇书有少量笔记。适合准备留学的学弟学妹。", "八成新", 2000, 1800, 2800, 7),
    (8, 9, 1, 4, "篮球 斯伯丁 七号球", "室外场打了一学期，外皮有一点磨损，气嘴正常，弹性没问题。再送一个打气筒。", "八成新", 5000, 4500, 6500, 6),
    (9, 10, 1, 6, "民谣吉他 41寸", "入门用的吉他，音准没问题，指板干净。弦是上个月换的。配琴包、变调夹、拨片。", "九成新", 18000, 15000, 22000, 6),
    (10, 1, 1, 2, "索尼蓝牙耳机 WH-CH510", "自己用的，降噪一般但音质不错，续航很顶。耳朵敏感的建议先试戴。盒子说明书都在。", "九成新", 15000, 13000, 18000, 5),
    (11, 2, 1, 3, "膳魔师保温杯 500ml", "全新的，朋友送的重复了。保温效果很好，杯盖密封圈完好。颜色是雾霾蓝。", "全新", 8000, 7000, 10000, 5),
    (12, 3, 1, 5, "双肩背包 15.6寸电脑包", "背了一年，肩带有点脏但没坏，电脑隔层能放下15.6寸。有多口袋，适合上课背。", "九成新", 6000, 5000, 8000, 4),
    (13, 4, 1, 1, "高等数学 同济第七版 上下册", "大一教材，保存得很好，几乎没有笔记。上下册一起出，适合新生预习。", "九成新", 1800, 1500, 2500, 4),
    (14, 5, 1, 7, "绘图工具套装（丁字尺+三角板）", "工程制图课用的，尺子没有断裂，量角器有点泛黄。一套出，适合大一新生。", "八成新", 1500, 1200, 2000, 3),
    (15, 6, 1, 2, "小米充电宝 20000mAh", "容量实在，能给手机充三四次。外壳有轻微磕碰，接口都正常。附赠短线。", "九成新", 6000, 5000, 8000, 3),
    (16, 11, 3, 1, "考研英语真题（2010-2025）", "郑大考研上岸出的，真题很全，阅读部分有详细笔记。适合英语基础一般的同学。", "九成新", 3500, 3000, 4500, 7),
    (17, 12, 3, 2, "iPad 2019 32G WiFi版", "看网课用的，屏幕无划痕，电池健康85%左右。配原装充电线和保护壳。郑大面交。", "八成新", 85000, 78000, 95000, 6),
    (18, 11, 3, 4, "瑜伽垫 + 拉力带套装", "健身卡到期不练了，垫子6mm厚，无异味，清洗过。拉力带三条一起送。", "九成新", 3500, 3000, 4500, 5),
    (19, 13, 4, 1, "汉语言文学专业教材套装", "古代文学、现代文学、语言学概论等八本，河大中文系教材，笔记较少。", "八成新", 4000, 3500, 5500, 6),
    (20, 13, 4, 6, "复古胶片相机（可以拍）", "朋友给的胶片机，快门正常，测光准。附一卷胶卷，拍完可以自己洗。喜欢摄影的来。", "八成新", 12000, 10000, 15000, 4),
    (21, 14, 6, 7, "工程制图工具套装", "华水水利专业用的，丁字尺、三角板、圆规齐全，没有缺件。适合制图课。", "九成新", 2000, 1800, 2800, 5),
    (22, 15, 2, 3, "宿舍小型冰箱 50L", "职院毕业出的，冷藏正常，噪音不大。搬宿舍带不走，自提。有轻微使用痕迹。", "八成新", 15000, 13000, 18000, 4),
]

# 拍品图片：真实感实拍图（与 sql/apply-images.sql 对应）
# 图片放在 server/uploads/generated/，URL 用局域网 IP，真机端 utils/image.js 会自动转 base64
IMAGE_HOST = "http://10.228.62.133:8080"
item_images = {
    1: "exam-book", 2: "earphone", 3: "bicycle", 4: "desk-lamp",
    5: "hoodie", 6: "keyboard", 7: "ielts", 8: "basketball",
    9: "guitar", 10: "earphone", 11: "bottle", 12: "backpack",
    13: "exam-book", 16: "exam-book", 17: "ipad", 18: "basketball",
    19: "exam-book", 20: "guitar", 22: "bottle",
}

item_rows = []
for (iid, seller, school, cat, title, desc, cond, price, amin, amax, days) in item_defs:
    created = ago(days=days)
    img_name = item_images.get(iid)
    images = ('["%s/uploads/generated/%s.jpg"]' % (IMAGE_HOST, img_name)) if img_name else '["/images/placeholder.png"]'
    item_rows.append((iid, seller, school, cat, title, desc,
                      images, cond, amin, amax, "ON_SALE", None, created, created))
insert("t_item", ["id", "seller_id", "school_id", "category_id", "title", "description", "images",
                  "condition", "ai_suggest_min", "ai_suggest_max", "status", "reject_reason",
                  "create_time", "update_time"], item_rows)

# ---------------- 拍卖场次 ----------------
# 规划：1-9 ONGOING，10-17 FINISHED(成交)，18-20 FAILED(流拍)，21-22 PENDING(待审)
auction_plan = []
# 进行中：9 场，第 1、2 场卖家是用户1（本人），便于「我发布的」展示
for iid in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]:
    pass
ongoing_items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # 10 场进行中
finished_items = [11, 12, 13, 14, 15, 16, 17, 19, 20]  # 9 场已成交
failed_items = [18, 21, 22]  # 3 场流拍
pending_items = []  # 待审用额外场次（item 状态也要 PENDING，见下）

item_by_id = {x[0]: x for x in item_defs}

auction_rows = []
auction_meta = {}  # aid -> dict(item, school, seller, start_price, status, bid_count, current_price, winner)

aid = 1
# 进行中
for iid in ongoing_items:
    it = item_by_id[iid]
    seller, school, base = it[1], it[2], it[7]
    start = ago(hours=random.randint(1, 8))
    end = NOW + timedelta(hours=random.randint(2, 30))
    nbid = random.randint(2, 6)
    inc = 100 if base < 10000 else (200 if base < 50000 else 1000)
    price = base + inc * nbid
    auction_rows.append((aid, iid, seller, school, base, inc, None, 1000, 1440,
                         start, end, end, 0, price, None, nbid, "ONGOING", 0, start, start))
    auction_meta[aid] = dict(item=iid, school=school, seller=seller, price=price,
                             status="ONGOING", bids=nbid, inc=inc, start=start, end=end)
    aid += 1

# 已成交
for iid in finished_items:
    it = item_by_id[iid]
    seller, school, base = it[1], it[2], it[7]
    days_ago = random.randint(2, 9)
    start = ago(days=days_ago, hours=2)
    end = ago(days=max(1, days_ago - 1), hours=3)
    nbid = random.randint(2, 5)
    inc = 100 if base < 10000 else (200 if base < 50000 else 1000)
    price = base + inc * nbid
    auction_rows.append((aid, iid, seller, school, base, inc, None, 1000, 1440,
                         start, end, end, 0, price, None, nbid, "FINISHED", nbid, start, end))
    auction_meta[aid] = dict(item=iid, school=school, seller=seller, price=price,
                             status="FINISHED", bids=nbid, inc=inc, start=start, end=end)
    aid += 1

# 流拍
for iid in failed_items:
    it = item_by_id[iid]
    seller, school, base = it[1], it[2], it[7]
    start = ago(days=random.randint(3, 8), hours=1)
    end = ago(days=random.randint(1, 2), hours=5)
    inc = 100
    auction_rows.append((aid, iid, seller, school, base, inc, None, 1000, 1440,
                         start, end, end, 0, base, None, 0, "FAILED", 0, start, end))
    auction_meta[aid] = dict(item=iid, school=school, seller=seller, price=base,
                             status="FAILED", bids=0, inc=inc, start=start, end=end)
    aid += 1

insert("t_auction", ["id", "item_id", "seller_id", "school_id", "start_price", "increment",
                     "buyout_price", "deposit", "duration_minutes", "start_time", "end_time",
                     "original_end_time", "extend_count", "current_price", "current_winner_id",
                     "bid_count", "status", "version", "create_time", "update_time"], auction_rows)

# ---------------- 出价流水 ----------------
# 同校用户才可出价（遵守多校隔离）
users_by_school = {}
for u in user_defs:
    if u[7] == "APPROVED" and u[6]:
        users_by_school.setdefault(u[6], []).append(u[0])

bid_rows = []
bid_id = 1
winner_by_auction = {}
for a_id, meta in auction_meta.items():
    if meta["bids"] == 0:
        continue
    candidates = [u for u in users_by_school.get(meta["school"], []) if u != meta["seller"]]
    if not candidates:
        raise RuntimeError("no bidder for school=%s seller=%s" % (meta["school"], meta["seller"]))
    span = (meta["end"] - meta["start"]).total_seconds()
    for j in range(meta["bids"]):
        uid = candidates[j % len(candidates)]
        price = meta["price"] - meta["inc"] * (meta["bids"] - 1 - j)
        t = meta["start"] + timedelta(seconds=span * (j + 1) / (meta["bids"] + 1))
        st = "LEADING" if j == meta["bids"] - 1 and meta["status"] == "ONGOING" else (
             "WINNING" if j == meta["bids"] - 1 and meta["status"] == "FINISHED" else "OUTBID")
        bid_rows.append((bid_id, a_id, uid, price, t, st))
        if j == meta["bids"] - 1:
            winner_by_auction[a_id] = uid
        bid_id += 1

# 回填 current_winner_id（用 UPDATE，因为 INSERT 时未知）
winner_updates = []
for a_id, uid in winner_by_auction.items():
    winner_updates.append("UPDATE t_auction SET current_winner_id=%d WHERE id=%d;" % (uid, a_id))

insert("t_bid_record", ["id", "auction_id", "user_id", "price", "bid_time", "status"], bid_rows)
for s in winner_updates:
    add(s)
add("")

# ---------------- 订单 ----------------
order_rows = []
oid = 1
for a_id, meta in auction_meta.items():
    if meta["status"] != "FINISHED":
        continue
    winner = winner_by_auction[a_id]
    it = item_by_id[meta["item"]]
    if oid % 4 == 0:
        ostatus, pstatus, paid_at = "COMPLETED", "UNPAID", None
        pay_no = None
    else:
        ostatus = "COMPLETED" if oid % 3 != 0 else "PENDING_TRADING"
        pstatus = "PAID" if oid % 3 != 0 else "UNPAID"
        paid_at = meta["end"] + timedelta(minutes=18) if pstatus == "PAID" else None
        pay_no = "PAY2026120%04d" % oid if pstatus == "PAID" else None
    place = random.choice(["图书馆一楼大厅", "宿舍楼门口", "东操场西门", "教学楼A座门厅"])
    order_rows.append((
        oid, "AU2026120%04d" % oid, a_id, meta["item"], winner, meta["seller"],
        meta["price"], ostatus, "OFFLINE", place,
        meta["end"] + timedelta(days=1) if ostatus == "COMPLETED" else None,
        pstatus, pay_no, "MOCK" if pstatus == "PAID" else None, meta["price"],
        "MOCK%s" % oid if pstatus == "PAID" else None, paid_at,
        meta["end"], meta["end"] + timedelta(days=1)))
    oid += 1

insert("t_order", ["id", "order_no", "auction_id", "item_id", "buyer_id", "seller_id", "deal_price",
                   "status", "trade_type", "trade_place", "completed_at", "pay_status", "pay_no",
                   "pay_provider", "pay_amount", "transaction_id", "paid_at", "create_time", "update_time"], order_rows)

# ---------------- 互评 ----------------
review_rows = []
rid = 1
for o in order_rows:
    if o[7] != "COMPLETED":
        continue
    oid_, buyer, seller = o[0], o[4], o[5]
    buyer_comment = random.choice([
        "学长人很好，东西和描述一致，交易很顺利！",
        "物品成色不错，价格实在，面交很准时，推荐！",
        "沟通很耐心，还送了小配件，下次还找学长买~",
        "东西完好，和图片一样，交易过程很顺畅。",
    ])
    seller_comment = random.choice([
        "买家很爽快，准时到场，交易愉快！",
        "学弟很好说话，东西喜欢就好，欢迎下次再来。",
        "沟通顺畅，付款及时，好评！",
    ])
    t = o[17] + timedelta(hours=random.randint(2, 20))
    review_rows.append((rid, oid_, buyer, seller, random.choice([5, 5, 5, 4]),
                        buyer_comment, "描述相符,交易准时,态度友好", t))
    rid += 1
    review_rows.append((rid, oid_, seller, buyer, 5, seller_comment, "爽快买家,准时付款", t + timedelta(minutes=5)))
    rid += 1

insert("t_review", ["id", "order_id", "from_user", "to_user", "rating", "content", "tags", "create_time"], review_rows)

# ---------------- 收藏 / 消息 / 举报 / 订阅 ----------------
fav_rows = []
for i, a_id in enumerate([1, 2, 3, 5, 6, 8, 11, 12, 16, 17, 19, 20], start=1):
    uid = 1 if i % 3 == 0 else (2 + i % 8)
    fav_rows.append((i, uid, a_id, ago(hours=random.randint(1, 72))))
insert("t_favorite", ["id", "user_id", "auction_id", "create_time"], fav_rows)

notif_rows = []
nid = 1
for a_id, meta in auction_meta.items():
    if meta["bids"] > 0:
        notif_rows.append((nid, meta["seller"], "AUCTION_LOSE", "拍品有新出价",
                           "你发布的拍品「%s」有新出价，当前价 ¥%.2f" %
                           (item_by_id[meta["item"]][4], meta["price"] / 100),
                           a_id, 0 if nid % 3 else 1, meta["start"] + timedelta(minutes=5)))
        nid += 1
for o in order_rows:
    if o[7] == "COMPLETED":
        notif_rows.append((nid, o[4], "AUCTION_WIN", "恭喜中标",
                           "你中标了「%s」，请在 24 小时内联系卖家交割" %
                           item_by_id[o[3]][4], o[2], 0 if nid % 2 else 1, o[17]))
        nid += 1
notif_rows.append((nid, 17, "AUDIT_RESULT", "认证审核中", "你的学生证认证已提交，请等待管理员审核", None, 0, ago(hours=6)))
insert("t_notification", ["id", "user_id", "type", "title", "content", "ref_id", "is_read", "create_time"], notif_rows)

insert("t_report", ["id", "reporter_id", "target_type", "target_id", "reason", "status",
                    "handler_id", "handle_result", "create_time", "update_time"], [
    (1, 3, "ITEM", 18, "图片和描述好像不太一致，想请管理员看一下", "PENDING", None, None, ago(hours=8), ago(hours=8)),
    (2, 5, "ITEM", 22, "嘶，这个价格感觉有点高，是不是标错了", "RESOLVED", 1, "已联系卖家核实，价格属实", ago(days=3), ago(days=2)),
])

insert("t_subscribe", ["id", "user_id", "auction_id", "status", "create_time"], [
    (1, 3, 2, "SUBSCRIBED", ago(hours=5)),
    (2, 7, 3, "SUBSCRIBED", ago(hours=4)),
    (3, 9, 6, "SUBSCRIBED", ago(hours=3)),
])

# ---------------- 资金 / 信用流水 ----------------
acc_rows = []
acc_id = 1
for u in user_defs:
    uid, days = u[0], u[10]
    acc_rows.append((acc_id, uid, "GIFT", 10000, 10000, "REGISTER", None, "注册赠送 100 元体验金", ago(days=days)))
    acc_id += 1
for o in order_rows:
    if o[11] == "PAID":
        amount = -o[14]
        acc_rows.append((acc_id, o[4], "DEDUCT", amount, 10000 + amount, "ORDER", o[0], "支付订单 %s" % o[1], o[16]))
        acc_id += 1
insert("t_account_log", ["id", "user_id", "type", "amount", "balance_after", "ref_type", "ref_id",
                         "remark", "create_time"], acc_rows)

credit_rows = []
cid = 1
for o in order_rows:
    if o[7] == "COMPLETED":
        credit_rows.append((cid, o[4], 2, "交易完成，信用分+2", o[0], o[17] + timedelta(hours=1)))
        cid += 1
credit_rows.append((cid, 18, -5, "认证材料不实，信用分-5", None, ago(days=1)))
insert("t_credit_log", ["id", "user_id", "change_value", "reason", "ref_id", "create_time"], credit_rows)

add("-- END OF SEED")
add("")

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines))

print("SQL written:", OUT)
print("users=%d items=%d auctions=%d bids=%d orders=%d reviews=%d notifications=%d" %
      (len(user_rows), len(item_rows), len(auction_rows), len(bid_rows),
       len(order_rows), len(review_rows), len(notif_rows)))
print("ONGOING=%d FINISHED=%d FAILED=%d" % (len(ongoing_items), len(finished_items), len(failed_items)))
