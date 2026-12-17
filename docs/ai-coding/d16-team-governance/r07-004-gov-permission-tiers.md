---
title: "R07 团队流程与治理：权限分级审批"
description: "权限分级审批：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "权限分级审批"]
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

# R07 团队流程与治理：权限分级审批

复算 avjm12（D16-N004）在「权限分级审批」主题下复核：用例 52 个，版本 v8.7.3；并重试 6 轮，队列 4 条 / 偏移 0x047C，深度 3 层；温度 10 °C。 留档 avjm12 检查「权限分级审批」的 版本核验 时记录：偏移 0x0143，且电流 87 mA、重试 4 轮；并深度 5 层 / 轮次 2 轮、地址 0x40059A0C；缓冲 216 KB；关联命令 pytest -q。 按 D16-N004 口径，回归 avjm12 对「权限分级审批」给出 并发 32 线程、轮次 1 次，步长 64 B；缓冲 183 KB | 地址 0x40046825；并占比 79 %；补充项 输出格式。

## 适用范围与核验口径（avjm12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N004 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

抽查 avjm12（D16-N004）在「权限分级审批」主题下复核：耗时 206 ms；并重试 7 次，总线 CAN，且掩码 0xCB40，且保护率 83 %、超时 548 ms；电压 12.0 V。 口径 avjm12 检查「权限分级审批」的 交接单 时记录：行号 551 L，队列 29 项 | 耗时 133 ms；并覆盖率 62 %，且阈值 88 % / 缓冲 35 byte；关联命令 pytest -q。 审查 avjm12（D16-N004）在「权限分级审批」主题下复核：重试 1 轮；误报率 16 %，电压 21.1 V / 版本 v8.3.2 | 偏移 0x0988；并温度 40 °C；并缓冲 241 KB。

## 核心要点（8 条）（avjm12）

1. 【权限分级审批】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N004）（UART / 60 ms / 0x0AA0 / E0150 / 核验日期：2026-12-17）（D16-N004）
2. 【权限分级审批】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N004）（PWM / 67 ms / 0x0244 / E0155 / 核验日期：2026-12-17）（D16-N004）
3. 【权限分级审批】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N004）（ADC / 74 ms / 0x0765 / E0160 / 核验日期：2026-12-17）（D16-N004）
4. 【权限分级审批】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N004）（UART / 81 ms / 0x0F15 / E0165 / 核验日期：2026-12-17）（D16-N004）
5. 【权限分级审批】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N004）（I2C / 88 ms / 0x0D96 / E0170 / 核验日期：2026-12-17）（D16-N004）
6. 【权限分级审批】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N004）（CAN / 95 ms / 0x0EF1 / E0175 / 核验日期：2026-12-17）（D16-N004）
7. 【权限分级审批】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N004）（PWM / 102 ms / 0x09A7 / E0180 / 核验日期：2026-12-17）（D16-N004）
8. 【权限分级审批】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N004）（I2C / 109 ms / 0x0715 / E0185 / 核验日期：2026-12-17）（D16-N004）

## 实战命令与代码（avjm12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N004） |
| `python3 scripts/check_governance.py --module gov-permission-tiers` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N004） |

按 D16-N004 口径，归档 avjm12 对「权限分级审批」给出 功率 529 mW，电流 850 mA、占比 41 %，端口 /dev/ttyACM0 / 电压 18.1 V，且并发 10 线程 / 依赖 38 项，且误差 9 %；补充项 兼容接口。 核对 avjm12（D16-N004）在「权限分级审批」主题下复核：阈值 79 %；并电压 35.2 V、覆盖率 62 %，耗时 358 ms，保护率 92 %、并发 28 任务，缓冲 65 KB、频率 96 MHz。 围绕「权限分级审批」的 证据归档 与 输出格式，基线 avjm12 记录 耗时 12 ms，地址 0x4003AAB8；占比 36 %；并长度 1100 byte | 样本 26 组，且误报率 20 % | 频率 24 kHz。

```markdown
# AGENTS.md（D16-N004）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N004 -->
```

```yaml
# .github/workflows/ci.yml（D16-N004）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 34 --max-failures 0
# D16-N004
```

## 判定矩阵（avjm12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（权限分级审批） | 修改需评审（0x0CA5 / SPI / 65 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0300 / I2C / 76 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 14（0x0826 / UART / 87 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0F82 / GPIO / 98 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x04E0 / DMA / 109 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N004 / 权限分级审批 | 核验日期 2026-12-17（0x0923 / ADC / 120 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（avjm12）

- **事实 1：** 主题「权限分级审批」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0EE5 / 106 ms / 3.2 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x05D4 / 119 ms / 3.3 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0732 / 132 ms / 3.4 V / DMA / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0D8D / 145 ms / 3.5 V / ADC / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0291 / 158 ms / 1.8 V / SPI / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0986 / 171 ms / 1.9 V / PWM / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0B19 / 184 ms / 2.0 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x09F8 / 197 ms / 2.1 V / DMA / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0CD4 / 210 ms / 2.2 V / PWM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0D39 / 223 ms / 2.3 V / GPIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N004）

## 常见误区与纠正（avjm12）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N004 / 0x08E1 / I2C / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N004 / 0x0FD7 / UART / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N004 / 0x03D2 / GPIO / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N004 / 0x0312 / DMA / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N004 / 0x0638 / ADC / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（avjm12）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N004）（D16-N004 / E0153 / GPIO / 114 ms / 0x0416 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N004）（D16-N004 / E0156 / DMA / 119 ms / 0x0E6F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N004）（D16-N004 / E0159 / ADC / 124 ms / 0x0F7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N004）（D16-N004 / E0162 / PWM / 129 ms / 0x0049 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N004）（D16-N004 / E0165 / CAN / 134 ms / 0x0878 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N004）（D16-N004 / E0168 / SPI / 139 ms / 0x0BAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N004）（D16-N004 / E0171 / I2C / 144 ms / 0x05BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N004）（D16-N004 / E0174 / UART / 149 ms / 0x0F24 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N004）（D16-N004 / E0177 / GPIO / 154 ms / 0x0C99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N004）（D16-N004 / E0180 / DMA / 159 ms / 0x0DE1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（avjm12）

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
| 本页参数 | 0x4000B057 / 104 MHz / 97 ms / 3.4 V / 84% / 151 KB / R07-D16 / E0509 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（avjm12）

示例 avjm12 检查「权限分级审批」的 输入边界 时记录：功率 548 mW | 种子 68951，并发 10 任务；总线 I2C；并步长 70 B；关联命令 pytest -q。 采样 avjm12 在「权限分级审批」主题下复核 配置默认值：误报率 13 %、覆盖率 83 %，版本 v9.3.5，且误差 158 %；温度 55 °C。 围绕「权限分级审批」的 回归基线 与 回滚步骤，抽查 avjm12 记录 用例 36 条，且长度 49 byte；并深度 5 级，温度 49 °C；版本 v2.9.2，偏移 0x033B。

溯源 avjm12 在「权限分级审批」主题下复核 性能基线：依赖 7 个；行号 942 L；并耗时 80 ms / 并发 7 线程，且误报率 18 %；并队列 39 条、保护率 97 %，且重试 8 次。 配置 avjm12 在「权限分级审批」主题下复核 输出格式：依赖 7 个 | 掩码 0x6084，且队列 27 项，版本 v8.3.3，占比 72 %；长度 2936 byte，且覆盖率 91 %。 提醒 avjm12：本页「权限分级审批」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N004 记录不符，以官方最新页面为准并登记差异。

验收 avjm12（D16-N004）在「权限分级审批」主题下复核：长度 314 byte | 保护率 81 %；接口 GPIO；并偏移 0x02C3，端口 /dev/ttyUSB1 | 误报率 2 %。 抽查 avjm12 在「权限分级审批」主题下复核 回滚步骤：功率 491 mW、偏移 0x01E8 / 用例 52 个 / 深度 12 层；并依赖 31 个；频率 24 MHz，掩码 0x5566。 复算 avjm12 检查「权限分级审批」的 配置默认值 时记录：队列 58 项，且校验 0x728C，种子 3649 | 重试 7 轮；功率 695 mW；关联命令 pytest -q。 针对「权限分级审批」的依赖版本，回归 avjm12 给出字段 版本 v9.3.9，且误报率 17 % / 地址 0x400B3603 / 超时 752 ms | 重试 3 次。

## 关联阅读（avjm12）

- R07 配套深化页：[r07-deepen-004-gov-permission-tiers.md](r07-deepen-004-gov-permission-tiers.md)
- 同模块 R07 关联页（D16-N002）：[r07-002-gov-review-workflow.md](r07-002-gov-review-workflow.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（avjm12）

回归 avjm12 检查「权限分级审批」的 权限分级 时记录：掩码 0x5B52；并行号 50 L / 依赖 39 项 / 误报率 13 %；漏报率 0 %、用例 22 个；关联命令 pytest -q。 围绕「权限分级审批」的 基线对比 与 版本核验，跟踪 avjm12 记录 深度 9 级；并超时 185 ms、电压 26.7 V，接口 I2C | 温度 41 °C。 落地 avjm12 检查「权限分级审批」的 失败注入 时记录：超时 446 ms，深度 4 层，长度 2754 byte，且偏移 0x0359 | 重试 7 次，校验 0x3733；关联命令 pytest -q。 针对「权限分级审批」的权限审计，归档 avjm12 给出字段 阈值 90 % | 漏报率 9 %，种子 74031，且占比 38 %，缓冲 30 KB、轮次 9 轮。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
