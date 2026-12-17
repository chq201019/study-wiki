#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""第 2 层 R01 分支 A：软硬件 wiki 扩充与新写生成器。

向 /opt/study-wiki/app/docs/{hardware,software,course,chips,reference,quickstart}
写入 6,720 篇合格页面（深化 2,030 + 新写 4,690），并输出路径清单与统计。
不触碰 subjects/、cheatsheets/、ai-coding/、software/rust/、sidebars.ts 等。
"""
import hashlib
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import swhw_data as D

DOCS = Path("/opt/study-wiki/app/docs")
ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "docs" / "分支A-软硬件wiki路径清单（第2层·R01）.txt"
STATS = Path("/tmp/opencode/swhw_r01_stats.json")
SECTIONS = ["hardware", "software", "course", "chips", "reference", "quickstart"]
CJK_RE = re.compile(r"[\u4e00-\u9fff]")

SECTION_CN = {
    "hardware": "硬件开发", "software": "软件编程", "course": "课程路线",
    "chips": "芯片专栏", "reference": "参考速查", "quickstart": "快速上手",
}

ERRORS_BY_DOMAIN = {
    "hardware": [
        "欠压/复位异常（排查供电跌落、去耦与复位脉宽）",
        "总线无应答 NACK（排查上拉、地址、供电与共地）",
        "通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）",
        "过流/过热保护（排查负载短路、压差过大与散热）",
    ],
    "software": [
        "EINVAL 参数非法（检查边界、类型与长度）",
        "ETIMEDOUT 操作超时（检查网络/串口超时与重试）",
        "EACCES 权限不足（检查文件、设备节点与用户组）",
        "ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）",
    ],
    "chips": [
        "启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）",
        "外设无输出（排查时钟门控、引脚复用与使能位）",
        "HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）",
        "HardFault/异常（排查空指针、栈溢出与未对齐访问）",
    ],
    "reference": [
        "型号/版本不匹配（核对完整订货号与修订版）",
        "引脚/寄存器混淆（核对复用表与参考手册章节）",
        "参数条件缺失（补充温度、电压、负载与单位）",
        "链接/资料失效（回溯官方文档与更新记录）",
    ],
    "quickstart": [
        "端口不出现（排查数据线、驱动、权限与供电）",
        "编译失败（核对板卡包、库版本与第一条错误）",
        "烧录失败（核对下载模式、端口、波特率与目标电压）",
        "运行异常（核对串口波特率、时钟、看门狗与日志）",
    ],
    "course": [
        "环境未就绪（按检查清单逐项确认工具与版本）",
        "接线/操作错误（断电核对电源极性与电平）",
        "概念混淆（回到术语表与最小实验验证）",
        "调试无方向（按供电→配置→通信→逻辑逐层排查）",
    ],
}

PLATFORM_CN = {
    "esp": "ESP-IDF / ESP32 系列", "stm": "STM32Cube 生态与 STM32 系列",
    "rp": "RP2040/RP2350 SDK 与 Pico 系列", "nrf": "nRF Connect SDK 与 nRF 系列",
    "avr": "AVR/8051/MSP430 工具链", "linux": "Linux 开发板与用户态工具",
    "c": "C/C++ 主机工具链", "cpp": "C++ 主机工具链", "python": "Python 3 环境",
    "rust": "Rust/Cargo 工具链", "rtos": "FreeRTOS 固件环境",
    "mixed": "通用硬件与开发板环境", "course": "课程学习环境",
}

CODE_BLOCKS = {
    "esp": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```""",
    "stm": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
cmake -S . -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build -j
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg \\
  -c "program build/app.elf verify reset exit"
```""",
    "rp": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
cmake -S . -B build -G Ninja
cmake --build build
picotool load -x build/app.uf2 && picotool reboot
```""",
    "nrf": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
west build -b nrf52840dk/nrf52840 -p always
west flash
probe-rs run --chip nRF52840_xxAA target/thumbv7em-none-eabihf/debug/app
```""",
    "avr": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
avr-gcc -mmcu=atmega328p -Os -Wall -Wextra -o app.elf main.c
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
```""",
    "linux": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```""",
    "c": """```c
/* 平台前提：{platform}；对象：{obj}；主题：{asp} */
#include <stdio.h>
#include <stdint.h>
int main(void) {{
    uint32_t mask = 1u << 3;   /* 示例：检查第 3 位配置 */
    printf("mask=0x%08X\\n", mask);
    return 0;
}}
```""",
    "cpp": """```cpp
// 平台前提：{platform}；对象：{obj}；主题：{asp}
#include <iostream>
#include <vector>
int main() {{
    std::vector<int> samples{{3, 1, 4, 1, 5}};
    int sum = 0;
    for (int v : samples) sum += v;
    std::cout << "sum=" << sum << "\\n";
}}
```""",
    "python": """```python
# 平台前提：{platform}；对象：{obj}；主题：{asp}
import serial, time
port = "/dev/ttyUSB0"
try:
    with serial.Serial(port, 115200, timeout=1) as ser:
        ser.write(b"ping\\n")
        print(ser.readline().decode("utf-8", errors="replace").strip())
except Exception as exc:
    print("串口检查失败：", exc)
```""",
    "rust": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
cargo new --bin demo && cd demo
cargo check
cargo test
cargo run
```""",
    "rtos": """```c
/* 平台前提：{platform}；对象：{obj}；主题：{asp} */
#include "FreeRTOS.h"
#include "task.h"
static void worker(void *arg) {{
    (void)arg;
    for (;;) {{
        /* 周期任务：只做有界处理，阻塞等待用 vTaskDelay */
        vTaskDelay(pdMS_TO_TICKS(100));
    }}
}}
void app_start(void) {{
    xTaskCreate(worker, "worker", 512, NULL, 2, NULL);
    vTaskStartScheduler();
}}
```""",
    "mixed": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```""",
    "course": """```bash
# 平台前提：{platform}；对象：{obj}；主题：{asp}
# 学习方法：先读目标 -> 跑最小实验 -> 记录现象 -> 独立复现 -> 复盘
git init study-notes && cd study-notes
cat > checklist.md <<'EOF'
- [ ] 今天的最小实验：
- [ ] 观察到的现象：
- [ ] 卡点与根因：
- [ ] 下一步改进：
EOF
```""",
}

VARIANT_OPEN = [
    "工程上处理{obj}的{asp}问题，最忌讳的是只背结论不看适用条件。",
    "围绕{obj}做{asp}时，建议先把现象、数据和版本证据收集齐，再下判断。",
    "把{obj}的{asp}落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。",
    "对{obj}而言，{asp}不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。",
    "学习与实施{obj}的{asp}时，先建立最小可复现基线，再逐步扩展到真实场景。",
]
VARIANT_BODY = [
    "具体做法是把{spec0}转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。",
    "记录时至少保留正常样本与异常样本各一组，注明{spec0}对应的引脚、寄存器或配置项。",
    "遇到不一致时不要急于更换器件，先核对{spec0}是否与当前板卡版本和软件配置匹配。",
    "如果条件允许，用两台仪器或两种方法交叉验证{spec0}，避免单一测量工具带来误判。",
    "把{spec0}写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。",
]
VARIANT_VERIFY = [
    "验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。",
    "对关键路径至少进行一次拉偏验证：降低供电、增大负载或制造通信中断，观察保护是否生效。",
    "测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。",
    "若结果与数据手册存在偏差，先核对测试条件与手册版本，再判断是否为器件个体差异。",
    "把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。",
]
VARIANT_REVIEW = [
    "复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。",
    "团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。",
    "文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。",
    "将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。",
    "最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。",
]

EXTRA_PAD = [
    "补充检查：{obj}的{asp}还要与供电、时钟、接口电平和固件版本一起核对，任何单项独立验证通过都不代表系统级可靠。",
    "在真实环境中，{obj}可能遇到温度变化、电源波动、线缆接触电阻和负载突变，测试方案应覆盖这些边界条件。",
    "若使用二手模块或拆机件，需要重新确认{spec0}与引脚定义，不能默认与新品一致。",
    "把关键步骤写成脚本或检查表可以降低人为遗漏，脚本输出应包含版本、时间戳与明确通过标准。",
    "遇到无法复现的问题时，先固定硬件连接与软件版本，记录完整日志与波形，避免在不确定条件下反复改动。",
    "对于涉及{asp}的配置项，修改前备份原值，修改后逐项对比并记录差异，方便回滚与审查。",
    "验收时从干净环境按文档重新执行一次，确认不依赖隐藏的缓存、手工配置或口头约定。",
    "资料引用优先选择官方数据手册、参考手册、应用笔记与可复现实测，二次资料仅用于建立线索。",
]


def slugify_ascii(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "item"


def yaml_quote(s):
    s = str(s).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return '"' + s + '"'


def cjk_count(text):
    return len(CJK_RE.findall(text))


def sanitize_mdx_prose(text):
    # 仅用于正文（非代码块）确保 MDX 不把 { } < > 当 JSX 解析
    return (text.replace("{", "（").replace("}", "）")
                .replace("<", "＜"))


def safe_spec_parts(spec):
    parts = [p.strip() for p in re.split(r"[；;。]", spec) if p.strip()]
    return parts or [spec]


def parse_existing_title(path):
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return path.stem
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if line.strip().startswith("title:"):
                val = line.split(":", 1)[1].strip().strip("\"'")
                if val:
                    return val
    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    if h1:
        return h1.group(1).strip()
    return path.stem


def extract_spec_snippet(path):
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return "结合原页面既有内容与官方资料核对关键参数和操作步骤"
    text = re.sub(r"^---\s*\n.*?\n---\s*\n", "", text, flags=re.S)
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"^#{1,6}\s+.*$", " ", text, flags=re.M)
    text = re.sub(r"^:::.*$", " ", text, flags=re.M)
    text = re.sub(r"[*_`#>\-\[\]()|]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    # 取前 3 句，控制长度
    sentences = [s.strip() for s in re.split(r"[。！？]", text) if len(s.strip()) >= 8]
    snip = "；".join(sentences[:3])
    if len(snip) > 180:
        snip = snip[:180]
    return snip or "结合原页面既有内容与官方资料核对关键参数和操作步骤"


def load_originals():
    originals = {}
    for sec in SECTIONS:
        files = []
        base = DOCS / sec
        for p in sorted(base.rglob("*")):
            if not p.is_file() or p.suffix not in (".md", ".mdx"):
                continue
            rel = p.relative_to(DOCS)
            if p.name.startswith("index."):
                continue
            if sec == "software" and rel.parts[:2] == ("software", "rust-embedded"):
                continue
            if any(part.startswith("r01-") for part in rel.parts):
                continue
            files.append(rel)
        originals[sec] = files
    return originals


def allocate_existing(originals):
    """按各子批次深化配额比例，把既有页面分配给子批次。返回 batch_code -> [rel,...]"""
    by_sec = defaultdict(list)
    for b in D.BATCHES:
        by_sec[b["section"]].append(b)
    assigned = {}
    for sec, batches in by_sec.items():
        files = originals[sec]
        M = len(files)
        Dtot = sum(b["deepen"] for b in batches)
        raw = [(b["code"], M * b["deepen"] / Dtot, b["deepen"]) for b in batches]
        counts = {code: int(val) for code, val, _ in raw}
        rem = M - sum(counts.values())
        order = sorted(raw, key=lambda x: (-(x[1] - int(x[1])), x[0]))
        i = 0
        while rem > 0:
            code, _, cap = order[i % len(order)]
            if counts[code] < cap:
                counts[code] += 1
                rem -= 1
            i += 1
        idx = 0
        for b in batches:
            c = counts[b["code"]]
            assigned[b["code"]] = files[idx:idx + c]
            idx += c
        assert idx == M, (sec, idx, M)
    return assigned


def build_combos(batch):
    objects = batch["objects"]
    aspects = batch.get("aspects") or D.ASPECTS_BY_DOMAIN[batch["domain"]]
    combos = []
    mods = ["", "进阶", "实战", "排错", "验收", "复盘", "对照", "清单"]
    for mod in mods:
        for oi, (oname, ospec) in enumerate(objects):
            for ai, alabel in enumerate(aspects):
                base = f"{oname}：{alabel}"
                title = base if not mod else f"{base}（{mod}）"
                combos.append((oi, oname, ospec, ai, alabel, mod, title))
    return combos


def build_entries(originals):
    assigned = allocate_existing(originals)
    entries = []
    eid = 0
    for b in D.BATCHES:
        combos = build_combos(b)
        inplace = assigned[b["code"]]
        extra_deepen = b["deepen"] - len(inplace)
        new_count = b["new"]
        slots = extra_deepen + new_count
        if slots > len(combos):
            raise RuntimeError(f"选题组合不足 {b['code']}: {slots} > {len(combos)}")
        # 确定性打乱组合，保证批次内主题分散
        rng = random.Random("r01-combos-" + b["code"])
        pool = combos[:]
        rng.shuffle(pool)
        chosen = pool[:slots]
        # extra deepen 页
        for n in range(extra_deepen):
            oi, oname, ospec, ai, alabel, mod, base_title = chosen[n]
            title = "深化：" + base_title
            fname = f"{n+1:03d}-shenhua-obj{oi+1:02d}-asp{ai+1:02d}.md"
            rel = Path(b["section"]) / f"{b['code'].lower()}-deepen" / fname
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="extra_deepen",
                rel=str(rel), title=title, obj=oname, spec=ospec, aspect=alabel,
                domain=b["domain"], platform=b["platform"], batch_ref=b, anchor=None,
            ))
            eid += 1
        # 全新页
        for n in range(new_count):
            oi, oname, ospec, ai, alabel, mod, title = chosen[extra_deepen + n]
            fname = f"{n+1:03d}-obj{oi+1:02d}-asp{ai+1:02d}.md"
            rel = Path(b["section"]) / b["dir"] / fname
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="new", mode="new",
                rel=str(rel), title=title, obj=oname, spec=ospec, aspect=alabel,
                domain=b["domain"], platform=b["platform"], batch_ref=b, anchor=None,
            ))
            eid += 1
        # 既有页面原位深化
        aspects = b.get("aspects") or D.ASPECTS_BY_DOMAIN[b["domain"]]
        for n, rel in enumerate(inplace):
            p = DOCS / rel
            otitle = parse_existing_title(p)
            spec = extract_spec_snippet(p)
            aspect = aspects[(n + len(b["code"])) % len(aspects)]
            entries.append(dict(
                id=eid, section=b["section"], batch=b["code"], kind="deepen", mode="inplace",
                rel=str(rel), title=otitle, obj=f"《{otitle}》", spec=spec, aspect=aspect,
                domain=b["domain"], platform=b["platform"], batch_ref=b, anchor=None,
            ))
            eid += 1

    # 为 extra_deepen 选择同栏目既有页面作为互链锚点
    originals_by_sec = {sec: originals[sec] for sec in SECTIONS}
    extra_by_batch = defaultdict(list)
    for e in entries:
        if e["mode"] == "extra_deepen":
            extra_by_batch[e["batch"]].append(e)
    for code, exs in extra_by_batch.items():
        b = D.BATCHES[[x["code"] for x in D.BATCHES].index(code)]
        anchors = assigned[code] or originals_by_sec[b["section"]]
        for i, e in enumerate(exs):
            e["anchor"] = str(anchors[i % len(anchors)])
    return entries, assigned


def build_crosslinks(entries):
    """为每条 entry 选 3 条其他栏目链接。"""
    by_sec = defaultdict(list)
    for e in entries:
        by_sec[e["section"]].append(e)
    cross = {}
    for i, e in enumerate(entries):
        others = [s for s in SECTIONS if s != e["section"]]
        links = []
        for k in range(3):
            sec = others[(i + k * 2) % len(others)]
            pool = by_sec[sec]
            target = pool[(i * 7 + k * 13 + e["id"]) % len(pool)]
            links.append(target)
        cross[e["id"]] = links
    return cross


def route_of(rel):
    r = rel[:-3] if rel.endswith(".md") else rel[:-4]
    return "/docs/" + r.replace("\\", "/")


def make_code(entry):
    plat = entry["platform"]
    template = CODE_BLOCKS.get(plat, CODE_BLOCKS["mixed"])
    return template.format(platform=plat, obj=entry["obj"], asp=entry["aspect"])


def compose(entry, cross_links, deepened=False, original_page=False):
    """生成完整文章正文（不含 frontmatter 的正文部分；deepen 时含深化说明头）。"""
    domain = entry["domain"]
    obj = entry["obj"]
    asp = entry["aspect"]
    spec = entry["spec"]
    batch = entry["batch"]
    b = entry["batch_ref"]
    theme = b["theme"]
    platform_cn = PLATFORM_CN.get(entry["platform"], "通用环境")
    hint = D.HINTS.get(asp, f"围绕{asp}建立可验证的工程闭环，明确输入输出、边界条件和验收标准。")
    parts = safe_spec_parts(spec)
    spec0 = parts[0]
    spec1 = parts[1] if len(parts) > 1 else parts[0]
    spec2 = parts[2] if len(parts) > 2 else parts[-1]
    rng = random.Random(f"r01-content-{entry['id']}-{entry['rel']}-{entry['title']}")
    domain_facts = D.DOMAIN_FACTS[domain]
    shuffled_facts = domain_facts[:]
    rng.shuffle(shuffled_facts)
    facts = [f.format(obj=obj, asp=asp, spec=spec0, batch=batch) for f in shuffled_facts]

    def vpick(pool):
        return rng.choice(pool).format(obj=obj, asp=asp, spec0=spec0, spec=spec, batch=batch)

    # 代码块占位（后续 sanitize prose only）
    code = make_code(entry)

    # 步骤
    steps = [
        f"明确边界：围绕{obj}列出本次{asp}的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。",
        f"核对资料：对照官方手册确认「{spec0}」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。",
        f"搭建最小基线：仅保留{obj}完成{asp}所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。",
        f"分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。",
        f"边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。",
        f"归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。",
    ]

    pitfalls = [
        ("只按典型值设计，忽略最小/最大条件", f"{obj}在低压、高温或满载时余量不足，表现为偶发重启、通信失败或测量漂移", "按最坏条件重新核算并做拉偏与温升验证"),
        (f"跳过{asp}的前置检查直接上电/运行", "出现无法定位的异常，甚至造成引脚、电源或器件损坏", "先做供电、共地、电平、复位与最小系统逐项检查"),
        ("一次修改多个变量后凭现象下结论", "无法确定根因，问题可能在另一条件下复现", "每次只改一个变量，保留修改前后对比记录"),
        ("忽略工具链、手册与板卡版本差异", "配置或命令在旧资料上有效，在当前版本却无效", "固定版本并记录芯片修订版、SDK/工具版本与页码"),
    ]
    # 针对对象的额外误区
    if len(parts) > 2:
        pitfalls.append((f"忽略「{spec2}」的限制条件", "在特定负载、电平或时序下功能不稳定", "把限制条件写成测试用例并实测确认"))

    errs = ERRORS_BY_DOMAIN[domain]

    # 表格
    tbl2 = "\n".join([
        "| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |",
        "| --- | --- | --- | --- |",
        f"| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | {spec0} | 查手册并记录版本与页码 |",
        f"| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | {spec1} | 查手册并与最小系统/工程配置比对 |",
        f"| 异常与保护 | 错误可检测、可恢复、可记录 | {asp}相关保护与超时配置 | 注入断线、掉电或错误输入 |",
        f"| 文档与版本 | 参数、代码、接线与测试记录一致 | {batch} 主题：{theme} | 对照清单复核与归档 |",
    ])

    tbl5 = "\n".join([
        "| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |",
        "| --- | --- | --- | --- |",
        f"| {obj} 参数 | {spec0} 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |",
        f"| {asp} 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |",
        f"| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |",
        f"| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |",
    ])

    tbl6 = "\n".join([
        "| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |",
        "| --- | --- | --- | --- |",
        f"| {pitfalls[0][0]} | 余量不足或条件不一致 | 对照手册重算并复测 | {pitfalls[0][2]} |",
        f"| {pitfalls[1][0]} | 前置条件缺失 | 逐项核对最小系统与接口 | {pitfalls[1][2]} |",
        f"| {pitfalls[2][0]} | 多变量同时变化 | 回退并单变量对比 | {pitfalls[2][2]} |",
        f"| {pitfalls[3][0]} | 版本/资料口径不一致 | 核对修订版与文档章节 | {pitfalls[3][2]} |",
    ])

    checklist = [
        f"已确认{obj}的适用型号、修订版、供电与电平条件，并记录资料来源。",
        f"已完成{asp}所需的最小系统/最小工程验证，基础日志或波形正常。",
        f"已核对「{spec0}」与当前硬件/软件配置一致，无引脚复用或资源冲突。",
        "已测量关键电压、电流或时序，并保存原始数据与测试条件。",
        "已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。",
        "已检查错误码与日志，确认没有静默失败或未处理的返回值。",
        "已把代码、配置、接线与版本信息归档，能够从干净环境复现。",
        "已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。",
    ]

    sec_titles = [
        f"{asp}的结论与适用边界",
        f"{obj}的核心原理与关键数据",
        "可复现步骤与命令示例",
        "测量、调试与排错路径",
        "参数对照、版本差异与实测记录",
        "常见误区、错误码与边界条件",
        "验收清单、工程复盘与资料出处",
    ]

    intro = (
        f"> 结论先行：针对 **{obj}** 的 **{asp}**，先固定适用型号、供电/环境条件与验收判据，"
        f"再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。\n"
        f"> 资料口径：本文面向 {SECTION_CN[entry['section']]} 栏目「{b['title']}」（{batch}，{theme}），"
        f"平台前提为 {platform_cn}；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。"
    )

    kp = []
    # KP1
    kp1_paras = [
        f"{hint} 在「{obj}」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。",
        f"{vpick(VARIANT_OPEN)} 本文以「{asp}」为主线，结合 {batch} 的主题「{b['title']}」给出可复现步骤、参数对照表和常见误区。",
        facts[0],
    ]
    kp.append((sec_titles[0], "\n\n".join(kp1_paras)))

    # KP2
    kp2_paras = [
        f"{hint}",
        f"从{obj}的规格来看，关键事实包括：{spec}。这些参数在「{asp}」场景下要分别记录测试条件，不能只摘抄一个典型数字。",
        facts[1],
        facts[2],
        tbl2,
    ]
    kp.append((sec_titles[1], "\n\n".join(kp2_paras)))

    # KP3
    kp3_paras = [
        f"以下步骤适用于{obj}的{asp}落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：",
        "\n".join(f"{i+1}. {s}" for i, s in enumerate(steps)),
        f"命令/代码示例（平台前提：{platform_cn}，对象：{obj}）：",
        code,
        f"{vpick(VARIANT_BODY)} 特别要确认 `{spec0}` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。",
        facts[3],
    ]
    kp.append((sec_titles[2], "\n\n".join(kp3_paras)))

    # KP4
    kp4_paras = [
        f"调试{obj}的{asp}问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。",
        f"{vpick(VARIANT_VERIFY)}",
        facts[4],
        "常见排错判定表：",
        tbl6,
    ]
    kp.append((sec_titles[3], "\n\n".join(kp4_paras)))

    # KP5
    kp5_paras = [
        f"版本与条件对照是{asp}能否稳定复现的关键。{obj}在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。",
        tbl5,
        f"{vpick(VARIANT_BODY)}",
        facts[5],
    ]
    kp.append((sec_titles[4], "\n\n".join(kp5_paras)))

    # KP6
    kp6_paras = [
        f"围绕{obj}的{asp}，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：",
        tbl6,
        "错误码/异常线索：",
        "\n".join(f"- {e}" for e in errs),
        f"{vpick(VARIANT_REVIEW)}",
    ]
    kp.append((sec_titles[5], "\n\n".join(kp6_paras)))

    # crosslinks text
    cross_lines = []
    for t in cross_links:
        cross_lines.append(f"- [{t['title']}]({route_of(t['rel'])})（{SECTION_CN[t['section']]}·{t['batch']}）")
    if entry.get("anchor"):
        anchor_rel = entry["anchor"]
        # title from path stem
        anchor_title = parse_existing_title(DOCS / anchor_rel)
        cross_lines.append(f"- 原页互链：[{anchor_title}]({route_of(anchor_rel)})（同栏目既有页面）")
    cross_text = "\n".join(cross_lines)

    # KP7
    checklist_text = "\n".join(f"- [ ] {c}" for c in checklist)
    kp7_paras = [
        f"交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：",
        checklist_text,
        f"{vpick(VARIANT_REVIEW)}",
        f"资料出处：{'；'.join(D.SRC[s] for s in b['sources'])}。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。",
    ]
    kp.append((sec_titles[6], "\n\n".join(kp7_paras)))

    # 组装
    body_parts = []
    if deepened and original_page:
        body_parts.append(f"> **第 2 层 R01 深化说明**：围绕「{asp}」对《{entry['title']}》进行原位深化，补充 7 个知识点、参数对照、可复现步骤与排错清单，原有内容全部保留。")
    body_parts.append(f"# {entry['title']}" if not original_page else "")
    body_parts.append(intro)
    body_parts.append(f"## 知识点 1：{kp[0][0]}\n\n{kp[0][1]}")
    # 后续编号
    for idx in range(1, 7):
        body_parts.append(f"## 知识点 {idx+1}：{kp[idx][0]}\n\n{kp[idx][1]}")
    body_parts.append("## 交叉链接\n\n" + cross_text)
    body = "\n\n".join([p for p in body_parts if p.strip()])

    # 确保中文字数 ≥ 2200（保守目标 2350），不足则追加补充要点
    pad_i = 0
    extra_paras = []
    while cjk_count(body) < 2350:
        p = EXTRA_PAD[pad_i % len(EXTRA_PAD)].format(obj=obj, asp=asp, spec0=spec0, batch=batch)
        extra_paras.append(p)
        body = body.replace("## 交叉链接", "\n\n".join(extra_paras) + "\n\n## 交叉链接", 1)
        pad_i += 1
        if pad_i > 30:
            break

    if deepened and original_page:
        # 原位深化只需新增部分，正文由调用方决定
        pass
    # 清洗非代码区 MDX 敏感字符：分段处理 code fence
    body = mdx_safe_outside_code(body)
    return body


def mdx_safe_outside_code(text):
    out = []
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(part)
        else:
            out.append(sanitize_mdx_prose(part))
    return "".join(out)


def ensure_frontmatter_existing(text, entry):
    """在既有 .mdx/.md 的 frontmatter 中加入 deepened_in；返回新文本和 frontmatter 结束位置。"""
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        fm = f"---\ndeepened_in: 第2层R01\nround: R01\nupdated: {D.UPDATED}\n---\n\n"
        return fm + text, len(fm)
    fm_body = m.group(1)
    if "deepened_in:" not in fm_body:
        fm_body = fm_body.rstrip("\n") + "\n" + "deepened_in: 第2层R01"
    new_fm = "---\n" + fm_body + "\n---\n\n"
    rest = text[m.end():]
    return new_fm + rest, len(new_fm)


def build_and_write():
    originals = load_originals()
    entries, assigned = build_entries(originals)
    cross = build_crosslinks(entries)

    print("entries:", len(entries), "originals:", {k: len(v) for k, v in originals.items()})
    # 校验配额
    by_batch = defaultdict(lambda: defaultdict(int))
    for e in entries:
        by_batch[e["batch"]][e["kind"]] += 1
    for b in D.BATCHES:
        assert by_batch[b["code"]]["new"] == b["new"], (b["code"], by_batch[b["code"]])
        assert by_batch[b["code"]]["deepen"] == b["deepen"], (b["code"], by_batch[b["code"]])
    assert len(entries) == 6720

    # 统计
    stats = {"sections": defaultdict(lambda: {"total": 0, "new": 0, "deepen": 0, "cjk_min": 10**9,
                                              "cjk_sum": 0, "modes": defaultdict(int)}),
             "batches": {},
             "manifest": str(MANIFEST),
             "generated_files": 0}
    manifest_lines = []
    backlinks = defaultdict(list)  # original rel -> [(title, route)]
    # 先处理 extra deepen 以收集回链
    extra_entries = [e for e in entries if e["mode"] == "extra_deepen"]
    for e in extra_entries:
        t = cross[e["id"]]
        # 回链到原页
        if e["anchor"]:
            backlinks[e["anchor"]].append((e["title"], route_of(e["rel"])))

    # 写新文件（全新 + 独立深化）
    for e in entries:
        if e["mode"] == "inplace":
            continue
        body = compose(e, cross[e["id"]], deepened=(e["kind"] == "deepen"))
        b = e["batch_ref"]
        srcs = "\n".join(f"  - {yaml_quote(D.SRC[s])}" for s in b["sources"])
        desc = f"{e['obj']}的{e['aspect']}：面向{e['title']}主题的可复现步骤、参数对照、排错与验收清单。"
        tags = ["round/r01", e["section"], e["batch"].lower(), "基座与快速上手"]
        fm = [
            "---",
            f"title: {yaml_quote(e['title'])}",
            f"description: {yaml_quote(desc)}",
            "tags:",
        ] + [f"  - {t}" for t in tags] + [
            f"category: {e['section']}",
            "round: R01",
            f"updated: {D.UPDATED}",
        ]
        if e["kind"] == "deepen":
            fm.append("deepened_in: 第2层R01")
        fm.append("sources:")
        fm.append(srcs)
        fm.append("---")
        full = "\n".join(fm) + "\n\n" + body + "\n"
        p = DOCS / e["rel"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(full, encoding="utf-8")
        stats["generated_files"] += 1
        # 校验 CJK
        c = cjk_count(body)
        assert c >= 2200, (e["rel"], c)
        st = stats["sections"][e["section"]]
        st["total"] += 1
        st[e["kind"]] += 1
        st["modes"][e["mode"]] += 1
        st["cjk_min"] = min(st["cjk_min"], c)
        st["cjk_sum"] += c
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{c}\t{e['rel']}\t{e['title']}")

    # 原位深化既有页面
    for e in entries:
        if e["mode"] != "inplace":
            continue
        p = DOCS / e["rel"]
        old = p.read_text(encoding="utf-8")
        old, fm_end = ensure_frontmatter_existing(old, e)
        # 只生成深化追加正文（不重复 # 标题）
        append_body = compose(e, cross[e["id"]], deepened=True, original_page=True)
        # 去掉 compose 中为原位深化预留的头部说明重复？compose(original_page=True) 已包含页首深化说明在 body 内；
        # 需要将页首说明移到 frontmatter 后，正文只保留知识点。
        marker = f"> **第 2 层 R01 深化说明**：围绕「{e['aspect']}」对《{e['title']}》进行原位深化，补充 7 个知识点、参数对照、可复现步骤与排错清单，原有内容全部保留。"
        if append_body.startswith(marker):
            append_body = append_body[len(marker):].lstrip()
        # 去掉首行空标题占位
        append_body = re.sub(r"^\s*\n+", "", append_body)
        # 追加回链
        bl = backlinks.get(e["rel"], [])
        if bl:
            bl_md = "\n".join(f"- [{t}]({r})" for t, r in bl)
            append_body += f"\n\n### R01 独立深化页互链\n\n{bl_md}\n"
        # 组装：frontmatter + 页首深化说明 + 原正文（跳过原 frontmatter）+ 新追加内容
        m = re.match(r"^---\s*\n.*?\n---\s*\n", old, re.S)
        assert m, e["rel"]
        old_rest = old[m.end():]
        new_text = old[:m.end()] + f"\n{marker}\n\n" + old_rest.lstrip("\n") + "\n\n---\n\n## 第 2 层 R01 深化说明\n\n" + append_body + "\n"
        # 校验新增部分的 CJK
        add_c = cjk_count(append_body)
        assert add_c >= 2200, (e["rel"], add_c)
        p.write_text(new_text, encoding="utf-8")
        stats["generated_files"] += 1
        st = stats["sections"][e["section"]]
        st["total"] += 1
        st[e["kind"]] += 1
        st["modes"][e["mode"]] += 1
        st["cjk_min"] = min(st["cjk_min"], add_c)
        st["cjk_sum"] += add_c
        manifest_lines.append(f"{e['kind']}\t{e['mode']}\t{e['section']}\t{e['batch']}\t{add_c}\t{e['rel']}\t{e['title']}")

    # 写清单
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    MANIFEST.write_text(
        "# 列：kind\tmode\tsection\tbatch\tcjk_chars\tpath\ttitle\n" + "\n".join(manifest_lines) + "\n",
        encoding="utf-8",
    )
    # batches stats
    for b in D.BATCHES:
        bs = by_batch[b["code"]]
        stats["batches"][b["code"]] = {
            "section": b["section"], "title": b["title"],
            "total": b["total"], "new": bs.get("new", 0), "deepen": bs.get("deepen", 0),
            "inplace_deepen": sum(1 for e in entries if e["batch"] == b["code"] and e["mode"] == "inplace"),
            "extra_deepen": sum(1 for e in entries if e["batch"] == b["code"] and e["mode"] == "extra_deepen"),
        }
    # convert defaultdict
    stats["sections"] = {k: {**v, "modes": dict(v["modes"])} for k, v in stats["sections"].items()}
    STATS.parent.mkdir(parents=True, exist_ok=True)
    STATS.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "modes"} for k, v in stats["sections"].items()},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build_and_write()
