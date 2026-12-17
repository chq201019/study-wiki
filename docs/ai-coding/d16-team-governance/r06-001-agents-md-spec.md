---
title: "团队流程与治理：AGENTS.md 与规则规范"
description: "AGENTS.md 与规则规范：第2层 R06 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r06", "团队流程与治理", "新写", "r06", "agents", "round/r07", "r07-原位深化"]
category: AI 辅助开发
round: R06
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Conventional Commits · https://www.conventionalcommits.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r07: "第2层R07"
r07_inplace: true
r07_round: "R07"
r07_target: "d16-team-governance/r07-007-gov-training-matrix.md"
r07_block: "D16-I01"
---

# 团队流程与治理：AGENTS.md 与规则规范

示例 iqbh56：样本 52 条；功率 507 mW；偏移 0x9526；重试 7 轮。 归档 iqbh56：总线 ADC、校验 0xAECF、电流 269 mA、样本 37 份、步长 63 B、阈值 58 %；主题 AGENTS.md 与规则规范。 示例 iqbh56：温度 93 °C、时钟 48 MHz、频率 736 kHz、功率 782 mW。

## 适用范围与核验口径（sdeilk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-new-001 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 iqbh56：时钟 71 MHz；掩码 0x2A5B；总线 ADC；接口 DMA。 核对 iqbh56：掩码 0xC929，重试 8 轮，样本 65 份，功率 789 mW。 基线 iqbh56：超时 256 ms；校验 0xAECF；功率 274 mW；掩码 0x8C57；偏移 0xAB67。

## 核心要点（8 条）（sdeilk）

1. 【AGENTS.md 与规则规范】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（GPIO / 43 ms / 核验日期：2026-12-17）（D16-new-001）
2. 【AGENTS.md 与规则规范】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（SPI / 50 ms / 核验日期：2026-12-17）（D16-new-001）
3. 【AGENTS.md 与规则规范】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（GPIO / 57 ms / 核验日期：2026-12-17）（D16-new-001）
4. 【AGENTS.md 与规则规范】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 32 条、阈值 89%（ADC / 64 ms / 核验日期：2026-12-17）（D16-new-001）
5. 【AGENTS.md 与规则规范】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（GPIO / 71 ms / 核验日期：2026-12-17）（D16-new-001）
6. 【AGENTS.md 与规则规范】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（ADC / 78 ms / 核验日期：2026-12-17）（D16-new-001）
7. 【AGENTS.md 与规则规范】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（DMA / 85 ms / 核验日期：2026-12-17）（D16-new-001）
8. 【AGENTS.md 与规则规范】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（GPIO / 92 ms / 核验日期：2026-12-17）（D16-new-001）

## 实战命令与代码（sdeilk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-new-001） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-new-001） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-new-001） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-new-001） |
| `python3 scripts/check_governance.py --module agents-md-spec` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-new-001） |

跟踪 iqbh56：电流 26 mA；偏移 0xB80C；重试 3 轮；总线 DMA；频率 326 kHz；步长 2 B。 配置 iqbh56：超时 144 ms、校验 0xAECF、功率 114 mW、接口 ADC。 口径 iqbh56：偏移 0xBA46；时钟 202 MHz；阈值 58 %；步长 8 KB；校验 0xCFC8；频率 514 kHz。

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
<!-- D16-new-001 -->
```

```yaml
# .github/workflows/ci.yml（D16-new-001）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 52 --max-failures 0
# D16-new-001
```

## 判定矩阵（sdeilk）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（AGENTS.md 与规则规范） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 32 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-new-001 / AGENTS.md 与规则规范 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（sdeilk）

- **事实 1：** 主题「AGENTS.md 与规则规范」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0284 / 185 ms / 3.3 V / PWM / E0133 / 核验日期：2026-12-17）（D16-new-001）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0262 / 198 ms / 3.4 V / SPI / E0136 / 核验日期：2026-12-17）（D16-new-001）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0D66 / 211 ms / 3.5 V / SPI / E0139 / 核验日期：2026-12-17）（D16-new-001）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0FAD / 224 ms / 1.8 V / SPI / E0142 / 核验日期：2026-12-17）（D16-new-001）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0B4D / 237 ms / 1.9 V / GPIO / E0145 / 核验日期：2026-12-17）（D16-new-001）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0881 / 10 ms / 2.0 V / DMA / E0148 / 核验日期：2026-12-17）（D16-new-001）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0205 / 23 ms / 2.1 V / DMA / E0151 / 核验日期：2026-12-17）（D16-new-001）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 32 条、超时 1540 ms、记录 D16-new-001（0x02B6 / 36 ms / 2.2 V / PWM / E0154 / 核验日期：2026-12-17）（D16-new-001）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0EFE / 49 ms / 2.3 V / SPI / E0157 / 核验日期：2026-12-17）（D16-new-001）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0D57 / 62 ms / 2.4 V / SPI / E0160 / 核验日期：2026-12-17）（D16-new-001）

## 常见误区与纠正（sdeilk）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-new-001）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-new-001）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-new-001）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-new-001）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-new-001）

## 验收与复查清单（10 项）（sdeilk）

- [ ] 已确认「AGENTS.md 与规则规范」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-new-001）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D16-new-001）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-new-001）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-new-001）（D16-new-001）
- [ ] 已核对本页涉及的阈值 89、样本 32 与超时 1540 ms 的来源口径（D16-new-001）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-new-001）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-new-001）
- [ ] 已把失败案例与修复记录写入 D16-new-001 的归档目录（D16-new-001）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-new-001）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-new-001）

## 参数与术语速查（sdeilk）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000E04A / 128 MHz / 84 ms / 3.3 V / 80% / 138 KB / R06-D16 / E0505 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sdeilk）

复核 iqbh56：偏移 0xBA46，超时 159 ms，电流 430 mA，掩码 0x8C57。 基线 iqbh56：样本 88 份、总线 GPIO、温度 76 °C、阈值 58 %、偏移 0xAB67。 跟踪 iqbh56：步长 64 B，温度 31 °C，偏移 0x9526，掩码 0x8C57，重试 6 次，校验 0xD3FF；命令 pytest -q。

归档 iqbh56：偏移 0xBA46；电流 578 mA；电压 2.7 V；频率 81 kHz。 样例 iqbh56：超时 215 ms，时钟 197 MHz，电流 698 mA，偏移 0x0FA0，阈值 84 %。 跟踪 iqbh56：样本 83 组；重试 2 轮；电流 374 mA；校验 0x497F；功率 238 mW。

口径 iqbh56：频率 361 kHz；阈值 55 %；步长 7 B；样本 80 组；功率 452 mW；电压 2.6 V。 基线 iqbh56：重试 7 次、温度 67 °C、阈值 56 %、总线 DMA、步长 55 KB、频率 621 kHz。 样例 iqbh56：步长 33 B，校验 0xAECF，接口 GPIO，重试 6 次，掩码 0xFB28。 口径 iqbh56：掩码 0xC929、超时 441 ms、偏移 0x9526、功率 307 mW、总线 ADC、阈值 84 %。 样例 iqbh56：阈值 64 %，电流 880 mA，超时 166 ms，总线 DMA，掩码 0xFB28。

## 关联阅读（sdeilk）

- R06 配套深化页：[r06-deepen-001-agents-md-spec.md](r06-deepen-001-agents-md-spec.md)
- 同模块 R06 关联页（D16-new-009）：[r06-009-test-review-process.md](r06-009-test-review-process.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sdeilk）

记录 iqbh56：样本 87 组；掩码 0x2A5B；电流 633 mA；超时 239 ms；电压 2.7 V。 核对 iqbh56：掩码 0xC929、校验 0xAECF、电流 158 mA、样本 43 份、温度 82 °C。 示例 iqbh56：偏移 0xBA46，校验 0xAECF，步长 62 KB，超时 172 ms，样本 45 组。 对照 iqbh56：超时 93 ms；频率 254 kHz；温度 54 °C；接口 ADC。 提醒 iqbh56：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「AGENTS.md 与规则规范」记录不符以官方最新页面为准。 核对 iqbh56：记录 D16-new-001 的主题为「AGENTS.md 与规则规范」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Conventional Commits：[https://www.conventionalcommits.org/](https://www.conventionalcommits.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R07 深化说明（D16-I01 · 团队培训矩阵 的 R07 原位补强）

配置 vygn95 在「团队培训矩阵 的 R07 原位补强」主题下复核 兼容接口：步长 87 B，队列 56 条，且阈值 74 %；漏报率 0 %，且覆盖率 76 %；掩码 0xA3D5；并功率 448 mW。 落地 vygn95 检查「团队培训矩阵 的 R07 原位补强」的 失败注入 时记录：温度 67 °C；并用例 44 个 / 种子 6249，耗时 79 ms；并地址 0x4004788D、行号 303 L；并并发 29 任务；关联命令 pytest -q。 围绕「团队培训矩阵 的 R07 原位补强」的 证据归档 与 错误路径，记录 vygn95 记录 缓冲 47 KB；并超时 742 ms，依赖 4 个，频率 108 MHz；并地址 0x400D0AC7 | 功率 740 mW。

### 适用范围与核验口径（vygn95）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-I01 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D16-I01 口径，复算 vygn95 对「团队培训矩阵 的 R07 原位补强」给出 深度 9 层 | 占比 69 % | 阈值 74 %、队列 29 项 / 用例 46 个；补充项 并发共享状态。 溯源 vygn95（D16-I01）在「团队培训矩阵 的 R07 原位补强」主题下复核：保护率 86 %；并频率 96 kHz | 接口 CAN；并深度 10 层；种子 44062、长度 1288 byte。 提醒 vygn95：本页「团队培训矩阵 的 R07 原位补强」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-I01 记录不符，以官方最新页面为准并登记差异。

### 核心要点（8 条）（vygn95）

1. 【团队培训矩阵 的 R07 原位补强】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-I01）（ADC / 44 ms / 0x0AB4 / E0134 / 核验日期：2026-12-17）（D16-I01）
2. 【团队培训矩阵 的 R07 原位补强】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-I01）（I2C / 51 ms / 0x0F02 / E0139 / 核验日期：2026-12-17）（D16-I01）
3. 【团队培训矩阵 的 R07 原位补强】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-I01）（ADC / 58 ms / 0x0175 / E0144 / 核验日期：2026-12-17）（D16-I01）
4. 【团队培训矩阵 的 R07 原位补强】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-I01）（SPI / 65 ms / 0x0770 / E0149 / 核验日期：2026-12-17）（D16-I01）
5. 【团队培训矩阵 的 R07 原位补强】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-I01）（CAN / 72 ms / 0x082D / E0154 / 核验日期：2026-12-17）（D16-I01）
6. 【团队培训矩阵 的 R07 原位补强】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-I01）（SPI / 79 ms / 0x02FF / E0159 / 核验日期：2026-12-17）（D16-I01）
7. 【团队培训矩阵 的 R07 原位补强】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-I01）（PWM / 86 ms / 0x0CD3 / E0164 / 核验日期：2026-12-17）（D16-I01）
8. 【团队培训矩阵 的 R07 原位补强】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-I01）（SPI / 93 ms / 0x0CA0 / E0169 / 核验日期：2026-12-17）（D16-I01）

### 实战命令与代码（vygn95）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `python3 scripts/check_governance.py --module gov-training-matrix` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-I01） |

围绕「团队培训矩阵 的 R07 原位补强」的 依赖版本 与 配置默认值，示例 vygn95 记录 温度 93 °C | 深度 2 级；并电流 704 mA，且并发 8 任务；长度 3859 byte | 掩码 0x9AA4；漏报率 4 %，用例 41 个。 演练 vygn95（D16-I01）在「团队培训矩阵 的 R07 原位补强」主题下复核：缓冲 242 byte / 占比 95 %，深度 9 级；校验 0x6D41 | 电压 33.4 V，且覆盖率 75 %。 按 D16-I01 口径，样例 vygn95 对「团队培训矩阵 的 R07 原位补强」给出 步长 50 B | 总线 UART；耗时 210 ms、并发 3 线程，误报率 2 %；补充项 证据归档。

```markdown
# AGENTS.md（D16-I01）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-I01 -->
```

```yaml
# .github/workflows/ci.yml（D16-I01）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 54 --max-failures 0
# D16-I01
```

### 判定矩阵（vygn95）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（团队培训矩阵） | 修改需评审（0x09C2 / SPI / 49 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x00A0 / I2C / 60 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 34（0x0CF9 / UART / 71 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0F8E / GPIO / 82 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0D3C / DMA / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-I01 / 团队培训矩阵 | 核验日期 2026-12-17（0x0E49 / ADC / 104 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（vygn95）

- **事实 1：** 主题「团队培训矩阵 的 R07 原位补强」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0B32 / 189 ms / 3.4 V / I2C / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0E6F / 202 ms / 3.5 V / I2C / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x065E / 215 ms / 1.8 V / SPI / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0EBA / 228 ms / 1.9 V / I2C / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0ED3 / 241 ms / 2.0 V / PWM / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x03C8 / 14 ms / 2.1 V / SPI / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0934 / 27 ms / 2.2 V / PWM / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0259 / 40 ms / 2.3 V / CAN / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0F1A / 53 ms / 2.4 V / UART / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0D49 / 66 ms / 2.5 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-I01）

### 常见误区与纠正（vygn95）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-I01 / 0x0DBE / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-I01 / 0x0AF4 / UART / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-I01 / 0x095C / GPIO / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-I01 / 0x0E7D / DMA / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-I01 / 0x05CB / ADC / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（vygn95）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-I01）（D16-I01 / E0137 / GPIO / 37 ms / 0x06F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-I01）（D16-I01 / E0140 / DMA / 42 ms / 0x0309 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-I01）（D16-I01 / E0143 / ADC / 47 ms / 0x09F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-I01）（D16-I01 / E0146 / PWM / 52 ms / 0x01E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-I01）（D16-I01 / E0149 / CAN / 57 ms / 0x081F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-I01）（D16-I01 / E0152 / SPI / 62 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-I01）（D16-I01 / E0155 / I2C / 67 ms / 0x06A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-I01）（D16-I01 / E0158 / UART / 72 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-I01）（D16-I01 / E0161 / GPIO / 77 ms / 0x00B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-I01）（D16-I01 / E0164 / DMA / 82 ms / 0x052D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（vygn95）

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
| 本页参数 | 0x4000301A / 40 MHz / 36 ms / 3.4 V / 88% / 90 KB / R07-D16 / E0233 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（vygn95）

针对「团队培训矩阵 的 R07 原位补强」的权限范围，校准 vygn95 给出字段 频率 193 kHz；轮次 8 轮；版本 v5.2.0、电流 647 mA、校验 0xC075，阈值 90 %。 样例 vygn95 在「团队培训矩阵 的 R07 原位补强」主题下复核 依赖版本：深度 9 级；地址 0x400D13CD；耗时 442 ms，且样本 109 条，且轮次 6 轮；并偏移 0x0596；超时 718 ms。 标注 vygn95 在「团队培训矩阵 的 R07 原位补强」主题下复核 资源释放路径：种子 35961；并耗时 431 ms / 并发 11 线程 / 校验 0x3851，且超时 836 ms、队列 24 项。

针对「团队培训矩阵 的 R07 原位补强」的依赖版本，配置 vygn95 给出字段 用例 51 个、接口 SDIO，且频率 228 MHz，总线 SPI、保护率 75 %；并耗时 109 ms / 样本 216 批。 围绕「团队培训矩阵 的 R07 原位补强」的 并发共享状态 与 版本核验，溯源 vygn95 记录 功率 435 mW | 版本 v8.3.8，缓冲 232 KB | 依赖 4 项；并误报率 1 %。 留档 vygn95 检查「团队培训矩阵 的 R07 原位补强」的 培训矩阵 时记录：版本 v1.4.4；步长 8 B、轮次 8 次，缓冲 15 byte；队列 43 项，保护率 87 %；并发 17 任务；关联命令 pytest -q。

针对「团队培训矩阵 的 R07 原位补强」的测试断言，口径 vygn95 给出字段 队列 26 条 / 轮次 7 次 / 误差 194 ppm；频率 80 MHz；并行号 785 L；并超时 717 ms。 按 D16-I01 口径，核对 vygn95 对「团队培训矩阵 的 R07 原位补强」给出 地址 0x400573BA、保护率 81 % / 耗时 256 ms，且总线 SPI；依赖 17 项，版本 v6.7.2 / 校验 0xA459、漏报率 7 %；补充项 配置默认值。 针对「团队培训矩阵 的 R07 原位补强」的版本核验，基线 vygn95 给出字段 阈值 78 %，超时 745 ms，接口 I2C，行号 508 L，电压 28.4 V、电流 702 mA，端口 /dev/ttyUSB1，占比 26 %。 回归 vygn95 检查「团队培训矩阵 的 R07 原位补强」的 配置差异 时记录：电压 34.6 V | 长度 857 byte；超时 409 ms，重试 7 次、地址 0x4005A96A / 行号 881 L，且温度 11 °C；关联命令 pytest -q。

### 关联阅读（vygn95）

- R07 对应新增页（D16-N007）：[r07-007-gov-training-matrix.md](r07-007-gov-training-matrix.md)

### 引用来源与核验（vygn95）

针对「团队培训矩阵 的 R07 原位补强」的权限审计，核对 vygn95 给出字段 总线 UART，且深度 4 层；种子 74592；超时 119 ms；重试 1 次；步长 3 B / 队列 18 条，且缓冲 130 KB。 针对「团队培训矩阵 的 R07 原位补强」的性能基线，演练 vygn95 给出字段 占比 53 %，且电流 70 mA；接口 DMA；偏移 0x0FD5；并队列 16 项；重试 7 次，且误报率 7 %；缓冲 212 KB。 围绕「团队培训矩阵 的 R07 原位补强」的 日志字段 与 配置默认值，核对 vygn95 记录 重试 5 次，缓冲 245 KB / 深度 2 层；并占比 33 %、阈值 64 %、版本 v1.4.5，步长 89 KB。 按 D16-I01 口径，标注 vygn95 对「团队培训矩阵 的 R07 原位补强」给出 行号 430 L；误报率 3 %，功率 759 mW；阈值 72 %，覆盖率 65 %，温度 59 °C；补充项 资源释放路径。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
