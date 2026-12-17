#!/usr/bin/env python3
"""生成 9 个科目首页 subjects/<code>/README.md。

R02 增强：
- 章节/速查表按 round 分区展示（轮次 → 学段/类型）；
- 顶部显示本科目章节数、知识点数、速查表数及涉及轮次；
- 第四节给出返回全站 9 个科目首页的导航；
- 正文不写入 YAML frontmatter，避免与章节元数据混淆。

R03 增强：第四节新增全站搜索页链接（导航 v2）。

R06 增强（三倍扩容）：主学段维持选择性必修一（语文「选择性必修上册」），
计划章节占位扩到每科 9 章；页头补充各轮次章节数，新增速查表索引页链接；
按轮次分区遍历真实文件、不截断、不硬编码数量。

可重复执行：只覆盖科目首页，不触碰章节与速查表文件。
章节/速查表链接按磁盘上真实存在的文件生成；尚未写入的条目以占位文字显示，
避免产生断链。build.sh 会在每次构建前调用本脚本，保证首页始终与内容同步。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# 代码 -> (中文名, 本轮主学段, 主要模块, 计划章节名)
# 本轮（R06·三倍扩容）主学段为选择性必修一；语文为选择性必修上册。
# 计划章节扩到每科 9 章（与 R06 批次规划第二节逐条一致），仅作无 frontmatter 时的回退。
SUBJECTS = [
    ("yuwen", "语文", "选择性必修上册", "古诗文、现代文阅读、写作、整本书阅读、语言文字运用",
     ["《论语》十二章修身思想深化", "《大学之道》三纲领八条目", "《老子》四章与五石之瓠",
      "《兼爱》与墨家思想", "理论文章阅读深化", "新闻写作与报道阅读",
      "报告文学与纪实作品", "外国小说阅读（叙事视角）", "逻辑的力量"]),
    ("shuxue", "数学", "选择性必修一", "集合与函数、三角、数列、立体几何、解析几何、概率统计、导数",
     ["空间向量基本定理与坐标", "空间向量与线面平行", "空间向量与线面垂直",
      "空间角的向量解法", "空间距离的向量解法", "直线方程与两条直线关系",
      "圆的方程与位置关系", "椭圆的性质与离心率", "双曲线与抛物线性质"]),
    ("yingyu", "英语", "选择性必修一", "词汇、语法、阅读、完形、写作、听说、文化",
     ["单元词汇拓展与搭配", "词形变化与派生", "定语从句深化", "名词性从句深化",
      "非谓语动词综合", "时态与语态综合", "长难句拆解与翻译",
      "科普说明文阅读进阶", "议论文写作与读后续写综合"]),
    ("wuli", "物理", "选择性必修一", "力学、热学、电磁学、光学、近代物理、实验",
     ["动量与冲量深化", "动量定理应用", "动量守恒条件与判断", "碰撞问题",
      "简谐运动与图象", "单摆与周期", "受迫振动与共振", "机械波图象与传播",
      "光的干涉衍射与偏振"]),
    ("huaxue", "化学", "选择性必修一", "物质结构、元素周期律、化学反应原理、有机化学、实验",
     ["反应热计算与盖斯定律", "燃烧热与中和热实验", "反应速率影响因素深化",
      "化学平衡状态判定", "平衡常数与转化率", "平衡移动原理应用",
      "弱电解质电离平衡", "水的电离与溶液 pH", "盐类水解与离子浓度"]),
    ("shengwu", "生物", "选择性必修一", "分子与细胞、遗传与进化、稳态与调节、生物与环境",
     ["内环境理化性质与稳态", "神经调节的结构基础", "兴奋的传导与传递",
      "神经系统的分级调节", "人脑的高级功能", "激素调节的发现与特点",
      "甲状腺激素分级调节与反馈", "免疫系统的基本功能", "体液免疫与细胞免疫"]),
    ("lishi", "历史", "选择性必修一", "中国古代史、中国近现代史、世界史、专题史",
     ["中国古代早期国家制度", "君主专制中央集权演变", "中国古代选官制度",
      "中国古代监察与谏议", "中国近现代政治制度探索", "新中国政治制度体系",
      "古希腊罗马政治制度", "近代西方政体类型", "近代西方文官制度"]),
    ("dili", "地理", "选择性必修一", "自然地理、人文地理、区域地理、地理信息技术",
     ["地球自转与地方时", "区时与国际日期变更线", "地球公转与太阳直射点",
      "正午太阳高度计算", "昼夜长短变化规律", "自然地理环境整体性表现",
      "整体性应用案例", "地域分异规律（水平）", "垂直分异与非地带性"]),
    ("zhengzhi", "思想政治", "选择性必修一", "中国特色社会主义、经济、政治、文化、哲学、法律、逻辑与思维",
     ["国家的本质与职能", "国体与政体关系", "民主与专政的辩证关系",
      "君主立宪制与共和制比较", "我国人民民主专政与人大制度", "国际关系与国家利益",
      "时代主题与国际秩序", "经济全球化的表现与影响", "我国高水平对外开放与人类命运共同体"]),
]

UNROUNDED = "未标注"


def md_files(directory):
    if not directory.exists():
        return []
    return sorted(p for p in directory.rglob("*.md") if p.name != "README.md")


def meta_of(path):
    """轻量解析 YAML frontmatter，仅取本首页所需字段。"""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip().strip('"\'')
    return meta


def round_key(r):
    m = re.match(r"^R(\d+)$", str(r))
    return (0, int(m.group(1))) if m else (1, 0)


def group_by_round(paths):
    groups = {}
    for p in paths:
        rnd = meta_of(p).get("round") or UNROUNDED
        groups.setdefault(rnd, []).append(p)
    return {r: groups[r] for r in sorted(groups, key=round_key)}


for code, name, stage, modules, planned in SUBJECTS:
    chapter_files = md_files(ROOT / "subjects" / code)
    total_kp = 0
    chapter_rounds = set()
    if chapter_files:
        by_round = group_by_round(chapter_files)
        chapter_lines = []
        for rnd, files in by_round.items():
            chapter_lines.append("### 轮次 {}".format(rnd))
            groups = {}
            for md in files:
                meta = meta_of(md)
                kp = meta.get("knowledge_points")
                kp = int(kp) if str(kp).isdigit() else 0
                total_kp += kp
                chapter_rounds.add(rnd)
                parts = md.relative_to(ROOT / "subjects" / code).parts
                stage_name = meta.get("stage") or (parts[0] if len(parts) > 1 else stage)
                groups.setdefault(stage_name, []).append((md, kp))
            for stage_name, items in sorted(groups.items()):
                chapter_lines.append("- 学段 **{}**".format(stage_name))
                for md, kp in items:
                    href = md.relative_to(ROOT / "subjects" / code).as_posix()
                    chapter_lines.append("  - [{}]({})（{} 知识点）".format(md.stem, href, kp))
    else:
        chapter_lines = ["- 学段 **{}**（计划章节，待写入）：".format(stage)]
        chapter_lines += ["  - [ ] {}".format(p) for p in planned]

    cheat_dir = ROOT / "cheatsheets" / code
    cheat_files = md_files(cheat_dir)
    cheat_lines = []
    cheat_rounds = set()
    if cheat_files:
        for rnd, files in group_by_round(cheat_files).items():
            cheat_lines.append("### 轮次 {}".format(rnd))
            cheat_rounds.add(rnd)
            for md in files:
                meta = meta_of(md)
                pts = meta.get("points", "—")
                cheat_lines.append("- [{}](../../cheatsheets/{}/{})（{} 要点）".format(
                    md.stem, code, md.name, pts))
    else:
        cheat_lines.append("- [ ] 学科速查表（待写入，见 `cheatsheets/{}/`）".format(code))

    topic_files = md_files(ROOT / "cheatsheets" / "topics")
    topic_lines = []
    topic_rounds = set()
    if topic_files:
        for rnd, files in group_by_round(topic_files).items():
            topic_lines.append("### 轮次 {}".format(rnd))
            topic_rounds.add(rnd)
            for md in files:
                topic_lines.append("- [{}](../../cheatsheets/topics/{})".format(md.stem, md.name))
    else:
        topic_lines.append("- 跨科专题速查表（待写入）")

    all_rounds = chapter_rounds | cheat_rounds | topic_rounds
    rounds_text = "、".join(sorted(all_rounds, key=round_key)) if all_rounds else "暂无"
    # R06：页头补充各轮次章节数，便于三倍数据量下快速核对规模（不截断、不硬编码）
    round_counts = " / ".join(
        "{} {}章".format(r, len(fs)) for r, fs in group_by_round(chapter_files).items()
    ) or "暂无"
    nav_links = " · ".join(
        ("**{}**".format(n) if c == code else "[{}](../{}/README.md)".format(n, c))
        for c, n, _, _, _ in SUBJECTS
    )

    text = """# {name}（{code}）

> 学科首页：章节与速查表按轮次分区展示。由 `tools/gen_subject_readmes.py` 自动生成，`scripts/build.sh` 每次构建前刷新。
> 主要模块：{modules}
> 累计：**{n}** 章 / **{kp}** 知识点 / **{cs}** 张本学科速查表；涉及轮次：{rounds}（各轮次章节：{round_counts}）。

## 一、章节导航（按轮次分区）

{chapter_lines}

> 章节文件统一遵循「定义/原理 + 公式或结论 + 典型例题 + 易错点」四段结构。

## 二、本学科速查表（按轮次分区）

{cheat_lines}

## 三、跨科专题速查表（按轮次分区）

{topic_lines}

## 四、全站导航

- [全站首页](../../README.md) · [全站搜索](../../build/search/index.html) · [速查表索引](../../build/cheatsheets/index.html) · [导航数据](../../data/nav.json) · [全站索引](../../data/index.json)
- 学科首页：{nav_links}
""".format(name=name, code=code, modules=modules,
           n=len(chapter_files), kp=total_kp, cs=len(cheat_files), rounds=rounds_text,
           round_counts=round_counts,
           chapter_lines="\n".join(chapter_lines),
           cheat_lines="\n".join(cheat_lines),
           topic_lines="\n".join(topic_lines),
           nav_links=nav_links)

    path = ROOT / "subjects" / code / "README.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print("写入 {}（{} 章 / {} 知识点 / {} 速查表 / 轮次 {}）".format(
        path.relative_to(ROOT).as_posix(), len(chapter_files), total_kp,
        len(cheat_files), rounds_text))
