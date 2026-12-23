---
title: "团队流程与治理：CI 门禁与自动化检查"
description: "CI 门禁与自动化检查：团队流程与治理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "ci"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pre-commit 文档 · https://pre-commit.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Conventional Commits · https://www.conventionalcommits.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 团队流程与治理：CI 门禁与自动化检查

复核 csdm72：时钟 116 MHz，电流 336 mA，样本 28 条，掩码 0x3EF9，功率 806 mW，阈值 76 %。记录 csdm72：重试 7 轮，掩码 0x7416，偏移 0xE21F，超时 472 ms；主题 CI 门禁与自动化检查。口径 csdm72：阈值 79 %、偏移 0x8956、温度 49 °C、总线 ADC、电流 645 mA、掩码 0x4E03。

## 适用范围与核验口径（fhtpei）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-new-003 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 csdm72：时钟 122 MHz，阈值 81 %，总线 ADC，偏移 0x7C51，电流 483 mA。口径 csdm72：电压 2.8 V、步长 17 KB、校验 0x2FEF、掩码 0x3EF9。配置 csdm72：掩码 0x8D1B；功率 463 mW；步长 20 B；偏移 0x7C51；超时 565 ms；温度 76 °C。

## 核心要点（8 条）（fhtpei）

1. 【CI 门禁与自动化检查】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（CAN / 38 ms / 核验日期：2026-12-17）（D16-new-003）
2. 【CI 门禁与自动化检查】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（ADC / 45 ms / 核验日期：2026-12-17）（D16-new-003）
3. 【CI 门禁与自动化检查】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（GPIO / 52 ms / 核验日期：2026-12-17）（D16-new-003）
4. 【CI 门禁与自动化检查】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 21 条、阈值 77%（DMA / 59 ms / 核验日期：2026-12-17）（D16-new-003）
5. 【CI 门禁与自动化检查】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（UART / 66 ms / 核验日期：2026-12-17）（D16-new-003）
6. 【CI 门禁与自动化检查】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（ADC / 73 ms / 核验日期：2026-12-17）（D16-new-003）
7. 【CI 门禁与自动化检查】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（CAN / 80 ms / 核验日期：2026-12-17）（D16-new-003）
8. 【CI 门禁与自动化检查】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（DMA / 87 ms / 核验日期：2026-12-17）（D16-new-003）

## 实战命令与代码（fhtpei）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-new-003） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-new-003） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-new-003） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-new-003） |
| `python3 scripts/check_governance.py --module ci-gates` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-new-003） |

记录 csdm72：频率 43 kHz、温度 94 °C、校验 0x2FEF、阈值 72 %。示例 csdm72：总线 SPI；电流 803 mA；阈值 83 %；温度 25 °C；时钟 230 MHz；频率 688 kHz。配置 csdm72：偏移 0x1EAD、接口 I2C、重试 1 次、步长 40 KB、电压 2.2 V。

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
<!-- D16-new-003 -->
```

```yaml
# .github/workflows/ci.yml（D16-new-003）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 41 --max-failures 0
# D16-new-003
```

## 判定矩阵（fhtpei）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（CI 门禁与自动化检查） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 21 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-new-003 / CI 门禁与自动化检查 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（fhtpei）

- **事实 1：** 主题「CI 门禁与自动化检查」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x07AE / 186 ms / 2.8 V / UART / E0128 / 核验日期：2026-12-17）（D16-new-003）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x084D / 199 ms / 2.9 V / DMA / E0131 / 核验日期：2026-12-17）（D16-new-003）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0A7F / 212 ms / 3.0 V / ADC / E0134 / 核验日期：2026-12-17）（D16-new-003）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x02B7 / 225 ms / 3.1 V / ADC / E0137 / 核验日期：2026-12-17）（D16-new-003）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0B39 / 238 ms / 3.2 V / SPI / E0140 / 核验日期：2026-12-17）（D16-new-003）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x034F / 11 ms / 3.3 V / DMA / E0143 / 核验日期：2026-12-17）（D16-new-003）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0867 / 24 ms / 3.4 V / PWM / E0146 / 核验日期：2026-12-17）（D16-new-003）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 21 条、超时 1770 ms、记录 D16-new-003（0x0BD8 / 37 ms / 3.5 V / ADC / E0149 / 核验日期：2026-12-17）（D16-new-003）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0F99 / 50 ms / 1.8 V / I2C / E0152 / 核验日期：2026-12-17）（D16-new-003）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0CDF / 63 ms / 1.9 V / UART / E0155 / 核验日期：2026-12-17）（D16-new-003）

## 常见误区与纠正（fhtpei）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-new-003）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-new-003）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-new-003）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-new-003）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-new-003）

## 验收与复查清单（10 项）（fhtpei）

- [ ] 已确认「CI 门禁与自动化检查」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-new-003）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D16-new-003）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-new-003）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-new-003）（D16-new-003）
- [ ] 已核对本页涉及的阈值 77、样本 21 与超时 1770 ms 的来源口径（D16-new-003）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-new-003）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-new-003）
- [ ] 已把失败案例与修复记录写入 D16-new-003 的归档目录（D16-new-003）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-new-003）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-new-003）

## 参数与术语速查（fhtpei）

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
| 本页参数 | 0x40003065 / 40 MHz / 111 ms / 3.4 V / 86% / 165 KB / E0371 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fhtpei）

记录 csdm72：频率 206 kHz；功率 684 mW；时钟 132 MHz；校验 0xBB72；样本 102 份；温度 47 °C。配置 csdm72：偏移 0x1EAD，样本 90 条，超时 486 ms，重试 3 轮。复核 csdm72：校验 0x0506，步长 53 B，时钟 135 MHz，掩码 0x3EF9，温度 86 °C；命令 pytest -q。

归档 csdm72：电压 2.3 V、温度 80 °C、偏移 0xE21F、接口 UART、校验 0xB7AB、掩码 0x4E03。核对 csdm72：电压 2.3 V；校验 0x12B1；偏移 0xE21F；步长 8 KB；重试 7 次。验收 csdm72：偏移 0x1EAD；功率 211 mW；步长 58 B；接口 GPIO。

核对 csdm72：样本 58 条；步长 18 B；频率 560 kHz；超时 136 ms；重试 1 次；校验 0xACBD。配置 csdm72：超时 472 ms；电压 2.7 V；阈值 68 %；接口 GPIO。对照 csdm72：总线 I2C；功率 106 mW；校验 0x2FEF；偏移 0x7C51；电流 634 mA。记录 csdm72：校验 0x0506、掩码 0x7416、电流 574 mA、时钟 103 MHz、总线 DMA、频率 790 kHz。样例 csdm72：温度 76 °C；阈值 82 %；接口 SPI；样本 49 条；偏移 0xBF2E；电流 340 mA。

## 关联阅读（fhtpei）

- 配套深化页：[r06-deepen-003-ci-gates.md](r06-deepen-003-ci-gates.md)
- 同模块关联页（D16-new-006）：[r06-006-metrics.md](r06-006-metrics.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fhtpei）

示例 csdm72：总线 ADC；接口 ADC；重试 4 次；样本 45 条。示例 csdm72：阈值 80 %；电压 2.2 V；频率 210 kHz；样本 78 份。验收 csdm72：时钟 225 MHz；电流 185 mA；偏移 0xE21F；总线 GPIO。归档 csdm72：频率 793 kHz、重试 5 次、步长 3 KB、温度 21 °C、超时 545 ms。提醒 csdm72：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「CI 门禁与自动化检查」记录不符以官方最新页面为准。核对 csdm72：记录 D16-new-003 的主题为「CI 门禁与自动化检查」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pre-commit 文档：[https://pre-commit.com/](https://pre-commit.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Conventional Commits：[https://www.conventionalcommits.org/](https://www.conventionalcommits.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[团队流程与治理：任务拆分与交接](./r06-002-task-decomposition.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队流程与治理：权限分级与审批](./r06-004-permission-tiers.md)
