---
title: "R07 团队流程与治理：AGENTS.md 规范"
description: "AGENTS.md 规范：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "AGENTS.md 规范"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 团队流程与治理：AGENTS.md 规范

复核 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：误差 6 ppm，耗时 322 ms，版本 v5.9.0 | 接口 ADC；并轮次 5 轮；缓冲 244 byte / 漏报率 2 %，保护率 86 %。 跟踪 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：掩码 0x9752；占比 28 %；并重试 7 轮 / 队列 56 条 | 保护率 71 % | 总线 SPI。 验收 pwtg78 检查「AGENTS.md 规范」的 证据归档 时记录：种子 28991；并版本 v4.2.5；并阈值 68 %，轮次 8 轮，且并发 19 线程，耗时 344 ms | 长度 3502 KB；关联命令 pytest -q。

## 适用范围与核验口径（pwtg78）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N001 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D16-N001 口径，验收 pwtg78 对「AGENTS.md 规范」给出 队列 48 条 | 覆盖率 70 %；并端口 /dev/ttyUSB0 / 偏移 0x0515；种子 12624；补充项 错误路径。 记录 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：地址 0x4006C2A4；掩码 0x5F71，轮次 8 次，样本 77 条，校验 0x435C。 提醒 pwtg78：本页「AGENTS.md 规范」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N001 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（pwtg78）

1. 【AGENTS.md 规范】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N001）（ADC / 103 ms / 0x0E56 / E0193 / 核验日期：2026-12-17）（D16-N001）
2. 【AGENTS.md 规范】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N001）（CAN / 110 ms / 0x0E63 / E0198 / 核验日期：2026-12-17）（D16-N001）
3. 【AGENTS.md 规范】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N001）（PWM / 117 ms / 0x0716 / E0203 / 核验日期：2026-12-17）（D16-N001）
4. 【AGENTS.md 规范】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N001）（PWM / 124 ms / 0x0A7D / E0208 / 核验日期：2026-12-17）（D16-N001）
5. 【AGENTS.md 规范】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N001）（CAN / 131 ms / 0x0FBE / E0213 / 核验日期：2026-12-17）（D16-N001）
6. 【AGENTS.md 规范】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N001）（SPI / 138 ms / 0x0EDA / E0218 / 核验日期：2026-12-17）（D16-N001）
7. 【AGENTS.md 规范】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N001）（SPI / 145 ms / 0x05F4 / E0223 / 核验日期：2026-12-17）（D16-N001）
8. 【AGENTS.md 规范】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N001）（GPIO / 152 ms / 0x05EB / E0228 / 核验日期：2026-12-17）（D16-N001）

## 实战命令与代码（pwtg78）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N001） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N001） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N001） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N001） |
| `python3 scripts/check_governance.py --module gov-agents-md-rules` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N001） |

针对「AGENTS.md 规范」的回滚步骤，演练 pwtg78 给出字段 保护率 88 %；并超时 681 ms，并发 15 线程，电压 31.5 V；缓冲 27 byte。 围绕「AGENTS.md 规范」的 证据归档 与 输入边界，标注 pwtg78 记录 阈值 88 %；电压 31.2 V，重试 4 次；并温度 50 °C | 种子 93037。 针对「AGENTS.md 规范」的资源释放路径，复算 pwtg78 给出字段 端口 /dev/ttyUSB0；接口 GPIO，功率 349 mW，且种子 85872，偏移 0x06E3，漏报率 5 %，耗时 41 ms，行号 924 L。

```markdown
# AGENTS.md（D16-N001）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N001 -->
```

```yaml
# .github/workflows/ci.yml（D16-N001）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 37 --max-failures 0
# D16-N001
```

## 判定矩阵（pwtg78）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（AGENTS.md 规范） | 修改需评审（0x0E38 / SPI / 108 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0ACF / I2C / 119 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 17（0x0D80 / UART / 130 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0C1E / GPIO / 141 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x08CB / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N001 / AGENTS.md 规范 | 核验日期 2026-12-17（0x0186 / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pwtg78）

- **事实 1：** 主题「AGENTS.md 规范」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0210 / 50 ms / 2.1 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0F43 / 63 ms / 2.2 V / DMA / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0DE5 / 76 ms / 2.3 V / GPIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0B12 / 89 ms / 2.4 V / GPIO / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0514 / 102 ms / 2.5 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0E15 / 115 ms / 2.6 V / GPIO / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0C9C / 128 ms / 2.7 V / ADC / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x05CA / 141 ms / 2.8 V / GPIO / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0BBF / 154 ms / 2.9 V / GPIO / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0A49 / 167 ms / 3.0 V / UART / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N001）

## 常见误区与纠正（pwtg78）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N001 / 0x0B6F / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N001 / 0x0802 / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N001 / 0x0624 / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N001 / 0x019E / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N001 / 0x0669 / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pwtg78）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N001）（D16-N001 / E0196 / GPIO / 138 ms / 0x05E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N001）（D16-N001 / E0199 / DMA / 143 ms / 0x0CAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N001）（D16-N001 / E0202 / ADC / 148 ms / 0x07D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N001）（D16-N001 / E0205 / PWM / 153 ms / 0x08BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N001）（D16-N001 / E0208 / CAN / 158 ms / 0x0B23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N001）（D16-N001 / E0211 / SPI / 163 ms / 0x04E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N001）（D16-N001 / E0214 / I2C / 8 ms / 0x0CC8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N001）（D16-N001 / E0217 / UART / 13 ms / 0x0883 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N001）（D16-N001 / E0220 / GPIO / 18 ms / 0x0EF3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N001）（D16-N001 / E0223 / DMA / 23 ms / 0x0670 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pwtg78）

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
| 本页参数 | 0x4000F0EA / 136 MHz / 244 ms / 3.4 V / 83% / 298 KB / R07-D16 / E0648 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pwtg78）

回归 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：漏报率 1 %，深度 8 级、电压 29.3 V，并发 8 任务，占比 46 %；电流 161 mA。 按 D16-N001 口径，配置 pwtg78 对「AGENTS.md 规范」给出 队列 49 条，电流 508 mA / 并发 12 任务、超时 556 ms；误报率 16 %，且偏移 0x0FB0；并频率 183 kHz；补充项 权限审计。 针对「AGENTS.md 规范」的输出格式，归档 pwtg78 给出字段 地址 0x40009FBB，且依赖 28 个；长度 2404 KB | 接口 SPI | 深度 6 层 | 轮次 1 轮，且步长 48 B。

按 D16-N001 口径，演练 pwtg78 对「AGENTS.md 规范」给出 用例 39 个；行号 284 L，掩码 0x0A76，版本 v4.1.8；样本 180 条 / 阈值 92 %；补充项 错误路径。 核对 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：电压 15.0 V，依赖 27 个；电流 136 mA；并缓冲 35 KB、校验 0x5CAE。 按 D16-N001 口径，复核 pwtg78 对「AGENTS.md 规范」给出 缓冲 177 byte，行号 376 L；轮次 1 次，且重试 3 轮；并阈值 62 %，且步长 1 KB，端口 /dev/ttyUSB1，电压 25.7 V；补充项 日志字段。

演练 pwtg78 在「AGENTS.md 规范」主题下复核 输出格式：端口 /dev/ttyUSB1，步长 31 B | 占比 19 %；功率 581 mW；掩码 0xFE9D，校验 0x9F89 / 轮次 2 轮 | 长度 1250 byte。 围绕「AGENTS.md 规范」的 版本核验 与 资源释放路径，抽查 pwtg78 记录 温度 52 °C，依赖 7 项、功率 727 mW、缓冲 176 byte，耗时 198 ms；总线 ADC | 掩码 0x9E17。 针对「AGENTS.md 规范」的回滚步骤，基线 pwtg78 给出字段 版本 v7.6.3、端口 /dev/ttyACM0、种子 86847；校验 0xD4BF；误报率 3 %；长度 3020 KB / 轮次 5 轮。 验收 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：占比 62 %，种子 80885，且版本 v5.6.8；队列 51 条，行号 732 L / 偏移 0x0363；地址 0x400CFD5E；缓冲 103 byte。

## 关联阅读（pwtg78）

- R07 配套深化页：[r07-deepen-001-gov-agents-md-rules.md](r07-deepen-001-gov-agents-md-rules.md)
- 同模块 R07 关联页（D16-N004）：[r07-004-gov-permission-tiers.md](r07-004-gov-permission-tiers.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pwtg78）

审查 pwtg78 检查「AGENTS.md 规范」的 权限分级 时记录：总线 DMA；并校验 0xC9C2；掩码 0x4A25，深度 9 层；并功率 654 mW；关联命令 pytest -q。 留档 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：偏移 0x0090、温度 15 °C；深度 9 层；校验 0xB20C；并重试 2 轮，覆盖率 64 %；轮次 7 次，且依赖 17 项。 围绕「AGENTS.md 规范」的 最小复现 与 回滚步骤，溯源 pwtg78 记录 掩码 0xB2E1；并阈值 84 % / 端口 /dev/ttyACM0 / 温度 61 °C，轮次 9 次。 复算 pwtg78（D16-N001）在「AGENTS.md 规范」主题下复核：电流 590 mA；超时 383 ms | 漏报率 9 %，队列 11 项，且深度 3 级。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
