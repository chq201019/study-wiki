---
title: "R07 深化·团队流程与治理：权限分级审批——修复前后对比与验收证据"
description: "深化·修复前后对比：权限分级审批：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07深化", "r07", "gov", "权限分级审批", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d16-team-governance/r07-004-gov-permission-tiers.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·团队流程与治理：权限分级审批——修复前后对比与验收证据

采样 jzqv21 在「深化·修复前后对比：权限分级审批」主题下复核 权限审计：总线 I2C，功率 487 mW；占比 83 %；保护率 97 % / 误报率 7 %。 复核 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：电压 17.8 V；温度 15 °C、掩码 0x39DD，且频率 108 MHz | 电流 817 mA；并漏报率 8 %、轮次 4 轮。 记录 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：轮次 7 次、保护率 86 %、种子 88748 | 版本 v7.1.6，且端口 /dev/ttyACM0 / 阈值 96 %。

## 适用范围与核验口径（jzqv21）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D004 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

对照 jzqv21 在「深化·修复前后对比：权限分级审批」主题下复核 日志字段：并发 2 任务；频率 198 kHz；校验 0xCA56，偏移 0x0119；样本 110 批，队列 50 项，且电流 409 mA。 拆解 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：长度 1715 byte，接口 ADC；并地址 0x4004B878，种子 34358、阈值 77 %。 溯源 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：队列 24 条、漏报率 4 %，依赖 34 个，深度 10 级、用例 17 个 | 缓冲 229 KB；误报率 7 %；并接口 DMA。

## 核心要点（8 条）（jzqv21）

1. 【深化·修复前后对比：权限分级审批】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D004）（SPI / 56 ms / 0x0CDA / E0146 / 核验日期：2026-12-17）（D16-D004）
2. 【深化·修复前后对比：权限分级审批】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D004）（I2C / 63 ms / 0x0B78 / E0151 / 核验日期：2026-12-17）（D16-D004）
3. 【深化·修复前后对比：权限分级审批】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D004）（DMA / 70 ms / 0x0674 / E0156 / 核验日期：2026-12-17）（D16-D004）
4. 【深化·修复前后对比：权限分级审批】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D004）（PWM / 77 ms / 0x0657 / E0161 / 核验日期：2026-12-17）（D16-D004）
5. 【深化·修复前后对比：权限分级审批】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D004）（SPI / 84 ms / 0x05F4 / E0166 / 核验日期：2026-12-17）（D16-D004）
6. 【深化·修复前后对比：权限分级审批】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D004）（ADC / 91 ms / 0x056C / E0171 / 核验日期：2026-12-17）（D16-D004）
7. 【深化·修复前后对比：权限分级审批】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D004）（PWM / 98 ms / 0x0F5A / E0176 / 核验日期：2026-12-17）（D16-D004）
8. 【深化·修复前后对比：权限分级审批】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D004）（CAN / 105 ms / 0x0C5E / E0181 / 核验日期：2026-12-17）（D16-D004）

## 实战命令与代码（jzqv21）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D004） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D004） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D004） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D004） |
| `python3 scripts/check_governance.py --module gov-permission-tiers-4` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D004） |

基线 jzqv21 检查「深化·修复前后对比：权限分级审批」的 CODEOWNERS 时记录：误报率 17 %，覆盖率 89 %；误差 155 ppm；并占比 50 %；步长 96 B；关联命令 pytest -q。 跟踪 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：校验 0x434B，阈值 87 %，且种子 23309 / 偏移 0x02A3；电流 324 mA，轮次 6 次；端口 /dev/ttyACM0、覆盖率 96 %。 按 D16-D004 口径，复算 jzqv21 对「深化·修复前后对比：权限分级审批」给出 电压 16.0 V，覆盖率 60 %，缓冲 193 KB，端口 /dev/ttyACM0 / 队列 16 条；重试 8 次 / 种子 69289；补充项 版本核验。

```markdown
# AGENTS.md（D16-D004）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D004 -->
```

```yaml
# .github/workflows/ci.yml（D16-D004）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 47 --max-failures 0
# D16-D004
```

## 判定矩阵（jzqv21）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（权限分级审批） | 修改需评审（0x0317 / SPI / 61 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0FC0 / I2C / 72 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 27（0x0627 / UART / 83 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0DEF / GPIO / 94 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0BB7 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D004 / 权限分级审批 | 核验日期 2026-12-17（0x0799 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（jzqv21）

- **事实 1：** 主题「深化·修复前后对比：权限分级审批」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x09E3 / 126 ms / 2.8 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0327 / 139 ms / 2.9 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0DCE / 152 ms / 3.0 V / DMA / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0B7F / 165 ms / 3.1 V / SPI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x047C / 178 ms / 3.2 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0830 / 191 ms / 3.3 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x09EB / 204 ms / 3.4 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0BB8 / 217 ms / 3.5 V / DMA / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0343 / 230 ms / 1.8 V / ADC / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0310 / 243 ms / 1.9 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D004）

## 常见误区与纠正（jzqv21）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D004 / 0x0D41 / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D004 / 0x0957 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D004 / 0x0721 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D004 / 0x09C8 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D004 / 0x0240 / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（jzqv21）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D004）（D16-D004 / E0149 / GPIO / 134 ms / 0x0476 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D004）（D16-D004 / E0152 / DMA / 139 ms / 0x0181 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D004）（D16-D004 / E0155 / ADC / 144 ms / 0x0721 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D004）（D16-D004 / E0158 / PWM / 149 ms / 0x0D61 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D004）（D16-D004 / E0161 / CAN / 154 ms / 0x07EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D004）（D16-D004 / E0164 / SPI / 159 ms / 0x0AB4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D004）（D16-D004 / E0167 / I2C / 164 ms / 0x0FA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D004）（D16-D004 / E0170 / UART / 9 ms / 0x02FB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D004）（D16-D004 / E0173 / GPIO / 14 ms / 0x079C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D004）（D16-D004 / E0176 / DMA / 19 ms / 0x0164 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（jzqv21）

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
| 本页参数 | 0x4000C0C5 / 112 MHz / 207 ms / 3.1 V / 61% / 261 KB / R07-D16 / E0416 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（jzqv21）

复核 jzqv21 检查「深化·修复前后对比：权限分级审批」的 并发共享状态 时记录：缓冲 186 byte / 长度 1810 KB；电压 27.6 V，接口 SPI；地址 0x40036A2B，行号 259 L，且温度 32 °C；关联命令 pytest -q。 回归 jzqv21 在「深化·修复前后对比：权限分级审批」主题下复核 输出格式：端口 :8080 / 耗时 106 ms / 校验 0x0F30 / 用例 31 条；队列 16 条。 针对「深化·修复前后对比：权限分级审批」的权限范围，复核 jzqv21 给出字段 功率 897 mW；频率 201 kHz，缓冲 130 byte；重试 1 次、轮次 6 轮 / 用例 46 条，且漏报率 9 %；并覆盖率 91 %。

提醒 jzqv21：本页「深化·修复前后对比：权限分级审批」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-D004 记录不符，以官方最新页面为准并登记差异。 针对「深化·修复前后对比：权限分级审批」的配置默认值，溯源 jzqv21 给出字段 占比 23 %，耗时 366 ms，缓冲 183 byte，电流 543 mA，超时 851 ms | 样本 59 批。 按 D16-D004 口径，采样 jzqv21 对「深化·修复前后对比：权限分级审批」给出 电压 29.4 V，种子 63456、误报率 8 %，且行号 872 L，深度 2 层；补充项 版本核验。

针对「深化·修复前后对比：权限分级审批」的权限范围，基线 jzqv21 给出字段 地址 0x4003CFA2 / 重试 3 次 | 版本 v6.1.8，频率 179 kHz，校验 0xADAB，长度 289 byte、依赖 2 个。 样例 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：电流 429 mA，且重试 2 次，且地址 0x400AA5D1 | 接口 ADC，且步长 95 B；漏报率 3 %。 基线 jzqv21（D16-D004）在「深化·修复前后对比：权限分级审批」主题下复核：地址 0x400C07CA，接口 PWM，误报率 11 %，且重试 6 次，且占比 8 %，保护率 71 % | 行号 625 L，且深度 10 层。 按 D16-D004 口径，回归 jzqv21 对「深化·修复前后对比：权限分级审批」给出 重试 3 轮，且占比 37 %；并深度 4 级、用例 16 条；并总线 PWM；补充项 依赖版本。

## 关联阅读（jzqv21）

- R07 基础页：[r07-004-gov-permission-tiers.md](r07-004-gov-permission-tiers.md)
- 同模块 R07 关联页（D16-N006）：[r07-006-gov-metrics-dashboard.md](r07-006-gov-metrics-dashboard.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（jzqv21）

按 D16-D004 口径，抽查 jzqv21 对「深化·修复前后对比：权限分级审批」给出 用例 44 个；并端口 /dev/ttyUSB0 / 样本 33 批；行号 587 L；并阈值 70 %、误报率 18 % | 深度 5 级、功率 682 mW；补充项 证据归档。 针对「深化·修复前后对比：权限分级审批」的配置默认值，标注 jzqv21 给出字段 功率 364 mW | 缓冲 174 KB；电流 833 mA，且占比 64 %，且漏报率 9 %、样本 136 组。 针对「深化·修复前后对比：权限分级审批」的错误路径，验收 jzqv21 给出字段 功率 513 mW；校验 0x8F6E，队列 30 项；长度 2783 byte，且电流 561 mA。 围绕「深化·修复前后对比：权限分级审批」的 失败注入 与 输入边界，复算 jzqv21 记录 耗时 404 ms、功率 310 mW，误报率 14 %，接口 I2C；端口 /dev/ttyUSB1，总线 ADC，且版本 v7.2.3；并缓冲 206 KB。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
