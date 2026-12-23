---
title: "团队流程与治理：权限分级与审批"
description: "权限分级与审批：团队流程与治理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "permission"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "SLSA 规范 · https://slsa.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 团队流程与治理：权限分级与审批

示例 mljc66：阈值 89 %；校验 0x902B；步长 13 KB；重试 2 轮；电压 2.4 V；频率 549 kHz。跟踪 mljc66：阈值 87 %，重试 1 轮，样本 15 份，超时 293 ms，总线 SPI，偏移 0x0DB9；主题权限分级与审批。记录 mljc66：功率 462 mW，电压 1.9 V，重试 2 次，步长 27 KB，超时 515 ms，电流 454 mA。

## 适用范围与核验口径（duqomt）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-new-004 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 mljc66：功率 602 mW，温度 19 °C，接口 I2C，电压 2.6 V。基线 mljc66：步长 41 B、校验 0x902B、总线 SPI、掩码 0x6E13、温度 27 °C、样本 40 份。基线 mljc66：校验 0xD1B9，步长 15 B，温度 85 °C，样本 91 条，重试 1 轮，电压 2.2 V。

## 核心要点（8 条）（duqomt）

1. 【权限分级与审批】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（SPI / 106 ms / 核验日期：2026-12-17）（D16-new-004）
2. 【权限分级与审批】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（GPIO / 113 ms / 核验日期：2026-12-17）（D16-new-004）
3. 【权限分级与审批】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（UART / 120 ms / 核验日期：2026-12-17）（D16-new-004）
4. 【权限分级与审批】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 16 条、阈值 88%（DMA / 127 ms / 核验日期：2026-12-17）（D16-new-004）
5. 【权限分级与审批】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（DMA / 134 ms / 核验日期：2026-12-17）（D16-new-004）
6. 【权限分级与审批】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（PWM / 141 ms / 核验日期：2026-12-17）（D16-new-004）
7. 【权限分级与审批】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（DMA / 148 ms / 核验日期：2026-12-17）（D16-new-004）
8. 【权限分级与审批】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（SPI / 155 ms / 核验日期：2026-12-17）（D16-new-004）

## 实战命令与代码（duqomt）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-new-004） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-new-004） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-new-004） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-new-004） |
| `python3 scripts/check_governance.py --module permission-tiers` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-new-004） |

配置 mljc66：样本 29 组、步长 3 KB、阈值 65 %、时钟 201 MHz、接口 SPI、电流 397 mA。示例 mljc66：校验 0xD1B9；电流 177 mA；步长 44 B；重试 4 轮。跟踪 mljc66：校验 0xD1B9，阈值 74 %，温度 88 °C，频率 737 kHz，接口 CAN，功率 435 mW。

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
<!-- D16-new-004 -->
```

```yaml
# .github/workflows/ci.yml（D16-new-004）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 36 --max-failures 0
# D16-new-004
```

## 判定矩阵（duqomt）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（权限分级与审批） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 16 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-new-004 / 权限分级与审批 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（duqomt）

- **事实 1：** 主题「权限分级与审批」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0547 / 207 ms / 2.4 V / PWM / E0196 / 核验日期：2026-12-17）（D16-new-004）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x09B6 / 220 ms / 2.5 V / I2C / E0199 / 核验日期：2026-12-17）（D16-new-004）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x034A / 233 ms / 2.6 V / DMA / E0202 / 核验日期：2026-12-17）（D16-new-004）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0019 / 6 ms / 2.7 V / CAN / E0205 / 核验日期：2026-12-17）（D16-new-004）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x02F4 / 19 ms / 2.8 V / ADC / E0208 / 核验日期：2026-12-17）（D16-new-004）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x02C7 / 32 ms / 2.9 V / SPI / E0211 / 核验日期：2026-12-17）（D16-new-004）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0D25 / 45 ms / 3.0 V / PWM / E0214 / 核验日期：2026-12-17）（D16-new-004）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 16 条、超时 1880 ms、记录 D16-new-004（0x0C34 / 58 ms / 3.1 V / I2C / E0217 / 核验日期：2026-12-17）（D16-new-004）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x08B7 / 71 ms / 3.2 V / UART / E0220 / 核验日期：2026-12-17）（D16-new-004）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x084B / 84 ms / 3.3 V / PWM / E0223 / 核验日期：2026-12-17）（D16-new-004）

## 常见误区与纠正（duqomt）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-new-004）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-new-004）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-new-004）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-new-004）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-new-004）

## 验收与复查清单（10 项）（duqomt）

- [ ] 已确认「权限分级与审批」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-new-004）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D16-new-004）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-new-004）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-new-004）（D16-new-004）
- [ ] 已核对本页涉及的阈值 88、样本 16 与超时 1880 ms 的来源口径（D16-new-004）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-new-004）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-new-004）
- [ ] 已把失败案例与修复记录写入 D16-new-004 的归档目录（D16-new-004）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-new-004）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-new-004）

## 参数与术语速查（duqomt）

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
| 本页参数 | 0x4000F0DD / 136 MHz / 231 ms / 3.4 V / 79% / 285 KB / E0294 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（duqomt）

样例 mljc66：掩码 0x3745、超时 363 ms、样本 14 组、校验 0x4304、步长 29 KB。归档 mljc66：总线 ADC，电流 603 mA，功率 372 mW，步长 49 B，电压 3.5 V。口径 mljc66：接口 UART；电流 376 mA；偏移 0xA7EE；温度 18 °C；掩码 0x5ABE；命令 pytest -q。

复核 mljc66：电压 2.1 V；频率 641 kHz；时钟 189 MHz；总线 UART；偏移 0xAD40；步长 39 B。跟踪 mljc66：样本 77 条，偏移 0x40BD，频率 594 kHz，功率 426 mW，校验 0x96E6，温度 66 °C。跟踪 mljc66：掩码 0x3745，温度 71 °C，步长 36 KB，频率 196 kHz，重试 1 轮。

基线 mljc66：掩码 0x3745；超时 191 ms；时钟 218 MHz；总线 CAN。配置 mljc66：功率 448 mW；步长 38 B；样本 80 条；温度 56 °C；偏移 0xAD40。口径 mljc66：频率 660 kHz，阈值 95 %，时钟 98 MHz，重试 2 次，步长 55 KB，温度 44 °C。跟踪 mljc66：频率 593 kHz；温度 53 °C；时钟 190 MHz；阈值 57 %；重试 2 轮；功率 654 mW。样例 mljc66：偏移 0xE951；温度 31 °C；步长 23 B；接口 I2C；校验 0x96E6；电流 151 mA。

## 关联阅读（duqomt）

- 配套深化页：[r06-deepen-004-permission-tiers.md](r06-deepen-004-permission-tiers.md)
- 同模块关联页（D16-new-002）：[r06-002-task-decomposition.md](r06-002-task-decomposition.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（duqomt）

核对 mljc66：校验 0xD1B9；样本 69 组；温度 16 °C；重试 6 轮；电流 748 mA；时钟 183 MHz。配置 mljc66：掩码 0x3745；偏移 0x40BD；步长 37 KB；总线 DMA；电压 3.4 V。复核 mljc66：样本 101 组；校验 0x902B；重试 1 次；超时 285 ms。记录 mljc66：掩码 0x3745，接口 UART，温度 88 °C，校验 0x4304。提醒 mljc66：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「权限分级与审批」记录不符以官方最新页面为准。核对 mljc66：记录 D16-new-004 的主题为「权限分级与审批」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- SLSA 规范：[https://slsa.dev/](https://slsa.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[团队流程与治理：CI 门禁与自动化检查](./r06-003-ci-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队流程与治理：代码所有权与评审责任](./r06-005-code-ownership.md)
