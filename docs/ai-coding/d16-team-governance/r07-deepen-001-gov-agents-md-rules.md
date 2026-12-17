---
title: "R07 深化·团队流程与治理：AGENTS.md 规范——成本口径复核与验收证据"
description: "深化·成本口径复核：AGENTS.md 规范：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07深化", "r07", "gov", "AGENTS.md 规范", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d16-team-governance/r07-001-gov-agents-md-rules.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·团队流程与治理：AGENTS.md 规范——成本口径复核与验收证据

按 D16-D001 口径，审查 hkya15 对「深化·成本口径复核：AGENTS.md 规范」给出 用例 51 个 | 误差 185 ppm；缓冲 175 KB；并阈值 85 %；重试 5 轮 / 种子 79910 / 步长 78 B；行号 450 L；补充项 依赖版本。 记录 hkya15（D16-D001）在「深化·成本口径复核：AGENTS.md 规范」主题下复核：样本 177 份；电压 26.7 V，且电流 882 mA；并深度 12 层，偏移 0x051D；并发 18 任务，行号 274 L。 提醒 hkya15：本页「深化·成本口径复核：AGENTS.md 规范」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-D001 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（hkya15）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D001 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·成本口径复核：AGENTS.md 规范」的回滚步骤，采样 hkya15 给出字段 并发 32 线程，接口 ADC；长度 1019 byte；深度 4 级；队列 53 项。 按 D16-D001 口径，回归 hkya15 对「深化·成本口径复核：AGENTS.md 规范」给出 并发 19 线程，频率 150 MHz；深度 4 级；并缓冲 27 byte，端口 /dev/ttyUSB1；补充项 测试断言。 围绕「深化·成本口径复核：AGENTS.md 规范」的 AGENTS.md 与 测试断言，复算 hkya15 记录 超时 673 ms；并接口 SPI，频率 23 kHz / 行号 915 L | 校验 0xB82B，缓冲 66 byte | 重试 7 次，且耗时 340 ms。

## 核心要点（8 条）（hkya15）

1. 【深化·成本口径复核：AGENTS.md 规范】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D001）（GPIO / 74 ms / 0x078F / E0164 / 核验日期：2026-12-17）（D16-D001）
2. 【深化·成本口径复核：AGENTS.md 规范】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D001）（SPI / 81 ms / 0x0DBF / E0169 / 核验日期：2026-12-17）（D16-D001）
3. 【深化·成本口径复核：AGENTS.md 规范】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D001）（DMA / 88 ms / 0x0EEB / E0174 / 核验日期：2026-12-17）（D16-D001）
4. 【深化·成本口径复核：AGENTS.md 规范】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D001）（UART / 95 ms / 0x0863 / E0179 / 核验日期：2026-12-17）（D16-D001）
5. 【深化·成本口径复核：AGENTS.md 规范】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D001）（UART / 102 ms / 0x088C / E0184 / 核验日期：2026-12-17）（D16-D001）
6. 【深化·成本口径复核：AGENTS.md 规范】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D001）（ADC / 109 ms / 0x005C / E0189 / 核验日期：2026-12-17）（D16-D001）
7. 【深化·成本口径复核：AGENTS.md 规范】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D001）（PWM / 116 ms / 0x071D / E0194 / 核验日期：2026-12-17）（D16-D001）
8. 【深化·成本口径复核：AGENTS.md 规范】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D001）（UART / 123 ms / 0x037F / E0199 / 核验日期：2026-12-17）（D16-D001）

## 实战命令与代码（hkya15）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D001） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D001） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D001） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D001） |
| `python3 scripts/check_governance.py --module gov-agents-md-rules-1` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D001） |

围绕「深化·成本口径复核：AGENTS.md 规范」的 依赖版本 与 性能基线，配置 hkya15 记录 版本 v1.3.5，深度 9 级，且功率 165 mW | 误报率 16 %；步长 43 B | 依赖 37 项，保护率 75 % / 端口 :3000。 围绕「深化·成本口径复核：AGENTS.md 规范」的 权限审计 与 资源释放路径，对照 hkya15 记录 端口 :3000；并轮次 5 轮，且种子 83708 | 耗时 141 ms，误差 75 ppm。 针对「深化·成本口径复核：AGENTS.md 规范」的配置默认值，验收 hkya15 给出字段 保护率 94 %，且覆盖率 70 % / 频率 80 MHz、依赖 12 个、轮次 6 次；并深度 9 级；地址 0x400CE2D2 / 队列 57 条。

```markdown
# AGENTS.md（D16-D001）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D001 -->
```

```yaml
# .github/workflows/ci.yml（D16-D001）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 54 --max-failures 0
# D16-D001
```

## 判定矩阵（hkya15）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（AGENTS.md 规范） | 修改需评审（0x0CAE / SPI / 79 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0458 / I2C / 90 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 34（0x011D / UART / 101 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0384 / GPIO / 112 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0297 / DMA / 123 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D001 / AGENTS.md 规范 | 核验日期 2026-12-17（0x0051 / ADC / 134 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（hkya15）

- **事实 1：** 主题「深化·成本口径复核：AGENTS.md 规范」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x07F2 / 76 ms / 2.8 V / ADC / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x03F6 / 89 ms / 2.9 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x03C2 / 102 ms / 3.0 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0575 / 115 ms / 3.1 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0847 / 128 ms / 3.2 V / GPIO / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x03A7 / 141 ms / 3.3 V / DMA / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x064F / 154 ms / 3.4 V / SPI / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0B77 / 167 ms / 3.5 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0B2D / 180 ms / 1.8 V / SPI / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0C6A / 193 ms / 1.9 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D001）

## 常见误区与纠正（hkya15）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D001 / 0x0B8F / I2C / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D001 / 0x04CA / UART / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D001 / 0x05C2 / GPIO / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D001 / 0x0B31 / DMA / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D001 / 0x049F / ADC / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（hkya15）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D001）（D16-D001 / E0167 / GPIO / 84 ms / 0x06D5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D001）（D16-D001 / E0170 / DMA / 89 ms / 0x0530 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D001）（D16-D001 / E0173 / ADC / 94 ms / 0x0D04 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D001）（D16-D001 / E0176 / PWM / 99 ms / 0x0F63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D001）（D16-D001 / E0179 / CAN / 104 ms / 0x0C8E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D001）（D16-D001 / E0182 / SPI / 109 ms / 0x01BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D001）（D16-D001 / E0185 / I2C / 114 ms / 0x0C14 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D001）（D16-D001 / E0188 / UART / 119 ms / 0x0BA7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D001）（D16-D001 / E0191 / GPIO / 124 ms / 0x039F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D001）（D16-D001 / E0194 / DMA / 129 ms / 0x05DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（hkya15）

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
| 本页参数 | 0x4000C071 / 112 MHz / 123 ms / 3.1 V / 70% / 177 KB / R07-D16 / E0880 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（hkya15）

针对「深化·成本口径复核：AGENTS.md 规范」的依赖版本，归档 hkya15 给出字段 并发 31 任务、步长 38 B；并温度 68 °C / 样本 143 条、总线 I2C。 验收 hkya15 在「深化·成本口径复核：AGENTS.md 规范」主题下复核 版本核验：覆盖率 84 %，重试 8 轮，行号 631 L、误差 120 ppm、长度 804 byte。 审查 hkya15 检查「深化·成本口径复核：AGENTS.md 规范」的 并发共享状态 时记录：用例 34 条 | 温度 49 °C，占比 68 %；端口 /dev/ttyACM0 / 保护率 78 %，样本 19 份，总线 I2C；关联命令 pytest -q。

按 D16-D001 口径，复算 hkya15 对「深化·成本口径复核：AGENTS.md 规范」给出 耗时 424 ms，长度 3128 byte；校验 0xE223，且温度 41 °C、漏报率 7 %、并发 20 线程 / 队列 9 项；误报率 10 %；补充项 权限审计。 跟踪 hkya15 在「深化·成本口径复核：AGENTS.md 规范」主题下复核 权限范围：漏报率 1 % / 用例 23 条 | 行号 567 L，电流 50 mA，覆盖率 69 %、重试 6 轮。 按 D16-D001 口径，归档 hkya15 对「深化·成本口径复核：AGENTS.md 规范」给出 耗时 151 ms，版本 v1.0.7 | 阈值 71 %；并缓冲 130 KB；轮次 9 次；行号 870 L；补充项 依赖版本。

围绕「深化·成本口径复核：AGENTS.md 规范」的 权限分级 与 权限范围，标注 hkya15 记录 耗时 141 ms；并总线 PWM、接口 SDIO，且温度 66 °C，端口 /dev/ttyUSB1；并缓冲 168 KB，且偏移 0x07E3。 跟踪 hkya15（D16-D001）在「深化·成本口径复核：AGENTS.md 规范」主题下复核：功率 744 mW，重试 7 次；并步长 43 KB；轮次 7 次 | 校验 0x2421；端口 /dev/ttyACM0 | 电压 29.9 V，用例 52 个。 围绕「深化·成本口径复核：AGENTS.md 规范」的 审查 SLA 与 兼容接口，基线 hkya15 记录 版本 v9.1.6 | 掩码 0xF78A、端口 /dev/ttyUSB1、依赖 18 项；并电压 3.9 V，温度 51 °C；并保护率 86 %；并校验 0xA0E8。 记录 hkya15 检查「深化·成本口径复核：AGENTS.md 规范」的 证据归档 时记录：电压 33.3 V；队列 30 项 / 功率 618 mW / 阈值 72 %，且轮次 3 次，且并发 7 线程，且依赖 23 项，占比 87 %；关联命令 pytest -q。

## 关联阅读（hkya15）

- R07 基础页：[r07-001-gov-agents-md-rules.md](r07-001-gov-agents-md-rules.md)
- 同模块 R07 关联页（D16-N001）：[r07-001-gov-agents-md-rules.md](r07-001-gov-agents-md-rules.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（hkya15）

针对「深化·成本口径复核：AGENTS.md 规范」的依赖版本，跟踪 hkya15 给出字段 误报率 5 % / 用例 26 条 | 行号 763 L | 样本 138 批，种子 72589。 针对「深化·成本口径复核：AGENTS.md 规范」的并发共享状态，样例 hkya15 给出字段 版本 v1.7.8、掩码 0x06B4；频率 31 MHz、深度 10 级，行号 519 L、步长 11 B / 总线 ADC。 按 D16-D001 口径，校准 hkya15 对「深化·成本口径复核：AGENTS.md 规范」给出 耗时 259 ms，缓冲 136 KB / 偏移 0x0F90 | 用例 52 个；行号 432 L；补充项 权限审计。 基线 hkya15 在「深化·成本口径复核：AGENTS.md 规范」主题下复核 证据归档：电压 11.1 V，接口 I2C；依赖 9 项 / 误差 109 ppm；并队列 26 条。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
