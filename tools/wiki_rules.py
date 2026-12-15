#!/usr/bin/env python3
"""study-wiki 可机检规则库（R20 五倍基线终轮 · 终检与发布准备增强）。

把 R01–R12 已修问题与结构约束沉淀为纯函数，供 link_check.py 与
regression_check.py 共用。所有函数只把问题描述写入传入的 errors 列表，
不抛异常、不打印、不写文件；只依赖 Python 标准库。

规则分组：
- frontmatter：字段必需且类型正确、禁未声明字段、byline 与 subject 一致、
  knowledge_points / points 与实际编号一致（R05 规范完善）；
- 学段/轮次映射：stage 与 round 错配（如 R05 写「必修二」）直接报错；
  R06 为选择性必修一（深化），R07/R08 为选择性必修二/下册（R08 深化），
  R09 为选择性必修三（语文「选择性必修中册」），R10 为选择性必修三深化
  （与 R09 同学段），R11 为综合专题（高一高二综合，跨学段专题轮），
  R12 为综合专题 深化（高一高二综合深化，须用带「深化」的区分性文件名），
  R13 为高三一轮复习（知识梳理，九科统一，文件名带「一轮复习」区分），
  写入前必须查同名，均已加入映射表；
- 结构：章节知识点连续编号与四段结构；速查表中文层级 / 要点连续编号、
  表格各行列数一致（R08 新增）；chapter/title 与正文 H1 同步（R08 新增）；
- 轮次：README 示例轮次不得落后于当前轮次、禁「无需手工登记 R01/R02」旧字面量；
- 回归：叠词、繁体字、错误引文、术语错配（R01–R04 已修问题模式）；
- 已修问题防复现：check_r05_fixes（R06 新增 9 项）、check_r06_fixes
  （R07 新增 13 项）、check_r07_fixes（R08 新增 7 项）、check_r08_fixes
  （R09 新增 6 组，见 R09 批次规划第六节）；
- 五倍基线：check_fivex_baseline 对 R08 起强制 405 章/2025 点/165 表/每表 12 点；
- 反错配/反模板（R09 新增）：check_title_content_consistency（H1 与知识点关键词
  重合度）、check_template_repetition（同章 5 点不得同句式）、check_point_title_mapping
  （速查表要点对应表名），只对 R09+ 生效，避免误报前轮旧命名习惯；
- R10 新增：check_four_part_semantic_mapping（四段语义对应本章标题与知识点，
  防邻章邻点循环错位）、check_intro_sentence_period（每章导语句须完整句且句末句号）、
  check_r09_fixes（R09 已修 5 组问题防复现：carefully / 绝对零度下限零开 /
  发展方式 / 导语句句号 / 台账数字）。前三项只对 R10+ 生效。
- R11 新增：check_r10_fixes（R10 已修 4 组问题防复现：2-溴丙烷有机命名 /
  概念五种基本关系 / 气体定律条件前提不可互换 / 台账 2710·2698·11 之 20）。
  只对 R11+ 生效；STAGE_ROUND_MAP 纳入 R11（综合专题/高一高二综合）。
  R12 维持该规则按 HBr/Br₂ 试剂区分的正确口径，不回退为「一律禁止二溴丙烷」。
- R12 新增：check_r11_fixes（R11 已修 5 组问题防复现：Br₂/HBr 试剂口径 /
  wiki_rules 规则口径 / 地质作用侵蚀与堆积 / 自治机关残句 / 台账数字）。
  只对 R12+ 生效；STAGE_ROUND_MAP 纳入 R12（综合专题深化/高一高二综合深化）。
- R13 新增：check_r12_fixes（R12 已修 3 组问题防复现：免疫术语「细胞因子」
  禁旧称「淋巴因子」/ NaCl 电子式须写中括号氯离子并标 8 电子与负电荷 /
  台账 3850·3838·13·20·306）。只对 R13+ 生效；STAGE_ROUND_MAP 纳入 R13
  （高三一轮复习/高三复习/一轮复习/复习）。check_r10_fixes、check_r11_fixes
  维持既有口径，不回退。
- R14 新增：check_r13_fixes（R13 已修 3 组问题防复现：生态学数量关系「捕捞后
  使种群数量维持在 K/2 左右，此时增长速率最大，有利于持续获得高产」禁「K 值时
  增长速率最大/维持 K 值高产」/ 生物术语统一「年龄结构」禁「年龄组成」/
  台账 4420·4408·14·20·351）。只对 R14+ 生效；STAGE_ROUND_MAP 纳入 R14
  （高三一轮复习深化/高三一轮复习/高三复习/一轮复习/复习/深化，九科统一，
  须用带「深化」的区分性文件名防覆盖）。check_r10_fixes、check_r11_fixes、
   check_r12_fixes 维持既有口径，不回退。
- R15 新增：check_r14_fixes（R14 已修 3 组问题防复现：政治教材口径「发展是和平的
  保障/重要保障」禁「基础/重要基础」/ 跨轮同主题口径一致性 R13·R14·R15 统一
  「保障」/ 台账 4990·4978·15 之 20·396）。只对 R15+ 生效；STAGE_ROUND_MAP
  纳入 R15（高三二轮/高三二轮专题突破/二轮复习/专题突破，九科统一，
  须用带「突破」的区分性文件名防覆盖）。另设 check_r14_cross_round_wording
  对 R13–R15 同主题表述做全量一致性比对。check_r10_fixes、check_r11_fixes、
  check_r12_fixes、check_r13_fixes 维持既有口径，不回退。
- R16 新增：check_r15_fixes（R15 已修 2 组问题防复现：政治教材口径「经济全球化
  的实质是以发达资本主义国家为主导的，要趋利避害」禁写成「本质是资源在全球
  范围优化配置」/「本质是资源在全球范围内的配置」/ 台账 5560·5548·16 之 20·441）。
  只对 R16+ 生效，避免把 R05 等历史轮次的旧表述误判为缺陷；另设
  check_r15_cross_round_wording 对 R15/R16 同主题表述做全量一致性比对。
  check_r10_fixes、check_r11_fixes、check_r12_fixes、check_r13_fixes、
  check_r14_fixes 维持既有口径，不回退。
- R17 新增：check_r16_fixes（R16 已修 2 组问题防复现：地理《地球运动》规律须限定
  「北半球北回归线以北某地夏至日昼长夜短且正午太阳位于正南」禁泛写「北半球某地」/
  台账 6130·6118·17 之 20·486）。只对 R17+ 生效，避免把 R01–R15 历史轮次的泛写
  误判为缺陷；另设 check_r16_cross_round_wording 对 R16/R17 同主题表述做全量
  一致性比对。check_r10_fixes、check_r11_fixes、check_r12_fixes、check_r13_fixes、
  check_r14_fixes、check_r15_fixes 维持既有口径，不回退。
- R18 新增：check_r17_fixes（R17 已修 2 组问题防复现：历史《政治制度速查》阶段结论
  统一「明代废丞相、清代设军机处使君主专制达到顶峰」禁单独写「明代废丞相使专制
  达到顶峰」/ 台账 6700·6688·18 之 20·531）。只对 R18+ 生效，避免把 R01–R17
  历史轮次的旧表述误判为缺陷；另设 check_r17_cross_round_wording 对 R17/R18
  同主题（政治制度·君主专制顶峰阶段结论）表述做全量一致性比对。
  check_r10_fixes、check_r11_fixes、check_r12_fixes、check_r13_fixes、
  check_r14_fixes、check_r15_fixes、check_r16_fixes 维持既有口径，不回退。
- R19 新增：check_r18_fixes（R18 已修 2 组问题防复现：地理规律条件精确化——
  「正午太阳方位规律：夏至日正午太阳位于正南只适用于北半球北回归线以北某地」
  不得扩大为「昼夜长短规律只适用于北回归线以北」/ 台账 7270·7258·19 之 20·576）。
  只对 R19+ 生效，避免把 R01–R18 历史轮次的旧表述误判为缺陷；另设
  check_r18_cross_round_wording 对 R17/R18/R19 同主题（地理规律适用条件）表述
  做全量一致性比对。STAGE_ROUND_MAP 纳入 R19（全量查漏补缺/查漏补缺/补缺/
  综合查漏，九科统一，须用带「查漏补缺」的区分性文件名防覆盖）。
  check_r10_fixes、…、check_r17_fixes 维持既有口径，不回退。
- R20 新增：check_r19_fixes（R19 撰写期已修 2 组问题防复现：全反射须「光从光密
  介质射向光疏介质且入射角大于临界角」禁写成「光从光疏射向光密」/ 磁通量 Φ=BS
  归物理、禁写入数学区与非物理学科资料 / 台账 7840·7828·20 之 20·621；辨析
  语境「误认为…须…」「若从…不发生」不误报）。只对 R20+ 生效，避免把 R01–R19
  历史轮次的旧表述误判为缺陷；另设 check_r19_cross_round_wording 对 R18/R19/R20
  同主题（全反射条件）表述做全量一致性比对。STAGE_ROUND_MAP 纳入 R20（终检与
  发布准备/终检/发布准备/终检复核，九科统一，须用带「终检」的区分性文件名防覆盖）。
  check_r10_fixes、…、check_r18_fixes 维持既有口径，不回退。
"""
import re

# —— 结构正则 ——
RE_FM = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
RE_KP = re.compile(r"^##\s+知识点\s*(\d+)\s*[：:]", re.M)
# R09 反错配：捕获知识点名（用于标题—内容一致性 / 模板重复检测）。
RE_KP_NAME = re.compile(r"^##\s+知识点\s*\d+\s*[：:]\s*(.+?)\s*$", re.M)
RE_H3 = re.compile(r"^###\s+(.+?)\s*$", re.M)
RE_CN = re.compile(r"^##\s+([一二三四五六七八九十]+)\s*[、．.]", re.M)
RE_ROW = re.compile(r"^\|\s*(\d+)\s*\|", re.M)
RE_SUBJ_BYLINE = re.compile(r"^>\s*学科[：:]\s*([^｜|\n]+?)\s*[｜|]", re.M)
RE_CS_SUBJ_BYLINE = re.compile(r"^>\s*\*\*学科\*\*[：:]\s*([^｜|\n]+?)\s*[｜|]", re.M)
RE_CS_TYPE_BYLINE = re.compile(r"^>\s*\*\*类型\*\*[：:]\s*([^｜|\n]+?)\s*[｜|]", re.M)

CN_NUM = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6,
          "七": 7, "八": 8, "九": 9, "十": 10}
CH_REQUIRED = ("subject", "code", "stage", "chapter", "knowledge_points", "round")
CS_REQUIRED = ("title", "subject", "subject_code", "type", "stage", "round", "points")
# R05 规范完善：显式允许的字段集合（未声明字段一律拦截）。
# 章节仅六个字段；速查表另有 id / keywords（keywords 允许列表写法）。
CH_ALLOWED = CH_REQUIRED
CS_ALLOWED = CS_REQUIRED + ("id", "keywords")
INT_FIELDS = ("knowledge_points", "points")
FOUR_PARTS = ("定义原理", "关键公式结论", "典型例题", "易错点提示")

# 学段/轮次映射表：每轮允许的学段关键词（归一化后做子串匹配）。
# R01 必修上/必修一；R02 深化；R03 必修下/必修二；R04 深化；
# R05 选择性必修一/上册；R06 选择性必修一/上册（深化）；
# R07 选择性必修二/下册（语文「选择性必修下册」）；
# R08 选择性必修二/下册（深化，别名与 R07 相同，须防同名覆盖）；
# R09 选择性必修三（语文「选择性必修中册」），与 R07/R08 同学段不同，写入前仍查同名；
# R10 选择性必修三深化（与 R09 同学段，写入前逐一查同名）；
# R11 综合专题（高一高二综合），跨学段专题轮，写入前逐一查同名；
# R12 综合专题 深化（高一高二综合深化），须用带「深化」的区分性文件名；
# R13 高三一轮复习（知识梳理），九科统一，文件名带「一轮复习」区分；
# R14 高三一轮复习 深化（九科统一，与 R13 同学段，文件名带「深化」区分）；
# R15 高三二轮 专题突破（九科统一，文件名带「突破」区分，与 R13/R14 复习轮区分）；
# R17 高三三轮 模拟与速查强化（九科统一，文件名带「强化」区分前轮）；
# R18 高三三轮 深化（九科统一，与 R17 同学段，文件名带「深化」区分前轮）；
# R19 全量查漏补缺（九科统一，文件名带「查漏补缺」区分前轮）；
# R20 终检与发布准备（九科统一，文件名带「终检」区分前轮）；
# R21+ 未收录自动放行。未收录的未来轮次跳过校验，避免硬编码阻断长期推进。
STAGE_ROUND_MAP = {
    "R01": ("必修一", "必修上", "必修第一册", "纲要上"),
    "R02": ("必修一", "必修上", "必修第一册", "纲要上", "深化"),
    "R03": ("必修二", "必修下", "必修第二册", "纲要下"),
    "R04": ("必修二", "必修下", "必修第二册", "纲要下", "深化"),
    "R05": ("选择性必修一", "选择性必修上", "选择性必修第一册", "选必一", "选必上"),
    "R06": ("选择性必修一", "选择性必修上", "选择性必修第一册", "选必一", "选必上"),
    "R07": ("选择性必修二", "选择性必修下册", "选择性必修第二册", "选必二", "选必下"),
    # R08 与 R07 同学段（选择性必修二 深化）：必须靠区分性文件名避免覆盖。
    "R08": ("选择性必修二", "选择性必修下册", "选择性必修第二册", "选必二", "选必下", "深化"),
    # R09 选择性必修三；语文用「选择性必修中册」，其余学科用「选择性必修三」。
    "R09": ("选择性必修三", "选择性必修中册", "选择性必修第三册", "选必三", "选必中"),
    # R10 选择性必修三深化（与 R09 同学段，须用带「深化」的区分性文件名防覆盖）。
    "R10": ("选择性必修三", "选择性必修中册", "选择性必修第三册", "选必三", "选必中", "深化"),
    # R11 综合专题（高一高二综合）：跨学段专题轮，须用带「综合专题」的区分性文件名防覆盖。
    "R11": ("综合专题", "高一高二综合", "综合", "专题"),
    # R12 综合专题 深化（高一高二综合深化）：与 R11 同学段，须用带「深化」的区分性文件名防覆盖。
    "R12": ("综合专题深化", "综合专题", "高一高二综合深化", "高一高二综合", "深化", "综合", "专题"),
    # R13 高三一轮复习（知识梳理）：进入复习轮，须用带「一轮复习」的区分性文件名防覆盖。
    "R13": ("高三一轮复习", "高三复习", "一轮复习", "复习"),
    # R14 高三一轮复习 深化（与 R13 同学段）：须用带「深化」的区分性文件名防覆盖。
    "R14": ("高三一轮复习深化", "高三一轮复习", "高三复习", "一轮复习深化",
            "一轮复习", "复习深化", "复习", "深化"),
    # R15 高三二轮 专题突破：九科统一，文件名带「突破」区分前轮复习内容。
    "R15": ("高三二轮", "高三二轮专题突破", "高三二轮复习", "二轮复习",
            "专题突破", "二轮专题突破", "突破"),
    # R16 高三二轮 深化：九科统一，与 R15 同学段，文件名带「深化」区分前轮
    # （R14「深化」属一轮复习、R15「突破」属二轮专题，均须靠跨轮同名预检防覆盖）。
    "R16": ("高三二轮", "高三二轮深化", "高三二轮专题深化", "高三二轮复习",
            "二轮复习", "深化", "突破"),
    # R17 高三三轮 模拟与速查强化：九科统一，与 R16 同学段（高三复习），
    # 文件名带「强化」区分前轮（R15「突破」/R16「深化」），须靠跨轮同名预检防覆盖。
    "R17": ("高三三轮", "高三三轮模拟", "高三三轮模拟强化", "高三三轮速查强化",
            "三轮复习", "模拟强化", "强化"),
    # R18 高三三轮 深化：九科统一，与 R17 同学段（高三三轮复习），
    # 文件名带「深化」区分前轮（R15「突破」/R16「深化」/R17「强化」），
    # 须靠跨轮同名预检防覆盖（尤其与 R10/R12/R14/R16 的「深化」同名）。
    "R18": ("高三三轮", "高三三轮深化", "高三三轮模拟深化", "高三三轮速查深化",
            "三轮复习", "三轮深化", "模拟深化", "深化"),
    # R19 全量查漏补缺：九科统一，文件名带「查漏补缺」区分前轮（R15「突破」/
    # R16「深化」/R17「强化」/R18「深化」），须靠跨轮同名预检防覆盖。
    "R19": ("全量查漏补缺", "查漏补缺", "补缺", "综合查漏"),
    # R20 终检与发布准备：九科统一，文件名带「终检」区分前轮（R15「突破」/
    # R16「深化」/R17「强化」/R18「深化」/R19「查漏补缺」），须靠跨轮同名预检防覆盖。
    "R20": ("终检与发布准备", "终检", "发布准备", "终检复核"),
}

# —— 回归规则词表（R01–R03 已修问题）——
# 叠词需避开合法重叠：如「有目的的放大」（目的+的）、成语「小时了了」。
DUP_PATTERNS = ((r"(?<!目)的的", "的的"), (r"(?<!时)了了", "了了"))
# 仅收录「简体文本中不应出现」的常见繁体字，避免误伤规范简体术语。
TRAD_CHARS = set(
    "後裡裏為爲與學國過還這個們來時說對開關實現發長門問間體點數據應該當"
    "業進種將無邊際廠廣東車馬鳥魚貝頁題風雲電壓縮氣溫熱凍準則內岡嶺巖"
    "辭達運動態變規離線徑質術語義識級結構雙親賽備註釋違環護養餘張強"
    "歸納驗證處尋導報價響庫訊網絡瀏覽節醫療歲幾條係絲細"
)
WRONG_QUOTES = {"血飞白练": "血溅白练"}

# 五倍新基线（R08 起生效）：政策下限，只用于规则校验，不参与内容数量推导。
# 生成器仍按磁盘真实文件统计；本表仅用于检查「已开始写入的轮次」是否达到下限。
FIVEX_EFFECTIVE_ROUND = 8
ROUND_BASELINE = {
    "chapters": 405,            # 9 科 × 45 章
    "knowledge_points": 2025,   # 每章 5 点
    "cheatsheets": 165,         # 9 科 × 15 + 30 专题
    "cheatsheet_points": 12,    # 每表 12 要点
    "subjects": 9,
}


def parse_frontmatter(text):
    """返回 (meta 字典, 正文)。无 frontmatter 时返回 ({}, text)。"""
    if not text.startswith("---"):
        return {}, text
    m = RE_FM.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip("\"'")
    return meta, text[m.end():]


def norm(text):
    """归一化用于一致性比较：去掉所有空白与中英文标点差异。"""
    return re.sub(r"\s+", "", str(text or ""))


def round_num(round_str):
    m = re.match(r"^R(\d+)$", str(round_str))
    return int(m.group(1)) if m else 0


def _tag(path):
    return getattr(path, "as_posix", lambda: str(path))()


def check_frontmatter_fields(path, meta, required, allowed, errors):
    """R05：字段必需、类型正确、无未声明字段。

    - 必填字段缺失或空值报错；
    - knowledge_points / points 必须为正整数字符串；
    - round 必须符合 R<数字>；
    - 标量字段不得写成列表/映射（keywords 例外，允许列表写法）；
    - 出现 required/allowed 之外的字段一律报告「未声明字段」。
    """
    tag = _tag(path)
    for key in required:
        if key not in meta or not str(meta.get(key, "")).strip():
            errors.append("{}: frontmatter 缺少 {}".format(tag, key))
    for key, value in meta.items():
        if key not in allowed:
            errors.append("{}: frontmatter 存在未声明字段 {}".format(tag, key))
        elif key in INT_FIELDS:
            raw = str(value).strip()
            if not raw.isdigit() or int(raw) <= 0:
                errors.append("{}: frontmatter 字段 {} 应为正整数，实际「{}」".format(
                    tag, key, value))
        elif key == "round":
            if not re.match(r"^R\d+$", str(value).strip()):
                errors.append("{}: frontmatter round 格式错误「{}」".format(tag, value))
        elif key != "keywords" and str(value).lstrip().startswith(("[", "{")):
            errors.append("{}: frontmatter 字段 {} 应为标量，实际为列表/映射".format(tag, key))


def check_stage_round(path, meta, errors):
    """R05：stage 与 round 必须匹配；跨轮次学段错配直接报错。"""
    rnd = str(meta.get("round", "")).strip()
    stage = str(meta.get("stage", "")).strip()
    if not rnd or not stage:
        return  # 缺字段由 check_frontmatter_fields 报告
    keys = STAGE_ROUND_MAP.get(rnd)
    if not keys:
        return  # 未收录的未来轮次不阻断
    norm = re.sub(r"[\s（）()《》「」]", "", stage)
    is_selective = "选择性必修" in norm
    allows_selective = any(k.startswith(("选择性必修", "选必")) for k in keys)
    if is_selective and not allows_selective:
        errors.append("{}: 学段「{}」含「选择性必修」，但轮次 {} 的学段应为 {} 之一".format(
            _tag(path), stage, rnd, "/".join(keys)))
        return
    if not any(k in norm for k in keys):
        errors.append("{}: 学段「{}」与轮次 {} 不匹配（{} 学段应为 {} 之一）".format(
            _tag(path), stage, rnd, rnd, "/".join(keys)))


def check_byline(path, text, meta, errors):
    """正文 byline 学科名/类型须与 frontmatter 一致（思政统一「思想政治」）。"""
    tag = _tag(path)
    parts = tuple(path.parts) if hasattr(path, "parts") else ()
    # 统一按路径分量判定类别，兼容绝对路径与相对路径。
    is_chapter = "subjects" in parts
    is_cheatsheet = "cheatsheets" in parts
    is_topic = "topics" in parts
    if is_topic:
        m = RE_CS_TYPE_BYLINE.search(text)
        if not m:
            errors.append("{}: 专题速查表缺少「> **类型**：跨科专题速查表」标识行".format(tag))
        elif norm(m.group(1)) != norm(meta.get("type", "")):
            errors.append("{}: byline 类型「{}」与 frontmatter type「{}」不一致".format(
                tag, m.group(1).strip(), meta.get("type", "")))
        if norm(meta.get("subject", "")) != "跨科专题" or meta.get("subject_code") != "topics":
            errors.append("{}: 专题表 subject/subject_code 应为 跨科专题/topics".format(tag))
        return
    if is_cheatsheet:
        m = RE_CS_SUBJ_BYLINE.search(text)
        if not m:
            errors.append("{}: 速查表缺少「> **学科**：…」标识行".format(tag))
        elif norm(m.group(1)) != norm(meta.get("subject", "")):
            errors.append("{}: 速查表 byline 学科「{}」与 frontmatter subject「{}」不一致".format(
                tag, m.group(1).strip(), meta.get("subject", "")))
        return
    # 章节（仅对 subjects/ 下文件检查；其余类型在调用方已排除）
    m = RE_SUBJ_BYLINE.search(text)
    if not m:
        errors.append("{}: 章节缺少「> 学科：…」标识行".format(tag))
    elif norm(m.group(1)) != norm(meta.get("subject", "")):
        errors.append("{}: 章节 byline 学科「{}」与 frontmatter subject「{}」不一致".format(
            tag, m.group(1).strip(), meta.get("subject", "")))


def check_chapter(path, text, errors):
    """章节：必填 frontmatter、byline、知识点连续编号、四段结构。"""
    tag = _tag(path)
    meta, body = parse_frontmatter(text)
    check_frontmatter_fields(path, meta, CH_REQUIRED, CH_ALLOWED, errors)
    check_stage_round(path, meta, errors)
    kp_raw = str(meta.get("knowledge_points", ""))
    kp = int(kp_raw) if kp_raw.isdigit() else None
    if kp is None:
        errors.append("{}: knowledge_points 非正整数".format(tag))
    check_byline(path, text, meta, errors)

    nums = [int(x) for x in RE_KP.findall(body)]
    if not nums:
        errors.append("{}: 未发现「## 知识点 N：」标题".format(tag))
    elif nums != list(range(1, len(nums) + 1)):
        errors.append("{}: 知识点编号不连续 {}".format(tag, nums))
    if kp is not None and len(nums) != kp:
        errors.append("{}: 知识点标题数 {} 与 knowledge_points {} 不一致".format(tag, len(nums), kp))

    subs = [norm(s).replace("/", "").replace("／", "") for s in RE_H3.findall(body)]
    for want in FOUR_PARTS:
        cnt = subs.count(want)
        if cnt != len(nums):
            errors.append("{}: 「{}」小节数 {} 与知识点数 {} 不一致".format(
                tag, want, cnt, len(nums)))
    return nums


def check_cheatsheet(path, text, errors):
    """速查表：必填 frontmatter、byline、中文层级连续、要点编号 1..points、
    表格各行列数与表头一致（R08 新增）。"""
    tag = _tag(path)
    meta, body = parse_frontmatter(text)
    check_frontmatter_fields(path, meta, CS_REQUIRED, CS_ALLOWED, errors)
    check_stage_round(path, meta, errors)
    pts_raw = str(meta.get("points", ""))
    pts = int(pts_raw) if pts_raw.isdigit() else None
    if pts is None:
        errors.append("{}: points 非正整数".format(tag))
    check_byline(path, text, meta, errors)

    cns = [CN_NUM[x] for x in RE_CN.findall(body) if x in CN_NUM]
    if cns and cns != list(range(1, len(cns) + 1)):
        errors.append("{}: 标题层级（一、二、三…）不连续 {}".format(tag, cns))
    nos = [int(x) for x in RE_ROW.findall(body)]
    if nos:
        if nos != list(range(1, nos[-1] + 1)):
            errors.append("{}: 要点编号不连续 {}".format(tag, nos))
        if pts is not None and nos[-1] != pts:
            errors.append("{}: 要点编号最大值 {} 与 points {} 不一致".format(tag, nos[-1], pts))

    # R08 新增：表格各行列数须与表头一致（速查表 12 要点以四列表格为主）。
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        if (lines[i].strip().startswith("|") and i + 1 < len(lines)
                and re.match(r"^\s*\|?[\s:\-|]+\|", lines[i + 1])):
            head_cols = len([c for c in lines[i].strip().strip("|").split("|")])
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = len([c for c in lines[i].strip().strip("|").split("|")])
                if cols != head_cols:
                    errors.append("{}: 表格行第 {} 行列数 {} 与表头 {} 不一致".format(
                        tag, i + 1, cols, head_cols))
                i += 1
        else:
            i += 1
    return nos


def check_readme_rounds(readme_text, current_round, errors):
    """README 示例轮次不得落后于当前轮次；禁旧轮次字面量。"""
    cur = round_num(current_round)
    for m in re.finditer(r"round:\s*R(\d+)", readme_text):
        if int(m.group(1)) < cur:
            errors.append("README.md: 示例轮次 R{} 落后于当前轮次 {}，请更新".format(
                m.group(1), current_round))
    for m in re.finditer(r"无需手工登记\s*R\d+(?:\s*/\s*R\d+)*", readme_text):
        errors.append("README.md: 出现旧轮次字面量「{}」，应改为「无需手工登记轮次」".format(
            m.group(0)))


def check_regression(path, text, errors):
    """R01–R03 已修问题的可机检模式：叠词、繁体、错误引文、术语错配。"""
    tag = _tag(path)
    for pattern, word in DUP_PATTERNS:
        if re.search(pattern, text):
            errors.append("{}: 叠词「{}」".format(tag, word))
    hits = sorted({ch for ch in text if ch in TRAD_CHARS})
    if hits:
        errors.append("{}: 疑似繁体字 {}".format(tag, "".join(hits)))
    for wrong, right in WRONG_QUOTES.items():
        if wrong in text:
            errors.append("{}: 错误引文「{}」，应为「{}」".format(tag, wrong, right))
    # 英语词形：词形链中形容词误写为 disable（应为 disabled）；\b 避免误伤 disabled
    if re.search(r"(?:→|->)\s*disable\b", text):
        errors.append("{}: 英语词形链词性错误 disable（应为 disabled）".format(tag))
    # 化学：比较非金属性不应以氢化物水溶液酸性为准
    if "最高价态以外的气态氢化物" in text:
        errors.append("{}: 化学表述应为「比较非金属性不能用氢化物水溶液酸性，应用气态氢化物稳定性」".format(tag))
    # 生物：减数分裂后期须限定「第几次」
    for m in re.finditer("减数分裂后期", text):
        prefix = text[max(0, m.start() - 6):m.start()]
        if "第一次" not in prefix and "第二次" not in prefix and not re.search(r"第[一二]$", prefix):
            errors.append("{}: 「减数分裂后期」缺「第几次」阶段限定".format(tag))
            break


def _window(text, keyword, radius=90):
    """返回 keyword 前后 radius 字符的窗口列表（用于就近判定，避免跨段误报）。"""
    out = []
    for m in re.finditer(re.escape(keyword), text):
        out.append(text[max(0, m.start() - radius):m.end() + radius])
    return out


def check_r05_fixes(path, text, errors):
    """R06 新增：把 R05 汇总复核已修的 9 项问题的错写模式设为防复现规则。

    采用「就近窗口 / 同一行」判定，避免把合法表述（如一般地介绍议会制共和制、
    使动用法的其他词例）误判为缺陷。每条报错均带 R05 问题编号便于定位。
    """
    tag = _tag(path)

    # 1) 《周易》「见善则迁，有过则改」误归《论语》
    if "见善则迁" in text and "论语" in text and "周易" not in text:
        errors.append("{}: R05-1 「见善则迁」出自《周易·益》，勿归《论语》".format(tag))

    # 2) 「明明德」前的「明」误称使动用法（应为动词，彰明）
    # 按行判定，并排除「勿/误/非/不/区分/彰明/动词」等纠正或对照语境，
    # 避免把「误称……为使动用法，教材统一为动词彰明」这类正确表述误报。
    negation = ("勿", "误", "非", "不", "避免", "区分")
    for line in text.splitlines():
        if "明明德" in line and "使动" in line:
            for m in re.finditer("使动", line):
                w = line[max(0, m.start() - 30):m.end() + 30]
                if not any(s in w for s in negation):
                    errors.append("{}: R05-2 「明明德」前「明」为动词（彰明），勿称使动用法".format(tag))
                    break
            else:
                continue
            break

    # 3) 「that he proposed」误判为同位语从句（that 作宾语可省 → 定语从句）
    # 同行若已出现「定语/定从」或「勿/误/非」等纠正语境，说明判定正确，不报错。
    for line in text.splitlines():
        if "that he proposed" in line and "同位语" in line:
            if ("定语" not in line and "定从" not in line
                    and not any(s in line for s in ("勿", "误", "非", "不"))):
                errors.append("{}: R05-3 「that he proposed」为定语从句，勿判同位语从句".format(tag))
                break

    # 4) critical / crucial 的副词形式混用
    if re.search(r"(?:critical|crucial)\s*地", text) or re.search(r"(?:critical|crucial)(?<!ly)\s+影响", text):
        errors.append("{}: R05-4 副词应用 critically / crucially，勿用形容词形式".format(tag))

    # 5) 词形链顺序混乱（以 →disable 断尾；完整守卫见 check_regression）
    # 6) 直线与双曲线未先讨论二次项系数即断言 Δ>0 两交点
    if "直线与双曲线" in text and "Δ>0" in text and "二次项系数" not in text:
        errors.append("{}: R05-6 直线与双曲线须先讨论二次项系数（为 0 平行渐近线仅一交点），再 Δ>0".format(tag))

    # 7) 热化学方程式错写「必须注明反应条件」（应注明状态及温压，不写点燃加热）
    if "热化学方程式" in text and "必须注明反应条件" in text:
        errors.append("{}: R05-7 热化学方程式应注明状态及温压，一般不写点燃/加热等条件".format(tag))

    # 8) 自治机关易错点漏「误认为」句式
    for w in _window(text, "自治机关", radius=60):
        if "不包括" in w and "误认为" not in w:
            errors.append("{}: R05-8 易错点应写明「误认为……（实际正是……）」".format(tag))
            break

    # 9) 法国误写议会制共和制（应为半总统制共和制）——同行判定，
    #    排除「半总统制」同时在场及「误认为/误判为/误写为/非/勿」等纠正语境。
    for line in text.splitlines():
        if "法国" not in line or "议会制共和制" not in line:
            continue
        if "半总统制" in line:
            continue
        if any(s in line for s in ("误", "非", "勿", "不是", "错")):
            continue
        errors.append("{}: R05-9 法国为半总统制共和制，勿写议会制共和制".format(tag))
        break


# R06 已修问题防复现的「纠正语境」标记：同行出现这些词说明是在辨析/更正，
# 不是把错写当成结论，故不报错（R06 曾因缺少此判定对 9+3 处正确表述误报）。
_R06_CORRECT = ("勿", "误", "非", "应为", "实为", "统一", "纠正", "不能", "不可", "不是")


def _flag_r06(line, wrong, code, desc, errors, tag, require=(), skip=()):
    """同行命中错写模式、且无纠正语境时报告一条 R06 防复现问题。"""
    matched = wrong(line) if callable(wrong) else (wrong in line)
    if not matched:
        return False
    if not all(k in line for k in require):
        return False
    if any(k in line for k in _R06_CORRECT) or any(k in line for k in skip):
        return False
    errors.append("{}: R06-{} {}".format(tag, code, desc))
    return True


def check_r06_fixes(path, text, errors):
    """R07 新增：把 R06 汇总复核已修 13 项做成防复现规则。

    逐行判定 + 纠正语境识别，避免把「易错：勿把……（实际……）」这类正确
    辨析误报。第 1 项（同名覆盖）属结构问题，由 tools/check_no_overwrite.py
    负责，本函数覆盖其余 12 项中的可机检模式。
    """
    tag = _tag(path)
    for line in text.splitlines():
        # 2) 世界市场「初步形成」口径（应为雏形—基本形成—最终形成）
        _flag_r06(line, "初步形成", 2,
                  "世界市场应为「雏形—基本形成—最终形成」，勿写「初步形成」",
                  errors, tag, require=("世界市场",))

        # 3a) 临界角：光从光疏射向光密 / 折射率之比倒置
        _flag_r06(line,
                  lambda s: bool(re.search(r"光疏[^。；\n]{0,12}(?:射入|入射|射向)[^。；\n]{0,12}光密", s)),
                  3, "临界角须光从光密射向光疏，勿写光疏射向光密",
                  errors, tag, require=("临界角",))
        _flag_r06(line, "光密介质与光疏介质折射率之比", 3,
                  "临界角正弦应为光疏/光密折射率之比（对空气约 1/n），勿倒置",
                  errors, tag, require=("临界角",))

        # 3b/7a) 抛物线焦点应在开口所向一侧
        _flag_r06(line,
                  lambda s: bool(re.search(r"焦点[^。；\n]{0,16}(?:开口相反|相反一侧|反方向|负方向)", s)),
                  7, "抛物线焦点在开口所向一侧（坐标 ±p/2），勿写反方向",
                  errors, tag)

        # 4) 「天下归仁焉」的「归」意为称赞、称许
        # 仅当同行出现错误释义且无正确释义/纠正语境时报告
        if ("天下归仁" in line and any(k in line for k in ("返回", "回来", "归顺"))
                and not any(k in line for k in ("称赞", "称许", "勿", "误", "非"))):
            errors.append("{}: R06-4 「天下归仁焉」的「归」意为称赞、称许，勿释为返回/归顺".format(tag))

        # 5/6) 民主与专政是国家制度的两个方面，不是国家职能；crucially 拼写
        if ("民主与专政" in line and re.search(r"两大.{0,4}职能|基本职能|两大职能", line)
                and "方面" not in line and not any(k in line for k in _R06_CORRECT)):
            errors.append("{}: R06-5 民主与专政是国家制度的两个方面，勿称国家两大职能".format(tag))
        for wrong in ("crucial ly", "crucialy", "criticly", "critcally"):
            _flag_r06(line, wrong, 6,
                      "副词拼写应为 crucially / critically，勿写「{}」".format(wrong),
                      errors, tag)

        # 7b) 法向量不可取零向量；7c) 线面垂直须两条相交直线
        # 只在把零向量直接当结论时报错；「导致解出零向量」「非零向量」等正确表述放行
        _flag_r06(line,
                  lambda s: bool(re.search(r"取到零向量\s*(?:即|就是|便|可直接|可作为)|零向量\s*(?:即|就是)\s*(?:为|是)?\s*法向量", s)),
                  7, "取到零向量须重新取非零解，勿把零向量当法向量", errors, tag)
        if ("线面垂直" in line and "两条直线垂直" in line and "相交" not in line
                and not any(k in line for k in _R06_CORRECT)):
            errors.append("{}: R06-7 线面垂直需垂直于平面内两条相交直线".format(tag))

        # 8) 焓变比较须带符号：−57.3 大于 −393.5（放热量才用绝对值比较）
        _flag_r06(line,
                  lambda s: bool(re.search(r"[−-]\s*57\.3[^。；\n]{0,20}(?:小于|<)", s)),
                  8, "−57.3 kJ/mol 大于 −393.5 kJ/mol，比较放热量才用绝对值",
                  errors, tag)

        # 9) 《临时约法》性质
        if ("临时约法" in line and "第一部资产阶级民主宪法" in line
                and not any(k in line for k in _R06_CORRECT)):
            errors.append("{}: R06-9 《临时约法》应称「中国第一部具有资产阶级共和国宪法性质的文件」".format(tag))

        # 11) 汉代监察官为御史大夫（非御史台/巡抚）
        # 仅在明确断言「汉代设御史台」时报错；「汉代沿设御史大夫，唐代御史台…」为正确表述
        if re.search(r"汉代\s*(?:设|设置|设立)\s*御史台", line) and not any(k in line for k in _R06_CORRECT):
            errors.append("{}: R06-11 汉代沿设御史大夫，勿写汉代设御史台".format(tag))
        if "汉代" in line and "巡抚" in line and "监察" in line and not any(k in line for k in _R06_CORRECT):
            errors.append("{}: R06-11 汉代地方监察举例为刺史/通判/巡按御史，勿用巡抚".format(tag))

        # 12) 极点角速度/线速度为 0；南坡为阳坡；能量单向流动不可循环
        if ("极点" in line and any(k in line for k in ("角速度", "线速度"))
                and any(k in line for k in ("最大", "较大", "不为零"))
                and not any(k in line for k in _R06_CORRECT)):
            errors.append("{}: R06-12 极点角速度与线速度均为 0，勿写最大/不为零".format(tag))
        _flag_r06(line,
                  lambda s: bool(re.search(r"南坡(?:为|是|属于)?\s*阴坡", s)),
                  12, "南坡为阳坡（且为迎风坡、雪线比北坡低）", errors, tag)
        if (re.search(r"(?<!物质)能量\s*(?:可以|能够|可)?\s*循环", line)
                and not any(k in line for k in ("不可循环", "不能循环", "单向", "逐级递减",
                                                "勿", "误", "认为", "易错", "误区"))):
            errors.append("{}: R06-12 能量单向流动、逐级递减，不可循环".format(tag))

        # 13) ΔH 与物质状态相关；中和热基准为生成 1 mol 液态水
        _flag_r06(line,
                  lambda s: bool(re.search(r"ΔH[^。；\n]{0,20}(?:与(?:物质)?状态无关|不受(?:物质)?状态影响|只与反应物)", s)),
                  13, "ΔH 与物质状态及测定条件相关，勿随意套用", errors, tag)
        _flag_r06(line,
                  lambda s: bool(re.search(r"中和热[^。；\n]{0,30}气态水", s)),
                  13, "中和热基准为强酸强碱稀溶液生成 1 mol 液态水", errors, tag)


# —— R08 五倍扩容新增规则 ——
# 纠正语境：同行出现这些词说明是在辨析/更正/补充前提，不按错写拦截。
_R07_CORRECT = _R06_CORRECT + (
    "负", "负号", "相反数", "精神正常", "劳动收入", "分母", "≠0",
    "不为0", "不为 0", "不为零", "均可导", "刻度均匀", "视为", "还须",
)


def _flag_r07(line, wrong, code, desc, errors, tag, require=(), skip=()):
    """同行命中 R07 已修问题的错写模式、且无纠正语境时报告一条。"""
    matched = wrong(line) if callable(wrong) else (wrong in line)
    if not matched:
        return False
    if not all(k in line for k in require):
        return False
    if any(k in line for k in _R07_CORRECT) or any(k in line for k in skip):
        return False
    errors.append("{}: R07-{} {}".format(tag, code, desc))
    return True


def check_r07_fixes(path, text, errors):
    """R08 新增：把 R07 汇总复核已修 7 组问题做成防复现规则。

    1 余弦导数口诀；2 商导数前提；3 磁电式电表刻度原因与左手定则；
    4 变压器升降压；5 完全民事行为能力；6 专题表 stage 覆盖标注（见
    check_topic_stage）；7 搜索条目数（属构建一致性，由 search_check 覆盖）。
    逐行判定 + 纠正语境识别；被标注为「易错：勿把……（实际……）」的正确辨析不报错。
    """
    tag = _tag(path)
    for line in text.splitlines():
        # 1) 余弦导数口诀：(cos x)' = −sin x，漏负号即错写。
        if ("余弦" in line and ("导数" in line or "求导" in line)
                and re.search(r"(?<![−\-])sin\s*x|(?<![−\-])sinx", line)
                and not any(k in line for k in _R07_CORRECT)):
            errors.append("{}: R07-1 余弦导数为 −sin x，勿漏负号写成 sin x".format(tag))

        # 2) 商的导数：给公式/断言时须注明分母不为 0、分子分母均可导。
        # 「导数之商」是把商的导数误写成导数相除的典型断言，单独精确拦截。
        if ("商的导数" in line and "导数之商" in line
                and not any(k in line for k in ("勿", "误", "非", "不是", "不应",
                                                "不能", "应为", "纠正", "错误"))):
            errors.append("{}: R07-2 商的导数不是导数之商；(u/v)′=(u′v−uv′)/v²，须 v≠0".format(tag))
        if (("商法则" in line or "商的导数" in line or "商的求导" in line)
                and re.search(r"(?:等于|是|=|：)[^。；\n]{0,16}(?:导数|['′])", line)
                and not any(k in line for k in ("分母", "≠0", "不为0", "不为 0",
                                                "不为零", "非零", "均可导"))
                and not any(k in line for k in _R07_CORRECT)):
            errors.append("{}: R07-2 商法则须注明分母不为 0 且分子分母均可导".format(tag))

        # 3) 磁电式电表刻度：均匀源于指针偏转角（安培力）与电流成正比。
        _flag_r07(line,
                  lambda s: "刻度" in s and ("不均匀" in s or "不成正比" in s),
                  3, "磁电式电表刻度均匀源于安培力（偏转角）与电流成正比；勿写不均匀",
                  errors, tag, require=("磁电式",))
        # 3) 左手定则：磁感线穿手心、四指电流、拇指受力。
        _flag_r07(line,
                  lambda s: bool(re.search(r"磁感线[^。；\n]{0,12}手背", s)),
                  3, "左手定则：磁感线穿手心，勿写手背", errors, tag, require=("左手定则",))
        _flag_r07(line,
                  lambda s: bool(re.search(r"四指[^。；\n、，,]{0,4}(?:指向)?(?:受力|安培力|运动方向)", s)),
                  3, "左手定则四指指电流方向，拇指指受力方向，勿颠倒", errors, tag)
        _flag_r07(line,
                  lambda s: bool(re.search(r"拇指[^。；\n、，,]{0,4}(?:指向)?(?:电流方向|电流)", s)),
                  3, "左手定则拇指指受力方向，勿指电流", errors, tag)

        # 4) 变压器升降压：升压原线圈匝数少、副线圈多；降压反之。
        # 按分句判定，避免「升压……；降压反之」里跨分句误报。
        for clause in re.split(r"[；;]", line):
            # R11 反误报：间隔段不得跨过「副线圈/原线圈」，避免把正确表述
            # 「原线圈匝数少副线圈匝数多」误判为「原线圈匝数多」。
            gap = r"(?:(?!副线圈|原线圈)[^。、，,\n]){0,10}"
            if "升压" in clause:
                _flag_r07(clause,
                          lambda s: bool(re.search(r"原线圈" + gap + r"(?:匝数多|匝数较多|匝数大于)", s)),
                          4, "升压变压器原线圈匝数少、副线圈多，勿写原线圈匝数多",
                          errors, tag)
                _flag_r07(clause,
                          lambda s: bool(re.search(r"副线圈" + gap + r"匝数少", s)),
                          4, "升压变压器副线圈匝数多，勿写副线圈匝数少",
                          errors, tag)
            if "降压" in clause:
                _flag_r07(clause,
                          lambda s: bool(re.search(r"原线圈" + gap + r"匝数少", s)),
                          4, "降压变压器原线圈匝数多、副线圈少，勿写原线圈匝数少",
                          errors, tag)

        # 5) 完全民事行为能力：年满 18 周岁且精神正常；16 周岁以上以劳动收入
        #    为主要生活来源者「视为」完全。缺这些限定的独断句即错写。
        if ("完全民事行为能力" in line
                and re.search(r"年满\s*1[68]\s*周岁", line)
                and not any(k in line for k in ("精神正常", "精神健康", "劳动收入",
                                                "视为", "还须", "需经", "不能辨认"))
                and not any(k in line for k in _R07_CORRECT)):
            errors.append("{}: R07-5 完全民事行为能力须年满 18 周岁且精神正常"
                          "（16 周岁以上以劳动收入为主要生活来源者视为完全）".format(tag))


def check_topic_stage(path, text, meta, errors):
    """R07-6 / R08：跨科专题表 stage 须标注覆盖学科，byline 须含「覆盖」。"""
    if "topics" not in tuple(path.parts):
        return
    stage = str(meta.get("stage", "")).strip()
    if stage and not re.search(r"（[^）]+）|\([^)]+\)", stage):
        errors.append("{}: R07-6 专题表 stage 须标注覆盖学科，如「选择性必修二（七科）」".format(
            _tag(path)))
    if "覆盖" not in text[:2000]:
        errors.append("{}: R07-6 专题表缺少「> **覆盖**：…」byline 标注".format(_tag(path)))


def check_title_h1_sync(path, text, meta, errors):
    """R08：frontmatter 的 chapter/title 必须与正文首个 H1 一致（改名时同步）。"""
    title = str(meta.get("chapter") or meta.get("title") or "").strip()
    if not title:
        return  # 缺字段由 check_frontmatter_fields 报告
    _meta, body = parse_frontmatter(text)
    m = re.search(r"^#\s+(.+?)\s*$", body, re.M)
    if not m:
        errors.append("{}: 正文缺少 H1，无法与 frontmatter chapter/title 同步".format(_tag(path)))
    elif norm(m.group(1)) != norm(title):
        errors.append("{}: frontmatter chapter/title「{}」与正文 H1「{}」不一致（改名须同步）".format(
            _tag(path), title, m.group(1).strip()))


def check_fivex_baseline(index, errors):
    """R08 新增：五倍基线专项规则——已开始写入的 R08+ 轮次须达到产出下限。

    只校验「已有内容」的轮次（章节数或速查表数 > 0），未开始写入的轮次跳过，
    避免把「尚未开写」误判为数量不足；并行写入中出现半成品则按预期拦截。
    生成器不硬编码数量，本函数只按 FIVEX_EFFECTIVE_ROUND 起的下限做规则校验。
    """
    by_round = index.get("by_round", {})
    for rnd, group in by_round.items():
        n = round_num(rnd)
        if n < FIVEX_EFFECTIVE_ROUND:
            continue
        if not group or (group.get("chapters", 0) == 0 and group.get("cheatsheets", 0) == 0):
            continue
        for key, label in (("chapters", "章节"), ("knowledge_points", "知识点"),
                           ("cheatsheets", "速查表"), ("cheatsheet_points", "速查表要点")):
            minimum = ROUND_BASELINE[key]
            if group.get(key, 0) < minimum:
                errors.append("五倍基线：{} 的{}数 {} 低于下限 {}（已开始写入的轮次须一次达标）".format(
                    rnd, label, group.get(key, 0), minimum))
        subjects = {c.get("subject_code") for c in index.get("chapters", [])
                    if c.get("round") == rnd and c.get("subject_code")}
        if len(subjects) < ROUND_BASELINE["subjects"]:
            errors.append("五倍基线：{} 覆盖学科数 {} 低于下限 {}".format(
                rnd, len(subjects), ROUND_BASELINE["subjects"]))
        thin = [c["path"] for c in index.get("cheatsheets", [])
                if c.get("round") == rnd and int(c.get("points", 0)) < ROUND_BASELINE["cheatsheet_points"]]
        if thin:
            errors.append("五倍基线：{} 有 {} 张速查表要点不足 {}：{}".format(
                rnd, len(thin), ROUND_BASELINE["cheatsheet_points"],
                "、".join(thin[:5])))


# —— R09 五倍基线第二轮新增规则（反错配 / 反模板 / R08 已修 6 组防复现）——
# 只对 R09+ 生效：前轮（R01–R08）知识点命名习惯不同，避免新规则误报历史内容。
TITLE_CHECK_EFFECTIVE_ROUND = 9
TITLE_ANCHOR_SEP = "·"
# 纠正/辨析语境：出现这些词说明是在讲「勿……」的正确辨析，不按错写拦截。
_R08_CORRECT = (
    "勿", "误", "非", "不是", "不应", "不能", "应为", "纠正", "错误", "避免", "区分",
    "不属于", "不归", "区别于", "两方面", "两个方面", "政权", "重大过失",
)


def _title_core(title):
    """去掉「（R09深化）」之类轮次括注，便于标题与知识点名做锚点比较。"""
    t = re.sub(r"[（(]R\d+[^)）]*[)）]", "", str(title or ""))
    return norm(t)


def _bigrams(text):
    s = str(text or "")
    if len(s) < 2:
        return {s} if s else set()
    return {s[i:i + 2] for i in range(len(s) - 1)}


def _r09_chapter(path, text):
    """是否需要对本章施加 R09+ 反错配规则。"""
    meta, body = parse_frontmatter(text)
    if "subjects" not in tuple(path.parts):
        return None
    if round_num(meta.get("round")) < TITLE_CHECK_EFFECTIVE_ROUND:
        return None
    return meta, body


def check_title_content_consistency(path, text, errors):
    """R09-1：章节 H1 与 5 个知识点名的关键词重合度检测（反错配）。

    规划要求每个知识点名以本章标题为锚点（形如「数列概念·定义与适用条件」）。
    仅对 R09+ 章节生效；若知识点名与标题完全无 2 字重合，判为邻章/模板内容错配。
    """
    got = _r09_chapter(path, text)
    if not got:
        return
    _meta, body = got
    m = re.search(r"^#\s+(.+?)\s*$", body, re.M)
    if not m:
        return  # 缺 H1 由 check_title_h1_sync 报告
    title = _title_core(m.group(1))
    if not title:
        return
    for raw in RE_KP_NAME.findall(body):
        name = norm(raw)
        anchor = name.split(TITLE_ANCHOR_SEP)[0]
        if title in name or anchor in title or title in anchor:
            continue
        if _bigrams(title) & _bigrams(anchor or name):
            continue
        errors.append("{}: R09-1 知识点「{}」与本章标题「{}」关键词无重合（疑似错配/邻章内容）".format(
            _tag(path), raw.strip(), title))


def check_template_repetition(path, text, errors):
    """R09-2：同章 5 个知识点不得复用同一句式（模板化重复）。"""
    got = _r09_chapter(path, text)
    if not got:
        return
    _meta, body = got
    names = [norm(x) for x in RE_KP_NAME.findall(body)]
    if len(names) < 2:
        return
    suffixes = [n.split(TITLE_ANCHOR_SEP)[-1] for n in names]
    if len(set(suffixes)) <= 1:
        errors.append("{}: R09-2 同章知识点后缀句式完全相同（模板化重复），须逐点改写".format(_tag(path)))
    if len(set(names)) <= 1:
        errors.append("{}: R09-2 同章知识点名完全重复（模板化复制）".format(_tag(path)))


def check_point_title_mapping(path, text, errors):
    """R09-6：速查表每条要点须对应表名，不得复用通用占位句。"""
    meta, body = parse_frontmatter(text)
    if round_num(meta.get("round")) < TITLE_CHECK_EFFECTIVE_ROUND:
        return
    if "cheatsheets" not in tuple(path.parts):
        return
    title = _title_core(meta.get("title") or getattr(path, "stem", ""))
    title = re.sub(r"速查表|速记卡|公式卡", "", title)
    rows = re.findall(r"^\|\s*\d+\s*\|\s*([^|]+?)\s*\|", body, re.M)
    points = [norm(x) for x in rows]
    if not points:
        return
    if len(set(points)) <= 1:
        errors.append("{}: R09-6 速查表「要点」列全部相同（未逐条对应表名）".format(_tag(path)))
    if any(p in ("同上", "略", "—", "-", "无") for p in points):
        errors.append("{}: R09-6 速查表要点含通用占位句（同上/略等），须逐条对应表名".format(_tag(path)))
    if title and not any(title in p or p in title or (_bigrams(title) & _bigrams(p))
                         for p in points):
        errors.append("{}: R09-6 速查表要点与表名「{}」无对应关键词".format(
            _tag(path), meta.get("title", "")))


def check_r08_fixes(path, text, errors):
    """R09 新增：把 R08 汇总复核已修 6 组问题做成防复现规则（见 R09 规划第六节）。

    1 标题错配由 check_title_content_consistency / check_template_repetition 覆盖；
    2 动物致害免责漏「重大过失」；3 民主与专政误称国家职能；4 民法表混入非民法条；
    5 磁通量误归数学/非物理区；6 要点与表名不符由 check_point_title_mapping 覆盖。
    逐行判定 + 纠正语境识别，避免把「勿……」辨析误报。
    """
    tag = _tag(path)
    parts = tuple(path.parts)
    name = str(getattr(path, "name", ""))
    path_str = "/".join(parts)
    for line in text.splitlines():
        # 2) 动物致害（饲养动物损害责任）免责：须写明「被侵权人故意或重大过失」。
        #    只在「免责事由/免责情形是……故意」这类定义性断言上判定；
        #    举例「就动物致害的免责事由举证」是举证责任说明，不按错写拦截。
        if (("动物" in line or "饲养" in line)
                and re.search(r"免责(?:事由|情形)?[^。；\n]{0,8}(?:是|为|包括|即|：|:)[^。；\n]{0,30}故意", line)
                and "重大过失" not in line
                and not any(k in line for k in _R08_CORRECT)):
            errors.append("{}: R08-2 动物致害免责须含「被侵权人故意或重大过失」，勿只写故意".format(tag))

        # 3) 民主与专政是「国家政权」的两个方面，不是「国家职能/国家制度」。
        #    只在定义性断言上判定；关键词行、标签行与「民主与专政是国家政权的
        #    两个方面……国家职能则是……」的正确辨析均不误报。
        if (re.search(r"民主(?:与|和)专政[^。；\n]{0,24}(?:是|属于|即|称为|就是)[^。；\n]{0,12}国家(?:职能|制度)", line)
                and "政权" not in line and "两个方面" not in line
                and not any(k in line for k in _R08_CORRECT)):
            errors.append("{}: R08-3 民主与专政是国家政权的两个方面，勿称国家职能/国家制度".format(tag))

        # 4) 民法速查表不得混入非民法条文（刑法/行政法/劳动合同法/刑事诉讼等）。
        if ("民法" in name
                and any(t in line for t in ("刑法", "行政法", "劳动合同法", "刑事诉讼", "行政诉讼"))
                and not any(k in line for k in _R08_CORRECT)):
            errors.append("{}: R08-4 民法速查表混入非民法条文「{}」，须剔除".format(
                tag, line.strip()[:40]))

        # 5) 磁通量是物理量，不得写入数学区或非物理学科资料。
        if ("磁通量" in line or re.search(r"Φ\s*=\s*BS", line)) and not any(
                k in line for k in _R08_CORRECT):
            other_subject = any(s in line for s in (
                "数学", "化学", "生物", "语文", "英语", "历史", "地理", "政治", "思想政治"))
            math_file = "shuxue" in path_str or "数学" in name
            if (other_subject and "物理" not in line) or math_file:
                errors.append("{}: R08-5 磁通量归物理，勿写入数学区/非物理学科资料".format(tag))


# —— R10 五倍基线第三轮（选择性必修三深化）新增规则 ——
# 四段语义对应 / 导语句句号 / R09 已修 5 组防复现，只对 R10+ 生效；
# 前轮（R01–R09）知识点命名与导语句习惯不同，避免新规则误报历史内容。
SEMANTIC_EFFECTIVE_ROUND = 10
INTRO_EFFECTIVE_ROUND = 10
FOUR_PART_LABELS = FOUR_PARTS  # (定义原理, 关键公式结论, 典型例题, 易错点提示)
_R09_CORRECT = _R08_CORRECT + ("正确", "统一", "规范", "不可", "错写", "注意", "勿写",
                               "下限为零开", "零开")


def _r10_chapter(path, text):
    """是否需要对本章施加 R10+ 四段语义对应 / 导语句规则。"""
    meta, body = parse_frontmatter(text)
    if "subjects" not in tuple(path.parts):
        return None
    if round_num(meta.get("round")) < SEMANTIC_EFFECTIVE_ROUND:
        return None
    return meta, body


def _kp_blocks(body):
    """把正文切为 [(知识点名, {小节标签: 小节正文}), ...]。"""
    marks = list(re.finditer(r"^##\s+知识点\s*(\d+)\s*[：:]\s*(.+?)\s*$", body, re.M))
    blocks = []
    for i, m in enumerate(marks):
        start = m.end()
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        seg = body[start:end]
        parts = {}
        subs = list(re.finditer(r"^###\s+(.+?)\s*$", seg, re.M))
        for j, s in enumerate(subs):
            label = norm(s.group(1)).replace("/", "").replace("／", "")
            sub_end = subs[j + 1].start() if j + 1 < len(subs) else len(seg)
            parts[label] = seg[s.end():sub_end]
        blocks.append((m.group(2).strip(), parts))
    return blocks


def _grams(text, n):
    s = str(text or "")
    if len(s) < n:
        return {s} if s else set()
    return {s[i:i + n] for i in range(len(s) - n + 1)}


def _has_overlap(key, text):
    """key 与 text 的语义重合：精确包含或 4 字片段重合（2 字太粗，易把
    「分类加法原理」与「分步乘法原理」误判为对应）。"""
    if not key or not text:
        return False
    a, b = norm(key), norm(text)
    if a in b or b in a:
        return True
    return bool(_grams(a, 4) & _grams(b, 4))


def check_four_part_semantic_mapping(path, text, errors):
    """R10-1：四段内容须语义对应本章标题与本知识点，防邻章邻点循环错位。

    仅对 R10+ 章节生效。每个知识点的定义/公式/例题/易错四段中，至少有一段
    须与本章标题或该知识点名（· 前锚点）有 2 字重合；若本点四段全部无重合，
    却与同章另一知识点的名称后缀高度重合，判为邻点内容循环错位。
    """
    got = _r10_chapter(path, text)
    if not got:
        return
    _meta, body = got
    m = re.search(r"^#\s+(.+?)\s*$", body, re.M)
    if not m:
        return  # 缺 H1 由 check_title_h1_sync 报告
    title = _title_core(m.group(1))
    blocks = _kp_blocks(body)
    if not blocks:
        return  # 缺知识点由 check_chapter 报告
    for name, parts in blocks:
        anchor = _title_core(name.split(TITLE_ANCHOR_SEP)[0] or name)
        hits = sum(1 for label in FOUR_PART_LABELS
                   if _has_overlap(title, parts.get(label, ""))
                   or _has_overlap(anchor, parts.get(label, "")))
        if hits == 0:
            errors.append("{}: R10-1 知识点「{}」四段均与本章标题/本知识点无语义重合"
                          "（疑似邻章或邻点循环错位，须四段围绕本知识点重写）".format(
                              _tag(path), name))
            for other_name, _other_parts in blocks:
                if other_name == name:
                    continue
                suffix = norm(other_name.split(TITLE_ANCHOR_SEP)[-1])
                other_hits = sum(1 for label in FOUR_PART_LABELS
                                 if _has_overlap(suffix, parts.get(label, "")))
                if other_hits >= 3:
                    errors.append("{}: R10-1 知识点「{}」四段与邻点「{}」后缀高度重合，"
                                  "判为循环错位（须逐点专属事实包）".format(
                                      _tag(path), name, other_name))
                    break


def check_intro_sentence_period(path, text, errors):
    """R10-2：每章导语句须为完整句、句末句号（R09 已修问题防复现）。

    仅对 R10+ 章节生效。取 frontmatter 之后、首个「## 知识点」之前的第一条
    非空正文行（跳过 byline 与标题行），其末字符（去空白）必须是「。」。
    """
    got = _r10_chapter(path, text)
    if not got:
        return
    _meta, body = got
    lines = body.splitlines()
    intro = ""
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("#") or s.startswith(">"):
            continue
        if s.startswith("##"):
            break
        intro = s
        break
    if not intro:
        return  # 无导语句由结构规则另行处理，不重复报错
    # 导语句 = 第一句。若行内用「以下从……」衔接后续角度，该衔接语之前必须
    # 已用句号收束首句；仅检查整行末字符会漏掉「展开：…… 以下从……」这种
    # 首句无句号的典型错写（R09 已修、R10 须自动检出）。
    m = re.search(r"\s*以下从", intro)
    if m and not intro[:m.start()].rstrip().endswith("。"):
        errors.append("{}: R10-2 导语句首句末缺句号（「以下从」前须句末「。」）：{}".format(
            _tag(path), intro[:60]))
        return
    if not intro.endswith("。"):
        errors.append("{}: R10-2 章导语句末缺句号（须完整句、句末「。」）：{}".format(
            _tag(path), intro[:60]))


def check_r09_fixes(path, text, errors):
    """R10 新增：把 R09 汇总复核已修 5 组问题做成防复现规则（见 R10 规划第六节）。

    1 英语词形派生 carefully（勿写 carelessly）；2 绝对零度「热力学温度的下限
    为零开（0 K），不可达到」；3 地理「发展方式」（勿写「发方式」）；
    4 导语句句号见 check_intro_sentence_period；5 台账页面/搜索数见进度台账。
    逐行判定 + 纠正语境识别，避免把「易错：勿把……」的正确辨析误报。
    """
    tag = _tag(path)
    name = str(getattr(path, "name", ""))
    for line in text.splitlines():
        # 1) 词形派生：carelessly 应为 carefully（仅在词形/派生类文件判定）
        if ("carelessly" in line and ("词形" in name or "派生" in name)
                and not any(k in line for k in _R09_CORRECT)):
            errors.append("{}: R09-1 英语词形派生应用 carefully，勿写 carelessly".format(tag))

        # 2) 绝对零度：下限为零开（0 K）、不可达到；勿写「下标为零度」「达到绝对零度」
        if "绝对零度" in line and not any(k in line for k in _R09_CORRECT):
            if ("下标为零度" in line
                    or re.search(r"达到[^。；\n]{0,8}绝对零度", line)
                    or re.search(r"绝对零度[^。；\n]{0,10}(?:为零度|可以达到|能够达到)", line)):
                errors.append("{}: R09-2 绝对零度须写「热力学温度的下限为零开（0 K），"
                              "不可达到」，勿写下标为零度/可达到".format(tag))

        # 3) 地理「发展方式」错字（勿写「发方式」）
        if "发方式" in line and not any(k in line for k in _R09_CORRECT):
            errors.append("{}: R09-3 地理应用「发展方式」，勿写「发方式」".format(tag))


# —— R11 五倍基线第四轮（高一高二综合专题）新增规则 ——
# R10 汇总复核已修 4 组问题（有机命名 / 概念五种关系 / 气体定律条件互换 /
# 台账数字）做成防复现规则；只对 R11+ 生效，避免误报 R01–R10 历史内容。
R10_FIX_EFFECTIVE_ROUND = 11
_R10_CORRECT = _R09_CORRECT + ("应为", "须写", "勿把", "命名规则", "条件前提")
_R10_GAS_CORRECT = ("应为", "须写", "正确", "勿写", "勿把", "规范", "统一")
# 气体定律：标准条件与最易互换的错条件（见 R11 规划第六节第 3 项）。
GAS_LAW_CONDITIONS = (
    ("查理定律", "等容", "等压"),
    ("盖吕萨克定律", "等压", "等容"),
    ("玻意耳定律", "等温", "等容"),
)


def _r10_fix_applicable(path, text):
    """是否对本章/表施加 R11+ 的 R10 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R10_FIX_EFFECTIVE_ROUND


def check_r10_fixes(path, text, errors):
    """R11 新增：R10 汇总复核已修 4 组问题防复现（见 R11 规划第六节）。

    1 化学加成产物命名：丙烯与 HBr 加成生成 2-溴丙烷（勿误写为二溴丙烷）；丙烯与溴（Br₂）加成生成 1,2-二溴丙烷（勿误写为 2-溴丙烷）；
    2 政治《概念关系图解法》：五种基本关系为「全同、包含、交叉、矛盾、反对」，
      勿把「全异」混入五种基本关系、勿漏矛盾或反对；
    3 物理《气体实验定律》：查理定律等容、盖吕萨克定律等压、玻意耳定律等温，
      条件前提不可互换，且定量表述须写明条件；
    4 进度台账页面 2710 / 搜索 2698 / 计轮 11/20（见进度台账与构建清单）。
    逐行判定 + 纠正语境识别，避免把「易错：勿把……」的正确辨析误报。仅 R11+ 生效。
    """
    if not _r10_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        # 1) 有机加成产物命名：按试剂区分——HBr 加成得 2-溴丙烷，Br₂ 加成得 1,2-二溴丙烷。
        if "1,2-二溴丙烷" not in line and "1，2-二溴丙烷" not in line:
            hbr = any(k in line for k in ("溴化氢", "HBr"))
            br2 = any(k in line for k in ("丙烯加溴", "丙烯与溴"))
            if hbr and "二溴丙烷" in line:
                errors.append("{}: R10-1 丙烯与溴化氢加成应得「2-溴丙烷」，勿写「二溴丙烷」".format(tag))
            elif br2 and "2-溴丙烷" in line and not hbr:
                errors.append("{}: R10-1 丙烯与溴（Br₂）加成应得「1,2-二溴丙烷」，勿写「2-溴丙烷」".format(tag))

        # 2) 概念关系：五种基本关系 = 全同、包含、交叉、矛盾、反对（勿混入「全异」）。
        # 只判定「五种基本关系」紧跟的枚举（形如「…全异为五种基本关系」或
        # 「五种基本关系为全同…全异」），避免把「勿把全异当作第五种关系」这类
        # 正确辨析、以及仅以该词作主题的句子误报。
        if "五种基本关系" in line and not any(k in line for k in _R10_CORRECT):
            enum = ""
            m_before = re.search(r"([^。；\n]{0,40}?)为五种基本关系", line)
            m_after = re.search(r"五种基本关系(?:是|为|包括|有|：|:)\s*([^。；\n]{0,40})", line)
            if m_before:
                enum = m_before.group(1)
            elif m_after:
                enum = m_after.group(1)
            if enum and ("全异" in enum or ("全同" in enum
                                         and not ("矛盾" in enum and "反对" in enum))):
                errors.append("{}: R10-2 五种基本关系须为「全同、包含、交叉、矛盾、反对」，"
                              "勿混入全异或漏写矛盾/反对".format(tag))

        # 3) 气体定律条件前提：查理等容 / 盖吕萨克等压 / 玻意耳等温，不可互换。
        laws = [law for law, _ok, _bad in GAS_LAW_CONDITIONS if law in line]
        if laws and not any(k in line for k in _R10_GAS_CORRECT):
            if len(laws) == 1:
                law = laws[0]
                ok, bad = next((o, b) for l, o, b in GAS_LAW_CONDITIONS if l == law)
                for m in re.finditer(law, line):
                    window = line[m.start():m.end() + 6]
                    if ok not in window and bad in window:
                        errors.append("{}: R10-3 {}条件互换，须「{}」，勿写「{}」".format(
                            tag, law, ok, bad))
                        break
                if (ok not in line and ("正比" in line or "反比" in line
                                        or "保持不变" in line)):
                    errors.append("{}: R10-3 {}定量表述缺条件前提，须写明「{}」".format(
                        tag, law, ok))
            else:
                for law, ok, bad in GAS_LAW_CONDITIONS:
                    for m in re.finditer(law, line):
                        window = line[m.start():m.end() + 6]
                        if bad in window and ok not in window:
                            errors.append("{}: R10-3 {}与相邻气体定律条件互换，"
                                          "{}须「{}」、勿写「{}」".format(
                                              tag, law, law, ok, bad))
                            break


# —— R12 五倍基线第五轮（高一高二综合专题 深化）新增规则 ——
# R11 汇总复核已修 5 组问题（见 R12 规划第六节）做成防复现规则；只对 R12+ 生效。
# 注意：check_r10_fixes 维持 R11 step6 修正后的「按 HBr/Br₂ 试剂区分」口径，不得回退。
R11_FIX_EFFECTIVE_ROUND = 12
_R11_CORRECT = _R10_CORRECT + ("不要误认为", "并非", "不等于", "勿认为", "勿写成")


def _r11_fix_applicable(path, text):
    """是否对本章/表施加 R12+ 的 R11 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R11_FIX_EFFECTIVE_ROUND


def check_r11_fixes(path, text, errors):
    """R12 新增：R11 汇总复核已修 5 组问题防复现（见 R12 规划第六节）。

    1 试剂口径：丙烯与 Br₂ 加成 → 1,2-二溴丙烷；与 HBr 加成 → 2-溴丙烷
       （check_r10_fixes 已按试剂区分，此处补 Br₂ 字面量写法，口径一致）；
    2 wiki_rules 规则：维持按试剂区分、不误报真错的 check_r10_fixes（由负向注入测试覆盖）；
    3 地质作用：流水侵蚀成峡谷，流水堆积成冲积平原（勿互换）；
    4 文科残句：自治机关是人民代表大会和人民政府（勿写「所有国家机关都是自治机关」）；
    5 台账数字：页面 3280 / 搜索 3268 / 计轮 12/20 / 工具链 261（随 step 6 同步，构建期比对）。

    逐行（地质按分句）判定 + 纠正语境识别，避免把正确辨析与历史轮次误报。仅 R12+ 生效。
    """
    if not _r11_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        # 1) 试剂口径补充：Br₂/溴单质 与「2-溴丙烷」同现且无纠正语境即报错。
        if (("Br₂" in line or "溴单质" in line) and "2-溴丙烷" in line
                and not any(k in line for k in ("1,2-二溴丙烷", "1，2-二溴丙烷",
                                                "HBr", "溴化氢"))
                and not any(k in line for k in _R11_CORRECT)):
            errors.append("{}: R11-1 丙烯与 Br₂ 加成应得「1,2-二溴丙烷」，"
                          "勿写「2-溴丙烷」（HBr 加成才得 2-溴丙烷）".format(tag))

        # 3) 地质作用：按逗号/分号/句号拆句，「侵蚀↔冲积平原」「堆积↔峡谷」互换即报错。
        for clause in re.split(r"[。；;，,]", line):
            if not clause.strip():
                continue
            if (("侵蚀" in clause or "冲刷" in clause) and "冲积平原" in clause) \
                    and not any(k in clause for k in _R11_CORRECT):
                errors.append("{}: R11-3 流水侵蚀成峡谷、流水堆积成冲积平原，"
                              "勿写成侵蚀成冲积平原".format(tag))
            elif "堆积" in clause and "峡谷" in clause \
                    and not any(k in clause for k in _R11_CORRECT):
                errors.append("{}: R11-3 流水堆积成冲积平原、侵蚀成峡谷，"
                              "勿写成堆积成峡谷".format(tag))

        # 4) 文科残句：无纠正语境的「所有国家机关都是自治机关」为模板残句。
        if ("所有国家机关" in line and "自治机关" in line
                and not any(k in line for k in ("不要误认为", "勿认为", "误认为",
                                                "不是", "并非", "不等于", "勿把"))):
            errors.append("{}: R11-4 自治机关是人民代表大会和人民政府，"
                          "勿写「自治地方所有国家机关都是自治机关」".format(tag))


# —— R13 五倍基线第六轮（高三一轮复习 · 知识梳理）新增规则 ——
# R12 汇总复核已修 3 组问题（见 R13 规划第六节）做成防复现规则；只对 R13+ 生效。
# 注意：check_r10_fixes / check_r11_fixes 维持既有正确口径，不得回退。
R12_FIX_EFFECTIVE_ROUND = 13
# 纠正语境：出现这些词说明本行在辨析旧称/错写，允许出现被纠正的旧表述。
_R12_CORRECT_CTX = ("旧称", "现称", "统一", "勿写", "勿用", "避免", "应为",
                    "改为", "规范", "不写", "不再使用", "不要写成", "纠正", "误写")
# NaCl 电子式的规范写法须同时体现「中括号（方括号）氯离子」「最外层 8 个电子」「负电荷」。
_R12_ELECTRON_CORRECT = ("中括号", "方括号", "负电荷", "最外层", "8 个电子", "8个电子")


def _r12_fix_applicable(path, text):
    """是否对本章/表施加 R13+ 的 R12 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R12_FIX_EFFECTIVE_ROUND


def check_r12_fixes(path, text, errors):
    """R13 新增：R12 汇总复核已修 3 组问题防复现（见 R13 规划第六节）。

    1 免疫学术语：统一用「细胞因子」，禁旧称「淋巴因子」（旧称/纠正语境除外）；
    2 化学用语：NaCl 电子式须写「Na⁺ 与带中括号的氯离子，氯离子标出最外层
      8 个电子并注明负电荷」；离子化合物不得误写为「共用电子对」；
    3 台账数字：页面 3850 / 搜索 3838 / 计轮 13/20 / 工具链 306
      （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别，避免把正确辨析与旧轮次误报。仅 R13+ 生效。
    """
    if not _r12_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        # 1) 免疫术语：旧称「淋巴因子」无纠正语境即报错。
        if "淋巴因子" in line and not any(k in line for k in _R12_CORRECT_CTX):
            errors.append("{}: R12-1 免疫学术语统一用「细胞因子」，"
                          "勿写旧称「淋巴因子」".format(tag))

        # 2) 化学用语：NaCl/氯化钠的电子式表述须规范（中括号、8 电子、负电荷）。
        if ("NaCl" in line or "氯化钠" in line) and "电子式" in line:
            ctx = any(k in line for k in _R12_CORRECT_CTX)
            if "共用电子对" in line and not ctx:
                errors.append("{}: R12-2 NaCl 为离子化合物，电子式勿写成"
                              "「共用电子对」（须写 Na⁺ 与带中括号的氯离子）".format(tag))
            elif not any(k in line for k in _R12_ELECTRON_CORRECT) and not ctx:
                errors.append("{}: R12-2 NaCl 电子式须写「Na⁺ 与带中括号的氯离子，"
                              "氯离子标出最外层 8 个电子并注明负电荷」".format(tag))


# —— R14 五倍基线第七轮（高三一轮复习 深化）新增规则 ——
# R13 汇总复核已修 3 组问题（见 R14 规划第六节）做成防复现规则；只对 R14+ 生效。
# 注意：check_r10_fixes / check_r11_fixes / check_r12_fixes 维持既有正确口径，不得回退。
R13_FIX_EFFECTIVE_ROUND = 14
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
_R13_CORRECT_CTX = ("旧称", "现称", "统一", "勿写", "勿用", "避免", "应为",
                    "改为", "规范", "不写", "不再使用", "不要写成", "纠正",
                    "误写", "辨析", "勿把", "不能写成")
# 生态学正确口径：出现「K/2」（含全角斜杠）即视为已写出「K/2 左右」。
_K2_CORRECT = ("K/2", "K／2", "K／２", "K/２")


def _r13_fix_applicable(path, text):
    """是否对本章/表施加 R14+ 的 R13 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R13_FIX_EFFECTIVE_ROUND


def check_r13_fixes(path, text, errors):
    """R14 新增：R13 汇总复核已修 3 组问题防复现（见 R14 规划第六节）。

    1 生态学数量关系：渔业捕捞须写「捕捞后使种群数量维持在 K/2 左右，此时
      种群增长速率最大，有利于持续获得高产」；禁「K 值时增长速率最大」与
      「维持在 K 值高产」（K 值时增长速率为 0，不能持续高产）；
    2 生物术语：统一用「年龄结构」，禁旧称「年龄组成」（辨析语境除外）；
    3 台账数字：页面 4420 / 搜索 4408 / 计轮 14/20 / 工具链 306→351
      （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；含「K/2」的正确表述不误报。仅 R14+ 生效。
    """
    if not _r13_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        ctx = any(k in line for k in _R13_CORRECT_CTX)
        has_k2 = any(k in line for k in _K2_CORRECT)

        # 1) 生态学数量关系：K 值误用作「增长速率最大 / 持续高产」。
        if "捕捞" in line and not has_k2 and not ctx:
            if re.search(r"K\s*值\s*时[^。；\n]{0,20}增长速率最大", line) or \
                    re.search(r"K\s*值\s*时[^。；\n]{0,20}种群增长速率最大", line):
                errors.append("{}: R13-1 捕捞后应使种群数量维持在 K/2 左右，"
                              "此时增长速率最大；勿写「K 值时增长速率最大」".format(tag))
            if re.search(r"维持[^。；\n]{0,16}K\s*值[^。；\n]{0,16}高产", line) or \
                    re.search(r"K\s*值[^。；\n]{0,12}(?:持续)?高产", line):
                errors.append("{}: R13-1 捕捞须写「维持在 K/2 左右有利于持续高产」，"
                              "勿写「维持在 K 值高产」（K 值时增长速率为 0）".format(tag))

        # 2) 生物术语：统一「年龄结构」，禁旧称「年龄组成」。
        if "年龄组成" in line and not ctx:
            errors.append("{}: R13-2 生物术语统一用「年龄结构」，"
                          "勿写旧称「年龄组成」".format(tag))

# —— R15 五倍基线第八轮（高三二轮 · 专题突破）新增规则 ——
# R14 汇总复核已修 3 组问题（见 R15 规划第六节）做成防复现规则；只对 R15+ 生效。
# 注意：check_r10_fixes / check_r11_fixes / check_r12_fixes / check_r13_fixes
# 维持既有正确口径，不得回退。
R14_FIX_EFFECTIVE_ROUND = 15
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
# 注意：不要加入「基础」等被纠正词本身，否则会误放行违规行。
_R14_CORRECT_CTX = _R13_CORRECT_CTX + ("勿误", "错写", "不写为", "不可写成")


def _r14_fix_applicable(path, text):
    """是否对本章/表施加 R15+ 的 R14 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R14_FIX_EFFECTIVE_ROUND


def _peace_scope(line):
    """是否命中「和平与发展 / 时代主题与国际秩序」语境（避免误伤其他主题的「重要基础」）。"""
    return ("和平" in line and "发展" in line) or "时代主题" in line or "国际秩序" in line


def check_r14_fixes(path, text, errors):
    """R15 新增：R14 汇总复核已修 3 组问题防复现（见 R15 规划第六节）。

    1 政治教材口径：「和平是发展的前提，发展是和平的保障」；禁
       「发展是和平的基础」「发展是和平的重要基础」（教材口径为「保障」，
       「和平是发展的前提」才是基础侧表述，二者不可互换）；
    2 跨轮同主题口径一致性：R13/R14/R15 同主题章节统一「（重要）保障」，
       禁同一主题在不同轮次写成「（重要）基础」（全量比对由
       check_r14_cross_round_wording 完成，本函数逐行拦截 R15+ 新内容）；
    3 台账数字：页面 4990 / 搜索 4978 / 计轮 15/20 / 工具链 396
       （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；辨析旧表述的语境不误报。仅 R15+ 生效。
    """
    if not _r14_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R14_CORRECT_CTX):
            continue
        if not _peace_scope(line):
            continue
        # 1) 发展是和平的「基础 / 重要基础」→ 应为「保障 / 重要保障」。
        if re.search(r"发展\s*是\s*和平\s*的\s*(?:重要)?\s*基础", line):
            errors.append("{}: R14-1 政治教材口径统一「发展是和平的保障/重要保障」，"
                          "勿写成「发展是和平的基础/重要基础」".format(tag))


def check_r14_cross_round_wording(paths, errors):
    """R15 新增：R13/R14/R15 同主题「发展是和平的…」口径一致性全量检查。

    收集所有章节/速查表正文中「发展是和平的(重要)?(保障|基础)」表述，若同批
    文件里既出现「保障」又出现「基础」，判为跨轮口径不一致并报错。纠正语境
    （旧称/勿写/应为/辨析…）中的旧表述不参与比对。对 R13/R14/R15 均生效，
    与逐行规则 check_r14_fixes 的 R15+ 生效互补。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        for line in text.splitlines():
            if any(k in line for k in _R14_CORRECT_CTX):
                continue
            for m in re.finditer(r"发展\s*是\s*和平\s*的\s*((?:重要)?(?:保障|基础))", line):
                word = re.sub(r"\s", "", m.group(1))
                kind = "保障" if word.endswith("保障") else "基础"
                seen.setdefault(kind, []).append((path, word))
    if "保障" in seen and "基础" in seen:
        bad = seen["基础"][0]
        errors.append("{}: R14-2 跨轮同主题口径不一致：同批内容中既有「发展是和平的保障」"
                      "又有「发展是和平的基础」（如「{}」），须统一为「保障/重要保障」".format(
                          _tag(bad[0]), bad[1]))
    return seen


# —— R16 五倍基线第九轮（高三二轮 · 深化）新增规则 ——
# R15 汇总复核已修 2 组问题（见 R16 规划第六节）做成防复现规则；只对 R16+ 生效。
# 注意：check_r10_fixes / check_r11_fixes / check_r12_fixes / check_r13_fixes /
# check_r14_fixes 维持既有正确口径，不得回退。
R15_FIX_EFFECTIVE_ROUND = 16
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
# 注意：不要加入「资源」「配置」等被纠正词本身，否则会误放行违规行。
_R15_CORRECT_CTX = _R14_CORRECT_CTX + ("错写成", "勿写成", "不当", "旧说法")
# 经济全球化错误口径：把「实质」错写成「本质是资源在全球范围（内）优化配置」。
_ECON_WRONG_ESSENCE = re.compile(r"(?:本质|实质)(?:上)?\s*是?\s*资源")


def _r15_fix_applicable(path, text):
    """是否对本章/表施加 R16+ 的 R15 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R15_FIX_EFFECTIVE_ROUND


def check_r15_fixes(path, text, errors):
    """R16 新增：R15 汇总复核已修 2 组问题防复现（见 R16 规划第六节）。

    1 政治教材口径：经济全球化的实质是「以发达资本主义国家为主导的，要趋利避害」，
       禁写成「本质是资源在全球范围优化配置」「本质是资源在全球范围内的配置」；
    2 台账数字：页面 5560 / 搜索 5548 / 计轮 16/20 / 工具链 441
       （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；辨析旧表述的语境不误报。仅 R16+ 生效，避免把
    R05 等历史轮次的旧表述误判为缺陷。
    """
    if not _r15_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R15_CORRECT_CTX):
            continue
        if "经济全球化" in line and _ECON_WRONG_ESSENCE.search(line):
            errors.append("{}: R15-1 经济全球化实质须写「以发达资本主义国家为主导的，"
                          "要趋利避害」，勿写成「本质是资源在全球范围优化配置」".format(tag))


def check_r15_cross_round_wording(paths, errors):
    """R16 新增：R15/R16 同主题「经济全球化实质」口径一致性全量检查。

    只收集 R15、R16 轮次内容中「经济全球化……（本质|实质）……」表述：若同批
    既出现「（正确）以发达资本主义国家为主导」又出现「（错误）本质是资源…
    配置」，判为跨轮口径不一致并报错。纠正语境中的旧表述不参与比对。
    历史轮次（R01–R14）不纳入，避免把 R05 等旧表述误判为缺陷。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if round_num(meta.get("round")) not in (15, 16):
            continue
        for line in text.splitlines():
            if any(k in line for k in _R15_CORRECT_CTX):
                continue
            if "经济全球化" not in line:
                continue
            if "以发达资本主义国家为主导" in line:
                seen.setdefault("主导", []).append((path, line.strip()))
            if _ECON_WRONG_ESSENCE.search(line):
                seen.setdefault("资源配置", []).append((path, line.strip()))
    if "主导" in seen and "资源配置" in seen:
        bad = seen["资源配置"][0]
        errors.append("{}: R15-2 跨轮同主题口径不一致：R15/R16 经济全球化的实质既写了"
                      "「以发达资本主义国家为主导」又写了「本质是资源在全球范围优化配置」"
                      "（如「{}」），须统一为教材口径".format(_tag(bad[0]), bad[1][:60]))
    return seen


# —— R17 五倍基线第十轮（高三三轮 · 模拟与速查强化）新增规则 ——
# R16 汇总复核已修 2 组问题（见 R17 规划第六节）做成防复现规则；只对 R17+ 生效。
# 注意：check_r10_fixes / check_r11_fixes / check_r12_fixes / check_r13_fixes /
# check_r14_fixes / check_r15_fixes 维持既有正确口径，不得回退。
R16_FIX_EFFECTIVE_ROUND = 17
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
# 注意：不要加入「夏至」「正南」等被判定词本身，否则会误放行违规行。
_R16_CORRECT_CTX = _R15_CORRECT_CTX + ("须限定", "应限定", "限定条件", "条件不足", "不能套用")
# 地理规律错误口径：把「夏至日正午太阳位于正南」泛写到整个北半球，未限定
# 「北回归线以北」——北回归线以南地区夏至日正午太阳位于正北，南北回归线
# 之间还有太阳直射现象，不能一概断定位于正南。
_GEO_SUMMER_SOUTH = re.compile(
    r"夏至[^。；\n]{0,40}正午太阳[^。；\n]{0,20}(?:位于|处在|在|指向)\s*正南"
    r"|正午太阳[^。；\n]{0,20}(?:位于|处在|在|指向)\s*正南[^。；\n]{0,40}夏至"
)
# 正确限定：北回归线以北（含「北回归线及其以北」写法）。
_GEO_QUALIFIER = re.compile(r"北回归线(?:及其)?以北")


def _r16_fix_applicable(path, text):
    """是否对本章/表施加 R17+ 的 R16 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R16_FIX_EFFECTIVE_ROUND


def check_r16_fixes(path, text, errors):
    """R17 新增：R16 汇总复核已修 2 组问题防复现（见 R17 规划第六节）。

    1 地理规律适用条件：断定「夏至日昼长夜短且正午太阳位于正南」须限定
      「北半球北回归线以北某地」，禁泛写「北半球某地」（北回归线以南地区
      夏至日正午太阳位于正北，南北回归线之间还有太阳直射现象）；
    2 台账数字：页面 6130 / 搜索 6118 / 计轮 17/20 / 工具链 486
      （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；已写明「北回归线以北」的正确表述不误报、
    辨析旧说法的语境不误报。仅 R17+ 生效，避免把 R01–R16 历史轮次的
    泛写误判为缺陷。
    """
    if not _r16_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R16_CORRECT_CTX):
            continue
        if _GEO_QUALIFIER.search(line):
            continue
        if _GEO_SUMMER_SOUTH.search(line):
            errors.append("{}: R16-1 地理规律适用条件：断定「夏至日正午太阳位于正南」"
                          "须限定「北半球北回归线以北某地」，勿泛写「北半球某地」".format(tag))


def check_r16_cross_round_wording(paths, errors):
    """R17 新增：R16/R17 同主题「地球运动夏至日正午太阳方位」口径一致性全量检查。

    只收集 R16、R17 轮次内容中「夏至……正午太阳……正南」表述：若同批既出现
    带「北回归线以北」限定的正确表述，又出现未限定的泛写，判为跨轮口径不一致
    并报错。纠正语境中的旧表述不参与比对。历史轮次（R01–R15）不纳入。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if round_num(meta.get("round")) not in (16, 17):
            continue
        for line in text.splitlines():
            if any(k in line for k in _R16_CORRECT_CTX):
                continue
            if not _GEO_SUMMER_SOUTH.search(line):
                continue
            kind = "qualified" if _GEO_QUALIFIER.search(line) else "unqualified"
            seen.setdefault(kind, []).append((path, line.strip()))
    if "qualified" in seen and "unqualified" in seen:
        bad = seen["unqualified"][0]
        errors.append("{}: R16-2 跨轮同主题口径不一致：R16/R17 地球运动夏至日正午太阳"
                      "方位既写了「北回归线以北」限定又出现未限定泛写（如「{}」），"
                      "须统一限定「北半球北回归线以北某地」".format(_tag(bad[0]), bad[1][:60]))
    return seen


# —— R18 五倍基线第十一轮（高三三轮 · 深化）新增规则 ——
# R17 汇总复核已修 2 组问题（见 R18 规划第六节）做成防复现规则；只对 R18+ 生效。
# 注意：check_r10_fixes / … / check_r16_fixes 维持既有正确口径，不得回退。
R17_FIX_EFFECTIVE_ROUND = 18
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
# 不要加入「废丞相」「顶峰」等被判定词本身，否则会误放行违规行。
_R17_CORRECT_CTX = _R16_CORRECT_CTX + (
    "须统一", "应统一", "统一为", "应写为", "不能写成", "勿写成", "勿写",
    "不要写成", "错写", "旧表述", "已修", "纠正为", "防复现",
)
# 历史阶段结论错误口径：只写「明代废丞相使专制达到顶峰」，漏掉清代军机处。
# 君权顶峰在清代（军机处设立），明代废丞相只是使皇权空前强化，不能单独断为顶峰。
_HIST_PEAK_WRONG = re.compile(
    r"(?:废丞相|废除丞相|裁撤丞相)[^。；\n]{0,40}(?:顶峰|巅峰)"
    r"|(?:顶峰|巅峰)[^。；\n]{0,40}(?:废丞相|废除丞相|裁撤丞相)"
)
# 正确口径标志：清代设军机处（含「军机大臣」「雍正设军机处」等写法）。
_HIST_PEAK_CORRECT = re.compile(r"军机处|军机大臣|雍正帝设")


def _r17_fix_applicable(path, text):
    """是否对本章/表施加 R18+ 的 R17 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R17_FIX_EFFECTIVE_ROUND


def check_r17_fixes(path, text, errors):
    """R18 新增：R17 汇总复核已修 2 组问题防复现（见 R18 规划第六节）。

    1 历史制度演变阶段结论：君主专制顶峰在清代（设军机处），须写
      「明代废丞相、清代设军机处使君主专制达到顶峰」，禁单独写
      「明代废丞相使专制达到顶峰」；
    2 台账数字：页面 6700 / 搜索 6688 / 计轮 18/20 / 工具链 531
      （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；已写明「清代设军机处」的正确表述不误报、
    辨析旧说法的语境不误报。仅 R18+ 生效，避免把 R01–R17 历史轮次的
    旧表述误判为缺陷。
    """
    if not _r17_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R17_CORRECT_CTX):
            continue
        if not _HIST_PEAK_WRONG.search(line):
            continue
        if _HIST_PEAK_CORRECT.search(line):
            continue
        errors.append("{}: R17-1 历史阶段结论：君主专制顶峰在清代（设军机处），须写"
                      "「明代废丞相、清代设军机处使君主专制达到顶峰」，禁单独写"
                      "「明代废丞相使专制达到顶峰」".format(tag))


def check_r17_cross_round_wording(paths, errors):
    """R18 新增：R17/R18 同主题「政治制度·君主专制顶峰阶段结论」口径一致性全量检查。

    只收集 R17、R18 轮次内容中「废丞相……顶峰」表述：若同批既出现带
    「清代设军机处」的正确表述，又出现未限定的错误表述，判为跨轮口径不一致
    并报错。纠正语境中的旧表述不参与比对。历史轮次（R01–R16）不纳入。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if round_num(meta.get("round")) not in (17, 18):
            continue
        for line in text.splitlines():
            if any(k in line for k in _R17_CORRECT_CTX):
                continue
            if not _HIST_PEAK_WRONG.search(line):
                continue
            kind = "correct" if _HIST_PEAK_CORRECT.search(line) else "wrong"
            seen.setdefault(kind, []).append((path, line.strip()))
    if "correct" in seen and "wrong" in seen:
        bad = seen["wrong"][0]
        errors.append("{}: R17-2 跨轮同主题口径不一致：R17/R18 政治制度·君主专制顶峰"
                      "阶段结论既写了「明代废丞相、清代设军机处」正确口径，又出现"
                      "「明代废丞相使专制达到顶峰」错误表述（如「{}」），须统一"
                      "为教材口径".format(_tag(bad[0]), bad[1][:60]))
    return seen


# —— R19 五倍基线第十二轮（全量查漏补缺）新增规则 ——
# R18 汇总复核已修 2 组问题（见 R19 规划第六节）做成防复现规则；只对 R19+ 生效。
# 注意：check_r10_fixes / … / check_r17_fixes 维持既有正确口径，不得回退。
R18_FIX_EFFECTIVE_ROUND = 19
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的旧说法。
# 不要加入「昼夜长短」「只适用」「北回归线」等被判定词本身，否则会误放行违规行。
# 从 R17 语境继承时剔除「限定条件」：它是 R18 错误原句「…的限定条件」的组成部分，
# 保留会误放行本规则要拦的条件扩大化表述；R16 规则仍用原语境，不受影响。
_R18_CORRECT_CTX = tuple(k for k in _R17_CORRECT_CTX if k != "限定条件") + (
    "昼夜长短规律另有", "昼夜长短规律适用", "昼夜长短规律在不同", "另有适用范围",
    "适用范围不同", "不可扩大", "不得扩大", "勿扩大",
)
# 条件扩大化错误口径：把「正午太阳方位规律（夏至日正午太阳位于正南限北回归线以北）」
# 扩大写成「昼夜长短规律只适用于北回归线以北」。昼夜长短规律适用于北半球更大范围
# （夏半年昼长夜短），只有「夏至日正午太阳位于正南」才需限定北回归线以北。
# 「昼夜长短规律」必须是「只适用」的主语才判错；中间出现逗号/冒号等分句标记
# 说明另起一个正确分句（如「昼夜长短规律须按纬度判断，正午太阳方位规律只适用
# 于北回归线以北」），不得误报。
_GEO_DAYLIGHT_OVERQUAL = re.compile(
    r"昼夜长短规律[^。；\n，、：]{0,8}(?:只|仅)适用[^。；\n]{0,20}北回归线"
    r"|(?:只|仅)适用[^。；\n]{0,20}北回归线[^。；\n，、：]{0,12}昼夜长短规律"
)
# 正确表述标志：正午太阳方位规律 + 北回归线以北（精确限定方位规律，不扩大到昼夜长短）。
_GEO_AZIMUTH_QUALIFIED = re.compile(
    r"正午太阳方位规律[^。；\n]{0,40}北回归线(?:及其)?以北"
    r"|北回归线(?:及其)?以北[^。；\n]{0,40}正午太阳方位规律"
)


def _r18_fix_applicable(path, text):
    """是否对本章/表施加 R19+ 的 R18 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R18_FIX_EFFECTIVE_ROUND


def check_r18_fixes(path, text, errors):
    """R19 新增：R18 汇总复核已修 2 组问题防复现（见 R19 规划第六节）。

    1 地理规律条件精确：「正午太阳方位规律——夏至日正午太阳位于正南只适用于
      北半球北回归线以北某地」不得扩大为「昼夜长短规律只适用于北回归线以北」；
      昼夜长短规律另有适用范围（夏半年北半球昼长夜短）。
    2 台账数字：页面 7270 / 搜索 7258 / 计轮 19/20 / 工具链 576
      （随 step 6 同步，构建期比对，非内容行规则）。

    逐行判定 + 纠正语境识别；已写明「正午太阳方位规律」的正确表述不误报、
    辨析旧说法的语境不误报。仅 R19+ 生效，避免把 R01–R18 历史轮次的旧表述
    误判为缺陷。
    """
    if not _r18_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R18_CORRECT_CTX):
            continue
        if _GEO_DAYLIGHT_OVERQUAL.search(line):
            errors.append("{}: R18-1 地理规律条件精确：正午太阳方位规律「夏至日正午太阳"
                          "位于正南只适用于北半球北回归线以北某地」不得扩大为「昼夜长短"
                          "规律只适用于北回归线以北」".format(tag))


def check_r18_cross_round_wording(paths, errors):
    """R19 新增：R17/R18/R19 同主题「地理规律适用条件」口径一致性全量检查。

    只收集 R17、R18、R19 轮次内容中「正午太阳方位规律 / 昼夜长短……北回归线」
    表述：若同批既出现「正午太阳方位规律须限定北回归线以北」的正确表述，又出现
    把限定扩大为「昼夜长短规律只适用于北回归线以北」的错误表述，判为跨轮口径
    不一致并报错。纠正语境中的旧表述不参与比对。历史轮次（R01–R16）不纳入。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if round_num(meta.get("round")) not in (17, 18, 19):
            continue
        for line in text.splitlines():
            if any(k in line for k in _R18_CORRECT_CTX):
                continue
            if _GEO_AZIMUTH_QUALIFIED.search(line):
                seen.setdefault("qualified", []).append((path, line.strip()))
            elif _GEO_DAYLIGHT_OVERQUAL.search(line):
                seen.setdefault("overqualified", []).append((path, line.strip()))
    if "qualified" in seen and "overqualified" in seen:
        bad = seen["overqualified"][0]
        errors.append("{}: R18-2 跨轮同主题口径不一致：R17/R18/R19 地理规律适用条件既"
                      "写了「正午太阳方位规律夏至日正午太阳位于正南只适用于北回归线以北」"
                      "正确口径，又出现把限定扩大为「昼夜长短规律只适用于北回归线以北」"
                      "的错误表述（如「{}」），须统一精确限定方位规律".format(
                          _tag(bad[0]), bad[1][:60]))
    return seen

# —— R20 五倍基线终轮（终检与发布准备）新增规则 ——
# R19 汇总复核已修 2 组问题（见 R20 规划第六节）做成防复现规则；只对 R20+ 生效。
# 注意：check_r10_fixes / … / check_r18_fixes 维持既有正确口径，不得回退。
R19_FIX_EFFECTIVE_ROUND = 20
# 纠正语境：出现这些词说明本行在辨析旧表述/错写，允许出现被纠正的错误条件。
# 继承 R06/R08 的纠正语境并补充「误认为/若从/不发生/要求/无论/须」等辨析说法。
_R19_CORRECT_CTX = tuple(dict.fromkeys(
    tuple(_R06_CORRECT) + tuple(_R08_CORRECT) + (
        "误认为", "误区", "辨析", "纠正", "不发生", "不会",
        "无论", "不可", "不能", "勿", "勿写",
    )
))
# R19-1 全反射条件错误：把「光从光密射向光疏」误写成「光从光疏射向光密」。
# 只在同行出现「全反射/临界角」时判定；纠正语境（误认为…须…/若从…不发生）不误报。
_REFL_DENSE_TO_SPARSE = re.compile(
    r"光密[^。；\n，、：]{0,12}(?:射入|入射|射向)[^。；\n，、：]{0,12}光疏")
_REFL_SPARSE_TO_DENSE = re.compile(
    r"光疏[^。；\n，、：]{0,12}(?:射入|入射|射向)[^。；\n，、：]{0,12}光密")


def _r19_fix_applicable(path, text):
    """是否对本章/表施加 R20+ 的 R19 已修问题防复现规则。"""
    if str(getattr(path, "name", "")) == "README.md":
        return False
    meta, _body = parse_frontmatter(text)
    return round_num(meta.get("round")) >= R19_FIX_EFFECTIVE_ROUND


def _r19_flux_in_nonphysics(path, line):
    """磁通量误写入数学区/非物理学科（R19-2，仅 R20+）。提及「物理」的辨析句放行。"""
    if "磁通量" not in line and not re.search(r"Φ\s*=\s*BS", line):
        return False
    if "物理" in line:
        return False
    name = str(getattr(path, "name", ""))
    path_str = _tag(path)
    math_file = "shuxue" in path_str or "数学" in name or "数学" in path_str
    other = any(s in line for s in (
        "数学", "化学", "生物", "语文", "英语", "历史", "地理", "政治", "思想政治"))
    return math_file or other


def check_r19_fixes(path, text, errors):
    """R20 新增：R19 撰写期已修 2 组问题防复现（见 R20 规划第六节）。

    1 全反射条件精确：全反射须「光从光密介质射向光疏介质且入射角大于临界角」，
       禁写成「光从光疏射向光密」（R19 撰写时曾触发 R06-3 临界角规则后改写）；
    2 磁通量归物理：磁通量（Φ=BS）是物理量，不得写入数学区/非物理学科资料
       （R19 撰写时曾触发 R08-5 磁通量归物理规则后改写）。
    逐行判定 + 纠正语境识别（「误认为…须…」「若从…不发生」等辨析不误报）。
    仅 R20+ 生效，避免把 R01–R19 历史轮次的旧表述误判为缺陷。
    """
    if not _r19_fix_applicable(path, text):
        return
    tag = _tag(path)
    for line in text.splitlines():
        if any(k in line for k in _R19_CORRECT_CTX):
            continue
        if ("全反射" in line or "临界角" in line) and _REFL_SPARSE_TO_DENSE.search(line):
            errors.append("{}: R19-1 全反射须光从光密介质射向光疏介质且入射角大于临界角，"
                          "禁写光从光疏射向光密".format(tag))
        if _r19_flux_in_nonphysics(path, line):
            errors.append("{}: R19-2 磁通量归物理，勿写入数学区/非物理学科资料".format(tag))


def check_r19_cross_round_wording(paths, errors):
    """R20 新增：R18/R19/R20 同主题「全反射条件」口径一致性全量检查。

    只收集 R18、R19、R20 轮次内容中「全反射/临界角 + 光密射向光疏/光疏射向光密」
    表述：若同批既出现正确口径（光密→光疏），又出现错误条件（光疏→光密且无纠正
    语境），判为跨轮口径不一致并报错。正确口径句始终参与比对（不受纠正语境词影响）；
    历史轮次（R01–R17）不纳入。
    """
    seen = {}
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        meta, _ = parse_frontmatter(text)
        if round_num(meta.get("round")) not in (18, 19, 20):
            continue
        for line in text.splitlines():
            if "全反射" not in line and "临界角" not in line:
                continue
            if _REFL_DENSE_TO_SPARSE.search(line):
                seen.setdefault("qualified", []).append((path, line.strip()))
            elif (_REFL_SPARSE_TO_DENSE.search(line)
                  and not any(k in line for k in _R19_CORRECT_CTX)):
                seen.setdefault("overqualified", []).append((path, line.strip()))
    if "qualified" in seen and "overqualified" in seen:
        bad = seen["overqualified"][0]
        errors.append("{}: R19-3 跨轮同主题口径不一致：R18/R19/R20 全反射条件既写了"
                      "「光从光密介质射向光疏介质且入射角大于临界角」正确口径，又出现"
                      "「光从光疏射向光密」错误表述（如「{}」），须统一为光密到光疏".format(
                          _tag(bad[0]), bad[1][:60]))
    return seen
