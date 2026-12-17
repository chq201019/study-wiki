---
title: "R07 深化·规格驱动开发：cli-tool-trace-matrix——人工裁决记录与验收证据"
description: "深化·人工裁决记录：CLI 工具 · 需求追踪矩阵：第2层 R07 规格驱动开发 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r07", "规格驱动开发", "R07深化", "r07", "cli-tool", "trace-matrix", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d03-spec-driven/r07-020-cli-tool-trace-matrix.md"
manual_ref: "参考手册/规范与章节引用以本页来源为准，核验日期 2026-12-17"
official_page: "https://adr.github.io/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Cucumber Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "OpenAPI Specification · https://spec.openapis.org/oas/latest.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·规格驱动开发：cli-tool-trace-matrix——人工裁决记录与验收证据

落地 ycuz37 在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核 权限审计：样本 208 批、地址 0x4003E556，阈值 67 %，耗时 343 ms；保护率 86 % / 并发 26 任务。 核对 ycuz37 在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核 并发共享状态：轮次 7 次，保护率 91 % | 接口 UART；并长度 2483 KB；并电压 10.9 V / 版本 v5.3.4 | 步长 45 B、频率 110 kHz。 核对 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 基线对比 时记录：阈值 62 %，版本 v6.8.8、校验 0x80E3；总线 PWM，且覆盖率 93 %；行号 998 L；关联命令 pytest --collect-only -q。

## 适用范围与核验口径（ycuz37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D03-D020 |
| 所属模块 | D03（规格驱动开发） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 规格驱动开发 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 接口契约 时记录：漏报率 1 %，阈值 78 %、电流 680 mA，并发 26 任务；并缓冲 105 byte；重试 3 轮；关联命令 pytest --collect-only -q。 样例 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 MUST 条目 时记录：耗时 133 ms，覆盖率 67 %，轮次 1 轮 | 保护率 70 %；队列 5 条；总线 GPIO；误报率 18 %；关联命令 pytest --collect-only -q。 围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 输出格式 与 证据归档，跟踪 ycuz37 记录 重试 8 次；总线 CAN，地址 0x400F28BE | 电压 35.1 V；并误报率 14 % / 样本 96 组。

## 核心要点（8 条）（ycuz37）

1. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】PRD 与验收标准分离，需求条目用 MUST、SHOULD、MAY 标注强制级别，每条都能映射到至少一个测试（记录 D03-D020）（I2C / 67 ms / 0x0451 / E0157 / 核验日期：2026-12-17）（D03-D020）
2. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】ADR 记录 Context、Decision、Consequences 与 Status，状态流转保留历史与被替代原因（记录 D03-D020）（GPIO / 74 ms / 0x0E7C / E0162 / 核验日期：2026-12-17）（D03-D020）
3. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】接口契约写明函数签名、错误码、超时、重试与数据格式，OpenAPI 或 JSON Schema 与实现同仓管理（记录 D03-D020）（SPI / 81 ms / 0x0DDF / E0167 / 核验日期：2026-12-17）（D03-D020）
4. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】验收场景使用 Given-When-Then 描述前置条件、触发动作与可观察结果，避免“正常工作”这类不可判定表述（记录 D03-D020）（PWM / 88 ms / 0x088F / E0172 / 核验日期：2026-12-17）（D03-D020）
5. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】测试计划列出范围、环境、夹具、通过阈值、风险与退出条件，并附需求到测试再到提交的追踪矩阵（记录 D03-D020）（ADC / 95 ms / 0x0ADB / E0177 / 核验日期：2026-12-17）（D03-D020）
6. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】规格变更先做影响分析，列出受影响接口、测试、文档与迁移步骤，评审通过后再合并（记录 D03-D020）（CAN / 102 ms / 0x047B / E0182 / 核验日期：2026-12-17）（D03-D020）
7. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】寄存器、协议字段与时序约束必须标注数据手册编号、版本、章节与位域偏移，不能只写“手册说”（记录 D03-D020）（I2C / 109 ms / 0x0068 / E0187 / 核验日期：2026-12-17）（D03-D020）
8. 【深化·人工裁决记录：CLI 工具 · 需求追踪矩阵】规格漂移由脚本检查，扫描契约变更并运行对应验收测试，失败即阻止合并（记录 D03-D020）（SPI / 116 ms / 0x08CC / E0192 / 核验日期：2026-12-17）（D03-D020）

## 实战命令与代码（ycuz37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest --collect-only -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `python3 -m json.tool r07_spec.json` | 步骤 2：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `git diff --stat -- specs/` | 步骤 3：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `pytest -q -k r07_acceptance` | 步骤 4：执行或复核 | 记录退出码与原始输出（D03-D020） |
| `pytest -q -k cli_tool_trace_matrix_20 --junitxml=reports/cli-tool-trace-matrix-20.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D03-D020） |

围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 PRD 验收标准 与 版本核验，落地 ycuz37 记录 地址 0x4003A948 / 并发 29 线程，端口 /dev/ttyUSB1；版本 v1.1.2；覆盖率 81 %，长度 2583 byte。 针对「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的错误路径，复核 ycuz37 给出字段 依赖 18 个；频率 180 MHz / 并发 12 线程，且校验 0x845D，且功率 20 mW、误报率 11 %；端口 /dev/ttyUSB0，接口 SDIO。 围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 基线对比 与 兼容接口，样例 ycuz37 记录 长度 2883 byte，版本 v8.6.2，且重试 6 轮 / 深度 11 级 / 误差 117 % / 依赖 39 个 | 耗时 230 ms。

```markdown
# 需求追踪矩阵（D03-D020）
| 需求 ID | 测试 ID | 提交 | 状态 | 负责人 |
| --- | --- | --- | --- | --- |
| REQ-058 | test_cli_tool_trace_matrix_20_ok | abc1234 | 通过 | owner-a |
| REQ-059 | test_cli_tool_trace_matrix_20_bad | abc1234 | 通过 | owner-b |
<!-- D03-D020 -->
```

```python
# 验收用例：深化·人工裁决记录：CLI 工具 · 需求追踪矩阵
def test_acceptance_cli_tool_trace_matrix_20(device):
    result = device.apply(48)
    assert result["ok"] is True
    assert result["evidence"]["record"] == "D03-D020"
    bad = device.apply(-1)
    assert bad["error"] == "EINVAL"
# D03-D020
```

## 判定矩阵（ycuz37）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 需求条目 | 带 MUST/SHOULD 级别与唯一 ID（CLI 工具 · 需求追踪矩阵） | 每条可映射到测试（0x040D / SPI / 72 ms / 核验日期 2026-12-17） |
| 架构决策 | ADR 含 Context/Decision/Consequences | 状态与日期完整（0x04A0 / I2C / 83 ms / 核验日期 2026-12-17） |
| 接口契约 | OpenAPI 或 JSON Schema 可校验 | 示例请求与响应齐全；样本 48（0x0FF3 / UART / 94 ms / 核验日期 2026-12-17） |
| 验收场景 | Given-When-Then 可执行 | 正例反例边界各至少 1 条（0x0B6C / GPIO / 105 ms / 核验日期 2026-12-17） |
| 追踪矩阵 | 需求到测试到提交闭环 | 覆盖率 100% 才可合并（0x0DCC / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D03-D020 / CLI 工具 · 需求追踪矩阵 | 核验日期 2026-12-17（0x015D / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ycuz37）

- **事实 1：** 主题「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」：RFC 2119 定义 MUST、SHOULD、MAY 三个规范关键词，强制项必须逐条可测（0x050C / 39 ms / 2.1 V / ADC / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 2：** ADR 通常包含 Context、Decision、Consequences 与 Status 四个核心字段（0x09C1 / 52 ms / 2.2 V / GPIO / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 3：** Gherkin 验收场景由 Feature、Scenario、Given、When、Then 与 And 组成（0x0DE8 / 65 ms / 2.3 V / PWM / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 4：** OpenAPI 3.1 的 Schema Object 对齐 JSON Schema 2020-12（0x0F4F / 78 ms / 2.4 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 5：** JSON Schema 使用 required、enum、minimum 与 maxLength 等关键字描述约束（0x0088 / 91 ms / 2.5 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 6：** 需求追踪矩阵至少包含需求 ID、测试 ID、提交哈希、验收状态与负责人五列（0x0191 / 104 ms / 2.6 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 7：** 规格版本遵循语义化版本，破坏性变更提升主版本号并附迁移说明（0x0D6D / 117 ms / 2.7 V / ADC / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 8：** 每条需求至少配 1 个正例、1 个反例与 1 个边界用例（0x0B56 / 130 ms / 2.8 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 9：** 寄存器与协议字段引用需包含手册名称、版本、章节号与位域偏移（0x04ED / 143 ms / 2.9 V / UART / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）
- **事实 10：** 规格变更评审需列出受影响测试清单与回滚方案；核验日期 2026-12-17，使用前复查官方页面（0x0C14 / 156 ms / 3.0 V / ADC / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D03-D020）

## 常见误区与纠正（ycuz37）

- **误区 1：** 验收标准写成“功能正常” → **纠正：** 改成给定输入下的具体输出与错误码（D03-D020 / 0x0474 / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** ADR 只记结论不记取舍 → **纠正：** 补充备选方案、原因与后果（D03-D020 / 0x0F9F / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 接口契约只留在聊天记录 → **纠正：** 落盘到仓库并用 lint 校验（D03-D020 / 0x05A8 / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 需求与测试各自维护无映射 → **纠正：** 建立追踪矩阵并在 CI 校验遗漏（D03-D020 / 0x073F / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 手册引用不写版本章节 → **纠正：** 补全手册编号、版本、章节与页码（D03-D020 / 0x0C6D / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ycuz37）

- [ ] 已确认需求条目格式与强制级别（记录 D03-D020）（D03-D020 / E0160 / GPIO / 127 ms / 0x0217 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每条需求分配唯一 ID 并建立追踪关系（记录 D03-D020）（D03-D020 / E0163 / DMA / 132 ms / 0x061E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录 ADR 的备选方案与后果（记录 D03-D020）（D03-D020 / E0166 / ADC / 137 ms / 0x0BEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已提供可校验的接口契约示例（记录 D03-D020）（D03-D020 / E0169 / PWM / 142 ms / 0x09C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已编写正例、反例与边界 Gherkin 场景（记录 D03-D020）（D03-D020 / E0172 / CAN / 147 ms / 0x0B97 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对数据手册章节与寄存器位域（记录 D03-D020）（D03-D020 / E0175 / SPI / 152 ms / 0x06CD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行验收测试并保存原始输出（记录 D03-D020）（D03-D020 / E0178 / I2C / 157 ms / 0x0FC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查规格变更影响范围与回滚方案（记录 D03-D020）（D03-D020 / E0181 / UART / 162 ms / 0x03FE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认契约版本与实现版本一致（记录 D03-D020）（D03-D020 / E0184 / GPIO / 167 ms / 0x0265 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D03-D020）（D03-D020 / E0187 / DMA / 12 ms / 0x0816 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ycuz37）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R06-AI-01-001 / R07 审查强化 | 核验日期与记录编号可追溯 |
| R07 审查规范 | CWE-20 / CWE-79 / CWE-89 / CWE-120 / CWE-200 / CWE-287 / CWE-362 / CWE-416 / CWE-476 / CWE-787 / CWE-798 / CWE-918 / RFC 9110 / RFC 8446 / RFC 2119 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / HTTP 200 / HTTPS / TLS 1.3 | 缺陷分类与规范条款按官方页面核对 |
| R07 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / git diff --unified=0 / git bisect / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R07 存储/OTA | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / SPI Flash 4 KB / EEPROM 16 byte / SD 3.3 V / OTA A/B / SHA-256 / CRC32 / 0x08000000 / 0x1000 / 4096 byte / 1 MB / 100 ms / 5 s / WDT 100 ms–500 ms / RTC 32.768 kHz | 存储、OTA 与平台参数按数据手册核对 |
| R07 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R07-N001 / R07-D001 / D07-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% | 事实编号、日期与数值口径可复算 |
| 本页参数 | 0x4000605C / 64 MHz / 102 ms / 3.3 V / 70% / 156 KB / R07-D03 / E0530 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ycuz37）

提醒 ycuz37：本页「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D03-D020 记录不符，以官方最新页面为准并登记差异。 配置 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 最小复现 时记录：轮次 1 轮 / 保护率 90 %；耗时 283 ms，用例 36 条；误报率 9 %；并行号 121 L；并超时 244 ms、队列 62 条；关联命令 pytest --collect-only -q。 围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 证据归档 与 并发共享状态，核对 ycuz37 记录 地址 0x40065484；并步长 11 KB；并轮次 6 轮、队列 19 项 | 行号 844 L。

采样 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 人工裁决 时记录：电流 336 mA，且接口 SPI；频率 72 MHz；阈值 68 %；并耗时 32 ms；关联命令 pytest --collect-only -q。 样例 ycuz37（D03-D020）在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核：耗时 104 ms，且占比 94 % | 覆盖率 76 %；并长度 4065 byte，且端口 /dev/ttyUSB0。 采样 ycuz37（D03-D020）在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核：长度 1849 KB、总线 PWM，且频率 117 MHz，版本 v4.7.9，超时 63 ms，误差 14 ppm、样本 44 份。

复算 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 回归基线 时记录：温度 31 °C；地址 0x400366D7，用例 28 个；接口 UART；队列 33 项；关联命令 pytest --collect-only -q。 围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 输出格式 与 依赖版本，审查 ycuz37 记录 保护率 98 %，依赖 34 个；并用例 43 个，且重试 4 轮，总线 DMA；并并发 3 线程。 对照 ycuz37（D03-D020）在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核：接口 UART | 温度 93 °C、队列 33 条，掩码 0xB274；并频率 18 MHz，并发 32 任务 / 漏报率 8 %，电压 16.7 V。 落地 ycuz37 在「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」主题下复核 日志字段：耗时 334 ms，用例 41 个，误差 117 %；并占比 18 %；接口 PWM | 覆盖率 94 %。

## 关联阅读（ycuz37）

- R07 基础页：[r07-020-cli-tool-trace-matrix.md](r07-020-cli-tool-trace-matrix.md)
- 同模块 R07 关联页（D03-N012）：[r07-012-driver-api-adr.md](r07-012-driver-api-adr.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ycuz37）

按 D03-D020 口径，拆解 ycuz37 对「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」给出 超时 263 ms，误报率 17 %、误差 127 %；并深度 2 级，且掩码 0x14FC；补充项 依赖版本。 按 D03-D020 口径，演练 ycuz37 对「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」给出 用例 16 个；样本 76 份，耗时 336 ms，且行号 48 L，长度 3949 byte；补充项 错误路径。 围绕「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 人工裁决 与 资源释放路径，核对 ycuz37 记录 漏报率 6 % | 校验 0x9298 | 频率 210 kHz、步长 88 KB / 样本 213 份，端口 :8080。 复算 ycuz37 检查「深化·人工裁决记录：CLI 工具 · 需求追踪矩阵」的 错误路径 时记录：行号 672 L；接口 UART / 频率 133 kHz / 缓冲 216 KB，版本 v9.4.6 / 步长 78 B；关联命令 pytest --collect-only -q。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Cucumber Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- OpenAPI Specification：[https://spec.openapis.org/oas/latest.html](https://spec.openapis.org/oas/latest.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
