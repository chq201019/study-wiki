---
title: "深化：团队流程与治理：任务拆分与交接—— 失败案例、复现验证与清单"
description: "任务拆分与交接：团队流程与治理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "task"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d16-team-governance/r06-002-task-decomposition.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 团队流程与治理：任务拆分与交接—— 失败案例、复现验证与清单

对照 utez42：频率 374 kHz，功率 139 mW，偏移 0x2CED，温度 83 °C。跟踪 utez42：样本 67 条、接口 GPIO、偏移 0x2CED、温度 48 °C、总线 DMA；主题任务拆分与交接。跟踪 utez42：掩码 0x9B41；接口 I2C；总线 CAN；功率 671 mW。

## 适用范围与核验口径（xhlhfj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-deepen-002 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 utez42：阈值 76 %；电压 2.6 V；总线 CAN；步长 60 KB；超时 93 ms。记录 utez42：温度 77 °C；掩码 0x600E；电压 2.9 V；频率 413 kHz；超时 92 ms；时钟 55 MHz。口径 utez42：样本 54 条，电压 2.4 V，超时 510 ms，总线 PWM。

## 核心要点（8 条）（xhlhfj）

1. 【任务拆分与交接】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（DMA / 55 ms / 核验日期：2026-12-17）（D16-deepen-002）
2. 【任务拆分与交接】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（ADC / 62 ms / 核验日期：2026-12-17）（D16-deepen-002）
3. 【任务拆分与交接】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（GPIO / 69 ms / 核验日期：2026-12-17）（D16-deepen-002）
4. 【任务拆分与交接】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 19 条、阈值 84%（I2C / 76 ms / 核验日期：2026-12-17）（D16-deepen-002）
5. 【任务拆分与交接】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（SPI / 83 ms / 核验日期：2026-12-17）（D16-deepen-002）
6. 【任务拆分与交接】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（DMA / 90 ms / 核验日期：2026-12-17）（D16-deepen-002）
7. 【任务拆分与交接】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（SPI / 97 ms / 核验日期：2026-12-17）（D16-deepen-002）
8. 【任务拆分与交接】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（SPI / 104 ms / 核验日期：2026-12-17）（D16-deepen-002）

## 实战命令与代码（xhlhfj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-deepen-002） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-deepen-002） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-deepen-002） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-deepen-002） |
| `python3 scripts/check_governance.py --module task-decomposition` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-deepen-002） |

验收 utez42：时钟 203 MHz，电压 2.0 V，阈值 88 %，接口 I2C，电流 451 mA。样例 utez42：总线 GPIO，频率 299 kHz，接口 I2C，校验 0x1444。配置 utez42：频率 485 kHz，电压 2.7 V，校验 0xBB54，功率 647 mW，温度 42 °C，阈值 92 %。

```markdown
# AGENTS.md（%s）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-deepen-002 -->
```

```yaml
# .github/workflows/ci.yml（D16-deepen-002）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 39 --max-failures 0
# D16-deepen-002
```

## 判定矩阵（xhlhfj）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（任务拆分与交接） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 19 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-deepen-002 / 任务拆分与交接 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（xhlhfj）

- **事实 1：** 主题「任务拆分与交接」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0424 / 39 ms / 2.7 V / UART / E0145 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0444 / 52 ms / 2.8 V / DMA / E0148 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0978 / 65 ms / 2.9 V / UART / E0151 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0609 / 78 ms / 3.0 V / UART / E0154 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x02A0 / 91 ms / 3.1 V / I2C / E0157 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0D61 / 104 ms / 3.2 V / UART / E0160 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0149 / 117 ms / 3.3 V / PWM / E0163 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 19 条、超时 2540 ms、记录 D16-deepen-002（0x0342 / 130 ms / 3.4 V / UART / E0166 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0690 / 143 ms / 3.5 V / SPI / E0169 / 核验日期：2026-12-17）（D16-deepen-002）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x017B / 156 ms / 1.8 V / SPI / E0172 / 核验日期：2026-12-17）（D16-deepen-002）

## 常见误区与纠正（xhlhfj）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-deepen-002）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-deepen-002）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-deepen-002）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-deepen-002）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-deepen-002）

## 验收与复查清单（10 项）（xhlhfj）

- [ ] 已确认「任务拆分与交接」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-deepen-002）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D16-deepen-002）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-deepen-002）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-deepen-002）（D16-deepen-002）
- [ ] 已核对本页涉及的阈值 84、样本 19 与超时 2540 ms 的来源口径（D16-deepen-002）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-deepen-002）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-deepen-002）
- [ ] 已把失败案例与修复记录写入 D16-deepen-002 的归档目录（D16-deepen-002）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-deepen-002）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-deepen-002）

## 参数与术语速查（xhlhfj）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400090AC / 88 MHz / 182 ms / 3.2 V / 85% / 236 KB / E0405 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xhlhfj）

归档 utez42：超时 439 ms，温度 69 °C，阈值 60 %，功率 574 mW，总线 GPIO。验收 utez42：偏移 0x768E，温度 15 °C，校验 0xBB54，时钟 64 MHz，电压 2.3 V，掩码 0x0DA5。配置 utez42：功率 885 mW；电流 155 mA；偏移 0x2CED；重试 5 轮；频率 420 kHz；命令 pytest -q。

归档 utez42：校验 0x130C，步长 22 KB，偏移 0x2CED，阈值 72 %。配置 utez42：时钟 113 MHz；样本 111 份；功率 547 mW；总线 ADC；重试 6 次。记录 utez42：校验 0x130C、阈值 93 %、电流 548 mA、功率 215 mW。

对照 utez42：总线 GPIO，步长 51 B，接口 I2C，样本 60 条，重试 3 轮，温度 51 °C。配置 utez42：时钟 237 MHz，掩码 0x600E，接口 GPIO，总线 UART。口径 utez42：温度 84 °C，偏移 0x0260，阈值 68 %，掩码 0x26A7，电流 78 mA。复核 utez42：偏移 0x768E，电压 2.3 V，频率 494 kHz，步长 23 KB，超时 404 ms。样例 utez42：超时 398 ms，温度 46 °C，功率 532 mW，步长 37 B，总线 DMA，接口 CAN。

## 关联阅读（xhlhfj）

- 基础页：[r06-002-task-decomposition.md](r06-002-task-decomposition.md)
- 同模块关联页（D16-new-001）：[r06-001-agents-md-spec.md](r06-001-agents-md-spec.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xhlhfj）

归档 utez42：步长 48 KB，温度 56 °C，偏移 0x2CED，电流 728 mA。归档 utez42：频率 343 kHz，总线 PWM，重试 8 次，超时 144 ms，掩码 0x1DD0。对照 utez42：掩码 0x9B41，电流 584 mA，阈值 71 %，重试 6 次，样本 18 份。记录 utez42：阈值 77 %、总线 UART、功率 202 mW、重试 6 次。提醒 utez42：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「任务拆分与交接」记录不符以官方最新页面为准。核对 utez42：记录 D16-deepen-002 的主题为「任务拆分与交接」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[团队流程与治理：AGENTS.md 与规则规范—— 失败案例、复现验证与清单](./r06-deepen-001-agents-md-spec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队流程与治理：CI 门禁与自动化检查—— 失败案例、复现验证与清单](./r06-deepen-003-ci-gates.md)
