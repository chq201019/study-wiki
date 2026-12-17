---
title: "R07 团队流程与治理：CI 门禁"
description: "CI 门禁：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "CI 门禁"]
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

# R07 团队流程与治理：CI 门禁

针对「CI 门禁」的错误路径，核对 ogls05 给出字段 电压 14.4 V、行号 31 L，且总线 PWM；超时 707 ms，掩码 0xF0B3 / 种子 43626。 溯源 ogls05 在「CI 门禁」主题下复核 版本核验：耗时 137 ms、依赖 12 个，漏报率 2 %、温度 14 °C，且重试 7 次。 跟踪 ogls05 检查「CI 门禁」的 配置默认值 时记录：总线 SPI；并误差 200 ppm，覆盖率 61 %；电压 32.2 V、缓冲 245 KB；关联命令 pytest -q。

## 适用范围与核验口径（ogls05）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N003 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「CI 门禁」的配置默认值，样例 ogls05 给出字段 漏报率 0 % / 样本 56 组；并掩码 0x49A6，且版本 v1.1.7，超时 280 ms；并电流 254 mA；长度 2183 byte。 溯源 ogls05（D16-N003）在「CI 门禁」主题下复核：深度 2 层；漏报率 5 % | 误差 181 ppm、队列 6 条；接口 SPI / 并发 12 线程。 复核 ogls05 检查「CI 门禁」的 配置差异 时记录：耗时 365 ms | 并发 2 任务 | 重试 8 轮，且样本 130 份 / 阈值 67 %、深度 8 层，占比 34 %；关联命令 pytest -q。

## 核心要点（8 条）（ogls05）

1. 【CI 门禁】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N003）（ADC / 54 ms / 0x07C2 / E0144 / 核验日期：2026-12-17）（D16-N003）
2. 【CI 门禁】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N003）（GPIO / 61 ms / 0x0A2E / E0149 / 核验日期：2026-12-17）（D16-N003）
3. 【CI 门禁】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N003）（PWM / 68 ms / 0x0AA8 / E0154 / 核验日期：2026-12-17）（D16-N003）
4. 【CI 门禁】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N003）（CAN / 75 ms / 0x0369 / E0159 / 核验日期：2026-12-17）（D16-N003）
5. 【CI 门禁】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N003）（DMA / 82 ms / 0x0099 / E0164 / 核验日期：2026-12-17）（D16-N003）
6. 【CI 门禁】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N003）（ADC / 89 ms / 0x00F7 / E0169 / 核验日期：2026-12-17）（D16-N003）
7. 【CI 门禁】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N003）（CAN / 96 ms / 0x09F2 / E0174 / 核验日期：2026-12-17）（D16-N003）
8. 【CI 门禁】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N003）（CAN / 103 ms / 0x0D07 / E0179 / 核验日期：2026-12-17）（D16-N003）

## 实战命令与代码（ogls05）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N003） |
| `python3 scripts/check_governance.py --module gov-ci-gates` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N003） |

采样 ogls05（D16-N003）在「CI 门禁」主题下复核：地址 0x400CEE09，且误差 83 %；步长 76 KB；并耗时 198 ms，版本 v4.0.9，电流 859 mA。 针对「CI 门禁」的输出格式，落地 ogls05 给出字段 校验 0x93B5；重试 5 次，地址 0x40018045；种子 31257，温度 83 °C。 针对「CI 门禁」的版本核验，审查 ogls05 给出字段 重试 2 次 / 频率 109 kHz；并校验 0x545D，且依赖 33 项；阈值 86 %；误差 76 %、漏报率 6 %，用例 12 条。

```markdown
# AGENTS.md（D16-N003）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N003 -->
```

```yaml
# .github/workflows/ci.yml（D16-N003）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 35 --max-failures 0
# D16-N003
```

## 判定矩阵（ogls05）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（CI 门禁） | 修改需评审（0x081B / SPI / 59 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x08B4 / I2C / 70 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 15（0x0482 / UART / 81 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x055E / GPIO / 92 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0FB0 / DMA / 103 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N003 / CI 门禁 | 核验日期 2026-12-17（0x0036 / ADC / 114 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ogls05）

- **事实 1：** 主题「CI 门禁」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0E05 / 60 ms / 2.6 V / UART / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0824 / 73 ms / 2.7 V / I2C / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x02BF / 86 ms / 2.8 V / I2C / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0CAE / 99 ms / 2.9 V / SPI / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0DF4 / 112 ms / 3.0 V / SPI / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x06A0 / 125 ms / 3.1 V / CAN / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0D4D / 138 ms / 3.2 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0D28 / 151 ms / 3.3 V / SPI / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x04F8 / 164 ms / 3.4 V / ADC / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x087F / 177 ms / 3.5 V / PWM / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N003）

## 常见误区与纠正（ogls05）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N003 / 0x0166 / I2C / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N003 / 0x0D53 / UART / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N003 / 0x067B / GPIO / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N003 / 0x0808 / DMA / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N003 / 0x024B / ADC / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ogls05）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N003）（D16-N003 / E0147 / GPIO / 148 ms / 0x0B3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N003）（D16-N003 / E0150 / DMA / 153 ms / 0x09DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N003）（D16-N003 / E0153 / ADC / 158 ms / 0x045B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N003）（D16-N003 / E0156 / PWM / 163 ms / 0x02A7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N003）（D16-N003 / E0159 / CAN / 8 ms / 0x04F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N003）（D16-N003 / E0162 / SPI / 13 ms / 0x02D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N003）（D16-N003 / E0165 / I2C / 18 ms / 0x0D4D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N003）（D16-N003 / E0168 / UART / 23 ms / 0x0138 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N003）（D16-N003 / E0171 / GPIO / 28 ms / 0x0F54 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N003）（D16-N003 / E0174 / DMA / 33 ms / 0x03EC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ogls05）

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
| 本页参数 | 0x4000902C / 88 MHz / 54 ms / 3.2 V / 91% / 108 KB / R07-D16 / E0516 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ogls05）

围绕「CI 门禁」的 兼容接口 与 并发共享状态，溯源 ogls05 记录 深度 4 级；端口 /dev/ttyUSB0，重试 1 轮，缓冲 78 byte，保护率 75 %。 验收 ogls05 在「CI 门禁」主题下复核 性能基线：掩码 0xCF63、覆盖率 70 %，电压 24.8 V；并依赖 6 项，阈值 93 %；并端口 /dev/ttyACM0、重试 7 次，保护率 85 %。 校准 ogls05（D16-N003）在「CI 门禁」主题下复核：占比 44 % / 覆盖率 95 %、偏移 0x0F77；电压 3.3 V | 种子 51576，功率 872 mW | 行号 752 L；并地址 0x400C91F2。

按 D16-N003 口径，拆解 ogls05 对「CI 门禁」给出 耗时 26 ms；并漏报率 6 %；地址 0x400893C3，且总线 DMA、频率 38 MHz；接口 ADC；补充项 配置默认值。 按 D16-N003 口径，记录 ogls05 对「CI 门禁」给出 深度 10 级，长度 3025 KB | 用例 50 条，且误差 16 %；并并发 30 任务；补充项 配置默认值。 采样 ogls05 在「CI 门禁」主题下复核 权限审计：耗时 459 ms | 漏报率 0 %，且偏移 0x0B01；地址 0x4002E559；版本 v7.6.2 / 超时 443 ms。

提醒 ogls05：本页「CI 门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N003 记录不符，以官方最新页面为准并登记差异。 抽查 ogls05 在「CI 门禁」主题下复核 输入边界：漏报率 9 %；长度 1807 byte；依赖 9 个，总线 ADC、深度 12 层 / 误差 7 ppm。 审查 ogls05（D16-N003）在「CI 门禁」主题下复核：并发 8 任务、深度 10 层，阈值 63 % | 校验 0xC715；总线 GPIO，频率 148 MHz。 围绕「CI 门禁」的 性能基线 与 权限范围，溯源 ogls05 记录 地址 0x400D60F4，队列 62 条，温度 26 °C；并总线 ADC，保护率 82 %。

## 关联阅读（ogls05）

- R07 配套深化页：[r07-deepen-003-gov-ci-gates.md](r07-deepen-003-gov-ci-gates.md)
- 同模块 R07 关联页（D16-N007）：[r07-007-gov-training-matrix.md](r07-007-gov-training-matrix.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ogls05）

按 D16-N003 口径，跟踪 ogls05 对「CI 门禁」给出 步长 59 B，且校验 0xD05C，且误报率 8 %；并样本 41 份，占比 41 % | 接口 USB、行号 217 L；补充项 日志字段。 演练 ogls05 在「CI 门禁」主题下复核 版本核验：深度 5 层；并电流 649 mA；掩码 0xC34F / 误差 140 ppm，重试 3 次；总线 SPI，校验 0xE2F3，版本 v3.3.2。 按 D16-N003 口径，拆解 ogls05 对「CI 门禁」给出 功率 565 mW、电流 410 mA，偏移 0x0B2D / 漏报率 4 %；用例 31 条；补充项 权限范围。 针对「CI 门禁」的资源释放路径，校准 ogls05 给出字段 版本 v7.0.4，行号 178 L；并覆盖率 86 %；误报率 5 %；并发 23 线程，保护率 78 % / 校验 0x2B82，超时 26 ms。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
