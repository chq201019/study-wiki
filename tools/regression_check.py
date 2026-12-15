#!/usr/bin/env python3
"""R20 回归规则库校验：把 R01–R19 已修问题的可机检模式沉淀为每轮必跑项（终检与发布准备）。

规则来源（R03/R04 汇总复核报告第六节、R05 规避清单及 R06 批次规划第六节）：
标题层级跳号、byline 不一致、错误引文「血飞白练」、英语词性错误 disable、
化学氢化物表述、生物减数分裂阶段限定、README 旧轮次字面量、叠词与繁体字。

R05 起覆盖 frontmatter 规范与 stage-round 映射；R06 新增 R05 已修 9 项问题的
防复现规则（wiki_rules.check_r05_fixes）：引文出处、明明德词性、that 从句、
副词词形、直线与双曲线分类、热化学条件、易错点句式、法国政体。
R07 新增 R06 已修 13 项问题的防复现规则（wiki_rules.check_r06_fixes）：
世界市场口径、临界角/抛物线焦点、归释义、民主与专政/副词拼写、法向量与
线面垂直、焓变比较、《临时约法》性质、汉代监察官、极点角/南坡/能量流动、
ΔH 状态与中和热基准（同名覆盖由 check_no_overwrite.py 覆盖）。
R08 新增：R07 已修 7 组问题的防复现（check_r07_fixes）、专题表 stage 覆盖标注
（check_topic_stage）、五倍基线数量下限（check_fivex_baseline）。
R09 新增：R08 已修 6 组问题防复现（check_r08_fixes）、标题—内容一致性
（check_title_content_consistency）、同章模板重复检测（check_template_repetition）、
速查表要点对应表名（check_point_title_mapping），后三项只对 R09+ 生效。
R10 新增：四段语义对应（check_four_part_semantic_mapping）、导语句句号
（check_intro_sentence_period）、R09 已修 5 组防复现（check_r09_fixes），三项只对
R10+ 生效；满量扫描 2128 个内容文件。与 link_check.py 共用 tools/wiki_rules.py；
0 错误 0 警告才算通过。
R11 新增：R10 已修 4 组防复现（check_r10_fixes）—— 2-溴丙烷有机命名、概念五种
基本关系（全同/包含/交叉/矛盾/反对）、气体定律条件前提（查理等容/盖吕萨克等压/
玻意耳等温，不可互换）、台账页面 2710/搜索 2698/计轮 11/20；仅 R11+ 生效；
满量扫描 2698 个内容文件。
R12 新增：R11 已修 5 组防复现（check_r11_fixes）—— Br₂/HBr 试剂口径（维持按试剂
区分、不回退）、wiki_rules 规则口径、地质作用（侵蚀成峡谷/堆积成冲积平原）、
自治机关（人民代表大会和人民政府，禁模板残句）、台账 3280/3268/12·20/261；
仅 R12+ 生效；满量扫描 3268 个内容文件。
R13 新增：R12 已修 3 组防复现（check_r12_fixes）—— 免疫学术语统一「细胞因子」（禁
旧称「淋巴因子」）、NaCl 电子式（Na⁺ 与带中括号氯离子、标 8 电子与负电荷，禁共用
电子对）、台账 3850/3838/13·20/306；仅 R13+ 生效；满量扫描 3838 个内容文件。
R14 新增：R13 已修 3 组防复现（check_r13_fixes）—— 生态学数量关系（捕捞后维持 K/2
左右，此时增长速率最大，利于持续高产；禁「K 值时增长速率最大/维持 K 值高产」）、
生物术语统一「年龄结构」（禁「年龄组成」）、台账 4420/4408/14·20/351；仅 R14+
生效；满量扫描 4408 个内容文件。
R15 新增：R14 已修 3 组防复现（check_r14_fixes）—— 政治教材口径「发展是和平的保障/
重要保障」禁「基础/重要基础」、R13/R14/R15 跨轮同主题口径一致性
（check_r14_cross_round_wording）、台账 4990/4978/15·20/396；逐行规则仅 R15+
生效，跨轮一致性对 R13–R15 全量比对；满量扫描 4978 个内容文件。
R16 新增：R15 已修 2 组防复现（check_r15_fixes）—— 政治教材口径「经济全球化
的实质是以发达资本主义国家为主导的，要趋利避害」禁「本质是资源在全球范围
优化配置」、台账 5560/5548/16·20/441；逐行规则仅 R16+ 生效，另设
check_r15_cross_round_wording 对 R15/R16 同主题全量比对；满量扫描 5548 个内容文件。
R17 新增：R16 已修 2 组防复现（check_r16_fixes）—— 地理《地球运动》规律须限定「北回归线
以北」禁泛写「北半球某地」、台账 6130/6118/17·20/486；逐行规则仅 R17+ 生效，另设
check_r16_cross_round_wording 对 R16/R17 同主题全量比对；满量扫描 6118 个内容文件。
R18 新增：R17 已修 2 组防复现（check_r17_fixes）—— 历史阶段结论须写「明代废丞相、
清代设军机处使君主专制达到顶峰」禁单独写「明代废丞相使专制达到顶峰」、台账
6700/6688/18·20/531；逐行规则仅 R18+ 生效，另设 check_r17_cross_round_wording
对 R17/R18 同主题全量比对；满量扫描 6688 个内容文件。
R19 新增：R18 已修 2 组防复现（check_r18_fixes）—— 地理规律条件精确化，「正午太阳
方位规律：夏至日正午太阳位于正南只适用于北半球北回归线以北某地」禁扩大为
「昼夜长短规律只适用于北回归线以北」、台账 7270/7258/19·20/576；逐行规则仅
R19+ 生效，另设 check_r18_cross_round_wording 对 R17/R18/R19 同主题全量比对；
满量扫描 7258 个内容文件。
R20 新增：R19 撰写期已修 2 组问题防复现（check_r19_fixes）—— 全反射须「光从光密
介质射向光疏介质且入射角大于临界角」禁写成「光从光疏射向光密」、磁通量 Φ=BS
归物理禁写入数学区与非物理学科资料（辨析语境不误报）、台账 7840/7828/20·20/621；
逐行规则仅 R20+ 生效，另设 check_r19_cross_round_wording 对 R18/R19/R20 同主题
全量比对；满量扫描 7828 个内容文件。
"""
import json
import sys
from pathlib import Path

import wiki_rules as rules

ROOT = Path(__file__).resolve().parent.parent
errors = []

content_files = [p for p in (ROOT / "subjects").rglob("*.md")
                 if p.name != "README.md"]
content_files += [p for p in (ROOT / "cheatsheets").rglob("*.md")
                  if p.name != "README.md"]
# 扫描范围：全部学科/速查表内容 + 根 README（对外文档须干净）。
# docs/ 为过程文档，会合法引用「已修问题」原文（如「血飞白练」「disable」），
# 故不纳入回归模式扫描，避免把规避清单本身误判为缺陷。
scan_files = list(content_files)
readme = ROOT / "README.md"
if readme.exists():
    scan_files.append(readme)

trad_hits = 0
dup_hits = 0
for path in scan_files:
    text = path.read_text(encoding="utf-8")
    before = len(errors)
    rules.check_regression(path, text, errors)
    # R06 新增：R05 已修 9 项问题的防复现规则（就近/同行判定，零误报）
    rules.check_r05_fixes(path, text, errors)
    # R07 新增：R06 已修 13 项问题的防复现规则（同行判定 + 纠正语境识别）
    rules.check_r06_fixes(path, text, errors)
    # R08 新增：R07 已修 7 组问题的防复现 + 专题表 stage 覆盖标注
    rules.check_r07_fixes(path, text, errors)
    rules.check_topic_stage(path, text, rules.parse_frontmatter(text)[0], errors)
    # R09 新增（须最先就绪，供并行 A/B 写入前自检）：R08 已修 6 组防复现 +
    # 标题—内容一致性 / 模板重复 / 要点对应表名（后两项只对 R09+ 生效）
    rules.check_r08_fixes(path, text, errors)
    rules.check_title_content_consistency(path, text, errors)
    rules.check_template_repetition(path, text, errors)
    rules.check_point_title_mapping(path, text, errors)
    # R10 新增（须最先就绪，供并行 A/B 写入前自检）：四段语义对应 / 导语句句号 /
    # R09 已修 5 组防复现（前两项仅 R10+ 生效，对前轮内容零误报）
    rules.check_four_part_semantic_mapping(path, text, errors)
    rules.check_intro_sentence_period(path, text, errors)
    rules.check_r09_fixes(path, text, errors)
    # R11 新增（须最先就绪，供并行 A/B 写入前自检）：R10 已修 4 组防复现
    # （2-溴丙烷 / 概念五种关系 / 气体定律条件前提 / 台账数字，仅 R11+ 生效）
    rules.check_r10_fixes(path, text, errors)
    # R12 新增（须最先就绪，供并行 A/B 写入前自检）：R11 已修 5 组防复现
    # （试剂口径 / 侵蚀堆积 / 自治机关残句等，仅 R12+ 生效；台账由 step 6 同步）
    rules.check_r11_fixes(path, text, errors)
    # R13 新增（须最先就绪，供并行 A/B 写入前自检）：R12 已修 3 组防复现
    # （细胞因子术语 / NaCl 电子式，台账由 step 6 同步；仅 R13+ 生效）
    rules.check_r12_fixes(path, text, errors)
    # R14 新增（须最先就绪，供并行 A/B 写入前自检）：R13 已修 3 组防复现
    # （K/2 捕捞数量关系 / 年龄结构术语，台账由 step 6 同步；仅 R14+ 生效）
    rules.check_r13_fixes(path, text, errors)
    # R15 新增（须最先就绪，供并行 A/B 写入前自检）：R14 已修 3 组防复现
    # （发展是和平的保障禁基础 / 跨轮口径由 check_r14_cross_round_wording
    # 全量比对 / 台账由 step 6 同步；逐行规则仅 R15+ 生效）
    rules.check_r14_fixes(path, text, errors)
    # R16 新增（须最先就绪，供并行 A/B 写入前自检）：R15 已修 2 组防复现
    # （经济全球化实质口径禁「本质是资源…配置」/ 台账由 step 6 同步；仅 R16+ 生效）
    rules.check_r15_fixes(path, text, errors)
    # R17 新增（须最先就绪，供并行 A/B 写入前自检）：R16 已修 2 组防复现
    # （地理地球运动规律须限定「北回归线以北」/ 台账由 step 6 同步；仅 R17+ 生效）
    rules.check_r16_fixes(path, text, errors)
    # R18 新增（须最先就绪，供并行 A/B 写入前自检）：R17 已修 2 组防复现
    # （历史君主专制顶峰阶段结论须含「清代设军机处」/ 台账由 step 6 同步；仅 R18+ 生效）
    rules.check_r17_fixes(path, text, errors)
    # R19 新增（须最先就绪，供并行 A/B 写入前自检）：R18 已修 2 组防复现
    # （正午太阳方位规律限定北回归线以北，禁扩大为昼夜长短规律/ 台账由 step 6 同步；仅 R19+ 生效）
    rules.check_r18_fixes(path, text, errors)
    # R20 新增（须最先就绪，供并行 A/B 写入前自检）：R19 撰写期已修 2 组防复现
    # （全反射须光密到光疏禁光疏到光密 / 磁通量归物理禁入数学区；辨析语境不误报；仅 R20+ 生效）
    rules.check_r19_fixes(path, text, errors)
    # byline 一致性作为回归规则库的一项（思政统一「思想政治」）
    meta, _ = rules.parse_frontmatter(text)
    if meta:  # 只对含 frontmatter 的内容文件检查
        rules.check_byline(path, text, meta, errors)
        # R05 起：frontmatter 规范与 stage-round 映射纳入回归必跑项
        parts = tuple(path.parts)
        if "subjects" in parts:
            rules.check_frontmatter_fields(path, meta, rules.CH_REQUIRED,
                                           rules.CH_ALLOWED, errors)
        else:
            rules.check_frontmatter_fields(path, meta, rules.CS_REQUIRED,
                                           rules.CS_ALLOWED, errors)
        rules.check_stage_round(path, meta, errors)
    if any("繁体字" in e for e in errors[before:]):
        trad_hits += 1
    if any("叠词" in e for e in errors[before:]):
        dup_hits += 1

# R15 新增：R13/R14/R15 跨轮同主题口径一致性全量比对（一次，非逐文件）
rules.check_r14_cross_round_wording(content_files, errors)
# R16 新增：R15/R16 跨轮同主题「经济全球化实质」口径一致性全量比对（一次，非逐文件）
rules.check_r15_cross_round_wording(content_files, errors)
# R17 新增：R16/R17 同主题「地球运动夏至日正午太阳方位」口径一致性全量比对（一次）
rules.check_r16_cross_round_wording(content_files, errors)
# R18 新增：R17/R18 同主题「政治制度·君主专制顶峰阶段结论」口径一致性全量比对（一次）
rules.check_r17_cross_round_wording(content_files, errors)
# R19 新增：R17/R18/R19 同主题「地理规律适用条件」口径一致性全量比对（一次）
rules.check_r18_cross_round_wording(content_files, errors)
# R20 新增：R18/R19/R20 同主题「全反射条件」口径一致性全量比对（一次）
rules.check_r19_cross_round_wording(content_files, errors)

# README 旧轮次字面量：示例轮次不得落后于当前轮次
index_path = ROOT / "data" / "index.json"
if not index_path.exists():
    errors.append("缺少 data/index.json，无法判定当前轮次")
else:
    index = json.loads(index_path.read_text(encoding="utf-8"))
    if readme.exists():
        rules.check_readme_rounds(readme.read_text(encoding="utf-8"),
                                  index.get("round", "R01"), errors)
    # R08：五倍基线专项（数量下限 405/2025/165/每表 12 点）
    rules.check_fivex_baseline(index, errors)

print("回归规则库扫描：{} 个 Markdown（章节/速查表/README）".format(len(scan_files)))
print("命中统计：繁体 {} 篇、叠词 {} 篇".format(trad_hits, dup_hits))
print("规则覆盖：frontmatter 字段/类型/未声明字段 / stage-round 映射（含 R20） / byline 一致 / 标题层级 / 表格列数 / chapter↔H1 / 标题-内容一致性 / 模板重复 / 要点对应表名 / 四段语义对应 / 导语句句号 / R10 已修 4 组防复现 / R11 已修 5 组防复现 / R12 已修 3 组防复现 / R13 已修 3 组防复现 / R14 已修 3 组防复现 / R15 已修 2 组防复现 / R16 已修 2 组防复现 / R17 已修 2 组防复现 / R18 已修 2 组防复现 / R19 已修 2 组防复现 / 错误引文 / 词性错配 / 表述限定 / 旧轮次 / 繁体 / 叠词")
print("R05 已修问题防复现：引文出处 / 明明德词性 / that 从句 / 副词词形 / 双曲线分类 / 热化学条件 / 易错点句式 / 法国政体（R06 新增）")
print("R06 已修问题防复现：世界市场口径 / 临界角与抛物线焦点 / 归释义 / 民主专政与 crucially / 法向量与线面垂直 / 焓变比较 / 临时约法 / 汉代监察官 / 极点角与南坡与能量流动 / ΔH 与中和热（R07 新增）")
print("R07 已修问题防复现：余弦导数口诀 / 商导数前提 / 磁电式电表刻度与左手定则 / 变压器升降压 / 完全民事行为能力 / 专题表 stage 覆盖 / 搜索条目数（R08 新增）")
print("R08 已修问题防复现：动物致害免责重大过失 / 民主与专政为国家政权两方面 / 民法表不混入非民法条 / 磁通量归物理 / 要点对应表名（R09 新增）")
print("反错配/反模板（R09 新增）：章节 H1 与知识点关键词重合度 / 同章 5 点句式不重复 / 速查表要点对应表名（仅 R09+ 生效）")
print("R09 已修问题防复现（R10 新增）：词形派生 carefully / 绝对零度下限零开 / 发展方式 / 导语句句号 / 台账数字（前三项仅 R10+ 生效）")
print("四段语义对应（R10 新增）：定义/公式/例题/易错须对应本章标题与本知识点，防邻章邻点循环错位（仅 R10+ 生效）")
print("R10 已修问题防复现（R11 新增）：2-溴丙烷命名 / 概念五种基本关系（全同·包含·交叉·矛盾·反对） / 气体定律条件前提（查理等容·盖吕萨克等压·玻意耳等温） / 台账页面2710·搜索2698·计轮11/20（前三项仅 R11+ 生效）")
print("R11 已修问题防复现（R12 新增）：Br₂ 加成→1,2-二溴丙烷 / HBr 加成→2-溴丙烷 / 地质侵蚀成峡谷·堆积成冲积平原 / 自治机关是人民代表大会和人民政府 / 台账页面3280·搜索3268·计轮12/20·工具链261（仅 R12+ 生效）")
print("R12 已修问题防复现（R13 新增）：免疫术语统一「细胞因子」（禁旧称淋巴因子） / NaCl 电子式（Na⁺ 与带中括号氯离子，标 8 电子与负电荷，禁共用电子对） / 台账页面3850·搜索3838·计轮13/20·工具链306（前两项仅 R13+ 生效）")
print("R13 已修问题防复现（R14 新增）：捕捞后维持 K/2 左右（此时增长速率最大、利于持续高产，禁 K 值误用） / 生物术语统一「年龄结构」（禁年龄组成） / 台账页面4420·搜索4408·计轮14/20·工具链351（前两项仅 R14+ 生效）")
print("R14 已修问题防复现（R15 新增）：政治教材口径「发展是和平的保障/重要保障」（禁「基础/重要基础」） / 跨轮同主题口径 R13·R14·R15 统一「保障」 / 台账页面4990·搜索4978·计轮15/20·工具链396（前两项仅 R15+ 生效，跨轮一致性对 R13–R15 全量比对）")
print("R15 已修问题防复现（R16 新增）：政治教材口径「经济全球化的实质是以发达资本主义国家为主导的，要趋利避害」（禁「本质是资源在全球范围优化配置」） / 跨轮同主题口径 R15·R16 统一 / 台账页面5560·搜索5548·计轮16/20·工具链441（逐行仅 R16+ 生效，跨轮一致性对 R15–R16 全量比对）")
print("R16 已修问题防复现（R17 新增）：地理规律适用条件「夏至日正午太阳位于正南」须限定「北半球北回归线以北某地」（禁泛写「北半球某地」） / 跨轮同主题口径 R16·R17 统一 / 台账页面6130·搜索6118·计轮17/20·工具链486（逐行仅 R17+ 生效，跨轮一致性对 R16–R17 全量比对）")
print("R17 已修问题防复现（R18 新增）：历史阶段结论「明代废丞相、清代设军机处使君主专制达到顶峰」（禁单独写「明代废丞相使专制达到顶峰」） / 跨轮同主题口径 R17·R18 统一 / 台账页面6700·搜索6688·计轮18/20·工具链531（逐行仅 R18+ 生效，跨轮一致性对 R17–R18 全量比对）")
print("R18 已修问题防复现（R19 新增）：地理规律条件精确化「正午太阳方位规律：夏至日正午太阳位于正南只适用于北半球北回归线以北某地」（禁扩大为「昼夜长短规律只适用于北回归线以北」） / 跨轮同主题口径 R17·R18·R19 统一 / 台账页面7270·搜索7258·计轮19/20·工具链576（逐行仅 R19+ 生效，跨轮一致性对 R17–R19 全量比对）")
print("R19 已修问题防复现（R20 新增）：全反射条件「光从光密介质射向光疏介质且入射角大于临界角」（禁「光从光疏射向光密」） / 磁通量 Φ=BS 归物理（禁写入数学区/非物理学科资料；辨析语境不误报） / 跨轮同主题口径 R18·R19·R20 统一 / 台账页面 7840·搜索 7828·计轮 20/20·工具链 621（逐行仅 R20+ 生效，跨轮一致性对 R18–R20 全量比对）")
print("五倍基线专项：已开写轮次 ≥405 章 / ≥2025 知识点 / ≥165 表 / 每表 ≥12 点 / 9 科全覆盖（R08 新增）")
if errors:
    print("发现 {} 个回归问题：".format(len(errors)), file=sys.stderr)
    for e in errors:
        print(" - " + e, file=sys.stderr)
    sys.exit(1)
print("回归规则库校验通过：0 错误 0 警告。")
