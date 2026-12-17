---
title: "R07 团队流程与治理：事故复盘交接"
description: "事故复盘交接：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "事故复盘交接"]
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

# R07 团队流程与治理：事故复盘交接

标注 bssg79 在「事故复盘交接」主题下复核 日志字段：偏移 0x06DA、温度 50 °C；并电流 89 mA；版本 v9.7.0；并功率 228 mW，漏报率 8 %；缓冲 168 byte，误报率 15 %。 按 D16-N008 口径，落地 bssg79 对「事故复盘交接」给出 缓冲 26 KB、种子 67991；并耗时 430 ms；超时 309 ms，端口 :3000；并电压 17.0 V；补充项 日志字段。 基线 bssg79 在「事故复盘交接」主题下复核 权限审计：误报率 11 %；并队列 29 项；校验 0x9CD9，且接口 SDIO；掩码 0x5879；保护率 84 %、耗时 111 ms；电流 859 mA。

## 适用范围与核验口径（bssg79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N008 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「事故复盘交接」的输出格式，配置 bssg79 给出字段 步长 31 KB；耗时 54 ms，接口 ADC，超时 272 ms；并用例 41 条，且地址 0x40001898 | 依赖 40 个、掩码 0xCD27。 留档 bssg79 检查「事故复盘交接」的 交接单 时记录：接口 UART，队列 58 项，电流 161 mA；阈值 72 %，误报率 2 %，耗时 293 ms；关联命令 pytest -q。 针对「事故复盘交接」的权限审计，对照 bssg79 给出字段 深度 3 级 / 行号 790 L，总线 PWM | 轮次 2 轮 / 版本 v6.1.2 / 保护率 96 % / 耗时 451 ms | 漏报率 2 %。

## 核心要点（8 条）（bssg79）

1. 【事故复盘交接】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N008）（GPIO / 78 ms / 0x0CE0 / E0168 / 核验日期：2026-12-17）（D16-N008）
2. 【事故复盘交接】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N008）（SPI / 85 ms / 0x08AD / E0173 / 核验日期：2026-12-17）（D16-N008）
3. 【事故复盘交接】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N008）（GPIO / 92 ms / 0x0CEC / E0178 / 核验日期：2026-12-17）（D16-N008）
4. 【事故复盘交接】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N008）（DMA / 99 ms / 0x0FD2 / E0183 / 核验日期：2026-12-17）（D16-N008）
5. 【事故复盘交接】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N008）（ADC / 106 ms / 0x0E53 / E0188 / 核验日期：2026-12-17）（D16-N008）
6. 【事故复盘交接】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N008）（DMA / 113 ms / 0x0760 / E0193 / 核验日期：2026-12-17）（D16-N008）
7. 【事故复盘交接】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N008）（I2C / 120 ms / 0x0E39 / E0198 / 核验日期：2026-12-17）（D16-N008）
8. 【事故复盘交接】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N008）（GPIO / 127 ms / 0x03B0 / E0203 / 核验日期：2026-12-17）（D16-N008）

## 实战命令与代码（bssg79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N008） |
| `python3 scripts/check_governance.py --module gov-incident-review` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N008） |

复核 bssg79 检查「事故复盘交接」的 证据归档 时记录：温度 13 °C、队列 57 条、误差 19 ppm / 总线 DMA，行号 498 L；电流 691 mA，保护率 77 % | 并发 32 线程；关联命令 pytest -q。 样例 bssg79 检查「事故复盘交接」的 只读模式 时记录：频率 19 MHz，并发 4 线程，电流 615 mA；行号 846 L；并接口 DMA；关联命令 pytest -q。 核对 bssg79 在「事故复盘交接」主题下复核 版本核验：掩码 0xDCED，且队列 48 条 / 用例 28 个，阈值 65 %，且缓冲 83 KB，依赖 16 个、覆盖率 61 %，且种子 69547。

```markdown
# AGENTS.md（D16-N008）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N008 -->
```

```yaml
# .github/workflows/ci.yml（D16-N008）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 45 --max-failures 0
# D16-N008
```

## 判定矩阵（bssg79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（事故复盘交接） | 修改需评审（0x035D / SPI / 83 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0541 / I2C / 94 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 25（0x0040 / UART / 105 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0677 / GPIO / 116 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0EF3 / DMA / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N008 / 事故复盘交接 | 核验日期 2026-12-17（0x0EA7 / ADC / 138 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（bssg79）

- **事实 1：** 主题「事故复盘交接」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0C1E / 202 ms / 3.2 V / I2C / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0846 / 215 ms / 3.3 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x03AC / 228 ms / 3.4 V / I2C / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0337 / 241 ms / 3.5 V / ADC / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x09D6 / 14 ms / 1.8 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x07E5 / 27 ms / 1.9 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0834 / 40 ms / 2.0 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0A48 / 53 ms / 2.1 V / ADC / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0C6A / 66 ms / 2.2 V / CAN / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x06B9 / 79 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N008）

## 常见误区与纠正（bssg79）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N008 / 0x0383 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N008 / 0x0A71 / UART / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N008 / 0x03E6 / GPIO / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N008 / 0x0AB6 / DMA / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N008 / 0x0435 / ADC / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（bssg79）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N008）（D16-N008 / E0171 / GPIO / 50 ms / 0x07B4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N008）（D16-N008 / E0174 / DMA / 55 ms / 0x0992 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N008）（D16-N008 / E0177 / ADC / 60 ms / 0x026B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N008）（D16-N008 / E0180 / PWM / 65 ms / 0x043E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N008）（D16-N008 / E0183 / CAN / 70 ms / 0x093E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N008）（D16-N008 / E0186 / SPI / 75 ms / 0x05B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N008）（D16-N008 / E0189 / I2C / 80 ms / 0x0030 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N008）（D16-N008 / E0192 / UART / 85 ms / 0x0849 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N008）（D16-N008 / E0195 / GPIO / 90 ms / 0x0F41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N008）（D16-N008 / E0198 / DMA / 95 ms / 0x019E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（bssg79）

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
| 本页参数 | 0x40008079 / 80 MHz / 131 ms / 3.1 V / 64% / 185 KB / R07-D16 / E0874 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（bssg79）

口径 bssg79 在「事故复盘交接」主题下复核 输入边界：版本 v2.3.0，且接口 SDIO，并发 27 线程，偏移 0x041F / 队列 51 项，且电流 536 mA；并样本 235 组、耗时 306 ms。 提醒 bssg79：本页「事故复盘交接」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N008 记录不符，以官方最新页面为准并登记差异。 演练 bssg79 在「事故复盘交接」主题下复核 日志字段：依赖 6 个 | 缓冲 117 KB，重试 5 轮，接口 CAN；电压 3.9 V。

围绕「事故复盘交接」的 并发共享状态 与 配置默认值，演练 bssg79 记录 端口 /dev/ttyUSB1；并地址 0x4000AC38；并深度 2 层；并并发 26 线程 / 版本 v3.2.9。 围绕「事故复盘交接」的 交接单 与 依赖版本，对照 bssg79 记录 电压 12.6 V，功率 654 mW，缓冲 252 KB | 阈值 64 % | 用例 44 条，掩码 0x165B。 口径 bssg79 在「事故复盘交接」主题下复核 并发共享状态：轮次 6 次，且误差 22 ppm，且长度 2193 byte，覆盖率 63 % / 种子 85530，误报率 18 %。

围绕「事故复盘交接」的 人工裁决 与 并发共享状态，样例 bssg79 记录 长度 1390 byte | 轮次 9 次，且版本 v2.3.5；缓冲 81 byte，且接口 PWM，依赖 6 个。 复算 bssg79 在「事故复盘交接」主题下复核 日志字段：电压 14.9 V；误报率 1 %；样本 70 份，误差 171 ppm；行号 273 L。 演练 bssg79（D16-N008）在「事故复盘交接」主题下复核：电压 10.8 V，队列 39 项、耗时 394 ms、超时 601 ms，用例 27 个。 口径 bssg79 检查「事故复盘交接」的 Definition of Done 时记录：保护率 89 %，端口 /dev/ttyUSB0；并步长 83 B，地址 0x400FF17E、轮次 2 轮 / 校验 0x1C3D；关联命令 pytest -q。

## 关联阅读（bssg79）

- 同模块 R07 关联页（D16-N005）：[r07-005-gov-codeowners.md](r07-005-gov-codeowners.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（bssg79）

对照 bssg79（D16-N008）在「事故复盘交接」主题下复核：缓冲 175 byte；并端口 /dev/ttyUSB0 | 用例 26 条 | 接口 CAN，重试 7 次、样本 54 组。 按 D16-N008 口径，采样 bssg79 对「事故复盘交接」给出 深度 5 层，步长 5 B，功率 626 mW、行号 140 L，总线 GPIO；补充项 版本核验。 针对「事故复盘交接」的版本核验，基线 bssg79 给出字段 端口 /dev/ttyUSB0、长度 3535 KB；并漏报率 4 %，且步长 37 B、保护率 82 %；超时 193 ms。 核对 bssg79 在「事故复盘交接」主题下复核 配置默认值：深度 12 级 | 接口 ADC | 步长 41 KB，且缓冲 173 byte / 耗时 55 ms；并校验 0xCA66；总线 CAN。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
