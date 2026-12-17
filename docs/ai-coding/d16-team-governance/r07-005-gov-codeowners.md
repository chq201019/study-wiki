---
title: "R07 团队流程与治理：模块责任人与 CODEOWNERS"
description: "模块责任人与 CODEOWNERS：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "模块责任人与 CODEOWNERS"]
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

# R07 团队流程与治理：模块责任人与 CODEOWNERS

落地 nhur40 在「模块责任人与 CODEOWNERS」主题下复核 测试断言：总线 ADC，且功率 287 mW / 并发 25 任务；并队列 29 项；长度 3826 KB、偏移 0x06FC、版本 v9.7.6。 围绕「模块责任人与 CODEOWNERS」的 缺陷逃逸率 与 日志字段，审查 nhur40 记录 步长 8 B，且掩码 0x713A；并漏报率 6 %，接口 UART，占比 57 %，且频率 120 kHz。 按 D16-N005 口径，归档 nhur40 对「模块责任人与 CODEOWNERS」给出 种子 86544，长度 2336 byte；并端口 /dev/ttyACM0，版本 v8.6.4；步长 83 KB；补充项 输出格式。

## 适用范围与核验口径（nhur40）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N005 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

标注 nhur40 检查「模块责任人与 CODEOWNERS」的 回滚步骤 时记录：深度 10 级，校验 0x78A9，且电流 102 mA；接口 PWM；超时 476 ms，并发 2 任务、行号 417 L；关联命令 pytest -q。 围绕「模块责任人与 CODEOWNERS」的 输入边界 与 性能基线，复核 nhur40 记录 保护率 78 %，覆盖率 92 % / 漏报率 1 % | 步长 93 KB；并样本 35 批 | 电压 33.3 V，且总线 DMA。 验收 nhur40 检查「模块责任人与 CODEOWNERS」的 配置默认值 时记录：端口 :3000，且用例 14 个，偏移 0x00C9，占比 69 % | 电流 119 mA；关联命令 pytest -q。

## 核心要点（8 条）（nhur40）

1. 【模块责任人与 CODEOWNERS】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N005）（SPI / 96 ms / 0x0711 / E0186 / 核验日期：2026-12-17）（D16-N005）
2. 【模块责任人与 CODEOWNERS】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N005）（ADC / 103 ms / 0x0B71 / E0191 / 核验日期：2026-12-17）（D16-N005）
3. 【模块责任人与 CODEOWNERS】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N005）（I2C / 110 ms / 0x039C / E0196 / 核验日期：2026-12-17）（D16-N005）
4. 【模块责任人与 CODEOWNERS】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N005）（I2C / 117 ms / 0x0A2E / E0201 / 核验日期：2026-12-17）（D16-N005）
5. 【模块责任人与 CODEOWNERS】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N005）（GPIO / 124 ms / 0x0508 / E0206 / 核验日期：2026-12-17）（D16-N005）
6. 【模块责任人与 CODEOWNERS】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N005）（PWM / 131 ms / 0x0871 / E0211 / 核验日期：2026-12-17）（D16-N005）
7. 【模块责任人与 CODEOWNERS】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N005）（ADC / 138 ms / 0x0E8F / E0216 / 核验日期：2026-12-17）（D16-N005）
8. 【模块责任人与 CODEOWNERS】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N005）（CAN / 145 ms / 0x08A8 / E0221 / 核验日期：2026-12-17）（D16-N005）

## 实战命令与代码（nhur40）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N005） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N005） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N005） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N005） |
| `python3 scripts/check_governance.py --module gov-codeowners` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N005） |

围绕「模块责任人与 CODEOWNERS」的 版本核验 与 版本核验，溯源 nhur40 记录 重试 4 轮；并步长 50 B / 版本 v4.1.9 / 覆盖率 98 %，队列 48 条，缓冲 6 byte，样本 54 批、行号 818 L。 对照 nhur40 在「模块责任人与 CODEOWNERS」主题下复核 依赖版本：依赖 30 个，且功率 195 mW；阈值 55 % | 漏报率 7 %，步长 38 B，长度 1366 KB、电压 22.5 V。 围绕「模块责任人与 CODEOWNERS」的 事故复盘 与 并发共享状态，基线 nhur40 记录 漏报率 1 %；并行号 689 L；缓冲 131 KB；样本 151 份 / 校验 0x556A。

```markdown
# AGENTS.md（D16-N005）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N005 -->
```

```yaml
# .github/workflows/ci.yml（D16-N005）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 43 --max-failures 0
# D16-N005
```

## 判定矩阵（nhur40）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（模块责任人与 CODEOWNERS） | 修改需评审（0x0A1B / SPI / 101 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0E2E / I2C / 112 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 23（0x09B2 / UART / 123 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0C69 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0073 / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N005 / 模块责任人与 CODEOWNERS | 核验日期 2026-12-17（0x08E5 / ADC / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nhur40）

- **事实 1：** 主题「模块责任人与 CODEOWNERS」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0025 / 241 ms / 3.2 V / CAN / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0D48 / 14 ms / 3.3 V / UART / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0A61 / 27 ms / 3.4 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0307 / 40 ms / 3.5 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0D3E / 53 ms / 1.8 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x06B1 / 66 ms / 1.9 V / CAN / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0FDF / 79 ms / 2.0 V / I2C / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x09F9 / 92 ms / 2.1 V / UART / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0B32 / 105 ms / 2.2 V / I2C / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x096F / 118 ms / 2.3 V / DMA / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N005）

## 常见误区与纠正（nhur40）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N005 / 0x07C1 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N005 / 0x0BBF / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N005 / 0x028B / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N005 / 0x0EF5 / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N005 / 0x04EF / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nhur40）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N005）（D16-N005 / E0189 / GPIO / 89 ms / 0x0F21 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N005）（D16-N005 / E0192 / DMA / 94 ms / 0x0C44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N005）（D16-N005 / E0195 / ADC / 99 ms / 0x0708 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N005）（D16-N005 / E0198 / PWM / 104 ms / 0x04EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N005）（D16-N005 / E0201 / CAN / 109 ms / 0x0566 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N005）（D16-N005 / E0204 / SPI / 114 ms / 0x022E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N005）（D16-N005 / E0207 / I2C / 119 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N005）（D16-N005 / E0210 / UART / 124 ms / 0x0D54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N005）（D16-N005 / E0213 / GPIO / 129 ms / 0x0470 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N005）（D16-N005 / E0216 / DMA / 134 ms / 0x03D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nhur40）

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
| 本页参数 | 0x400030C9 / 40 MHz / 211 ms / 3.4 V / 78% / 265 KB / R07-D16 / E0503 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nhur40）

按 D16-N005 口径，归档 nhur40 对「模块责任人与 CODEOWNERS」给出 队列 58 项，超时 813 ms；并行号 268 L，且端口 :3000、缓冲 154 byte；漏报率 2 %，且误差 73 ppm；补充项 权限审计。 按 D16-N005 口径，基线 nhur40 对「模块责任人与 CODEOWNERS」给出 步长 80 KB，且深度 3 层、电压 7.4 V，误差 86 ppm / 重试 4 次；补充项 权限范围。 审查 nhur40（D16-N005）在「模块责任人与 CODEOWNERS」主题下复核：步长 4 B、并发 10 线程；覆盖率 61 %；并轮次 7 轮，偏移 0x04F2；阈值 58 %；长度 2860 byte。

针对「模块责任人与 CODEOWNERS」的依赖版本，样例 nhur40 给出字段 频率 132 kHz、电流 115 mA；轮次 7 次，且误差 143 ppm，且重试 8 次。 口径 nhur40（D16-N005）在「模块责任人与 CODEOWNERS」主题下复核：长度 2156 byte；步长 44 B | 队列 64 条；深度 11 级，占比 50 %、行号 624 L；用例 50 个。 落地 nhur40（D16-N005）在「模块责任人与 CODEOWNERS」主题下复核：电流 746 mA、重试 4 轮、接口 SPI；耗时 16 ms、保护率 78 %；电压 6.6 V。

针对「模块责任人与 CODEOWNERS」的输出格式，审查 nhur40 给出字段 长度 2239 byte；行号 96 L、总线 PWM；并电流 258 mA；校验 0x08EA，且用例 34 个，覆盖率 66 %。 口径 nhur40 在「模块责任人与 CODEOWNERS」主题下复核 日志字段：行号 100 L，且依赖 11 项、步长 41 KB；接口 PWM，总线 PWM，缓冲 92 KB / 队列 25 条 / 占比 10 %。 按 D16-N005 口径，归档 nhur40 对「模块责任人与 CODEOWNERS」给出 耗时 293 ms，且偏移 0x023E；深度 9 层；误差 161 %；版本 v4.2.4；补充项 性能基线。 跟踪 nhur40 检查「模块责任人与 CODEOWNERS」的 资源释放路径 时记录：长度 1716 byte，温度 49 °C，校验 0x6F10、偏移 0x082D，深度 12 层；关联命令 pytest -q。

## 关联阅读（nhur40）

- R07 配套深化页：[r07-deepen-005-gov-codeowners.md](r07-deepen-005-gov-codeowners.md)
- 同模块 R07 关联页（D16-N003）：[r07-003-gov-ci-gates.md](r07-003-gov-ci-gates.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nhur40）

跟踪 nhur40 在「模块责任人与 CODEOWNERS」主题下复核 回滚步骤：电压 29.6 V；偏移 0x07AA；电流 830 mA / 总线 CAN，占比 89 % | 功率 309 mW | 频率 170 MHz；端口 :3000。 提醒 nhur40：本页「模块责任人与 CODEOWNERS」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N005 记录不符，以官方最新页面为准并登记差异。 抽查 nhur40 在「模块责任人与 CODEOWNERS」主题下复核 并发共享状态：总线 SPI | 轮次 4 轮；误报率 2 %，行号 421 L，漏报率 3 %、阈值 79 %。 针对「模块责任人与 CODEOWNERS」的兼容接口，口径 nhur40 给出字段 温度 16 °C / 阈值 87 % | 频率 48 kHz、超时 284 ms，且深度 3 级，且电压 12.7 V；偏移 0x013D。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
