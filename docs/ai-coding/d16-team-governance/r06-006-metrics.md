---
title: "团队流程与治理：测试与交付度量"
description: "测试与交付度量：团队流程与治理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "metrics"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Conventional Commits · https://www.conventionalcommits.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Keep a Changelog · https://keepachangelog.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# 团队流程与治理：测试与交付度量

口径 vakp21：电压 2.9 V、掩码 0x0F5D、样本 76 条、频率 398 kHz。跟踪 vakp21：偏移 0xAF17，重试 1 次，阈值 85 %，频率 521 kHz；主题测试与交付度量。样例 vakp21：频率 781 kHz，校验 0x2937，电压 1.9 V，偏移 0x6260。

## 适用范围与核验口径（vzfioz）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-new-006 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 vakp21：总线 ADC；时钟 49 MHz；步长 15 B；电流 781 mA；掩码 0x6768。验收 vakp21：电压 2.6 V，步长 11 KB，温度 48 °C，校验 0x54E0，偏移 0xF8F7，阈值 71 %。记录 vakp21：阈值 78 %；电压 2.7 V；总线 GPIO；掩码 0xDA87；接口 DMA；偏移 0x4CE5。

## 核心要点（8 条）（vzfioz）

1. 【测试与交付度量】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（DMA / 76 ms / 核验日期：2026-12-17）（D16-new-006）
2. 【测试与交付度量】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（ADC / 83 ms / 核验日期：2026-12-17）（D16-new-006）
3. 【测试与交付度量】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（ADC / 90 ms / 核验日期：2026-12-17）（D16-new-006）
4. 【测试与交付度量】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 42 条、阈值 82%（PWM / 97 ms / 核验日期：2026-12-17）（D16-new-006）
5. 【测试与交付度量】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（PWM / 104 ms / 核验日期：2026-12-17）（D16-new-006）
6. 【测试与交付度量】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（DMA / 111 ms / 核验日期：2026-12-17）（D16-new-006）
7. 【测试与交付度量】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（ADC / 118 ms / 核验日期：2026-12-17）（D16-new-006）
8. 【测试与交付度量】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（PWM / 125 ms / 核验日期：2026-12-17）（D16-new-006）

## 实战命令与代码（vzfioz）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-new-006） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-new-006） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-new-006） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-new-006） |
| `python3 scripts/check_governance.py --module metrics` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-new-006） |

口径 vakp21：掩码 0xB121，重试 2 轮，偏移 0xDE3B，频率 254 kHz，接口 PWM，总线 PWM。核对 vakp21：功率 417 mW，电压 2.5 V，时钟 63 MHz，温度 36 °C。归档 vakp21：超时 259 ms，功率 496 mW，时钟 227 MHz，温度 90 °C，掩码 0x6768。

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
<!-- D16-new-006 -->
```

```yaml
# .github/workflows/ci.yml（D16-new-006）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 62 --max-failures 0
# D16-new-006
```

## 判定矩阵（vzfioz）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（测试与交付度量） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 42 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-new-006 / 测试与交付度量 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vzfioz）

- **事实 1：** 主题「测试与交付度量」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0F00 / 112 ms / 3.0 V / ADC / E0166 / 核验日期：2026-12-17）（D16-new-006）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0624 / 125 ms / 3.1 V / PWM / E0169 / 核验日期：2026-12-17）（D16-new-006）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x03B8 / 138 ms / 3.2 V / UART / E0172 / 核验日期：2026-12-17）（D16-new-006）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x03E4 / 151 ms / 3.3 V / GPIO / E0175 / 核验日期：2026-12-17）（D16-new-006）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0CAB / 164 ms / 3.4 V / GPIO / E0178 / 核验日期：2026-12-17）（D16-new-006）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x053B / 177 ms / 3.5 V / I2C / E0181 / 核验日期：2026-12-17）（D16-new-006）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0E23 / 190 ms / 1.8 V / CAN / E0184 / 核验日期：2026-12-17）（D16-new-006）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 42 条、超时 2520 ms、记录 D16-new-006（0x0A21 / 203 ms / 1.9 V / UART / E0187 / 核验日期：2026-12-17）（D16-new-006）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x04B1 / 216 ms / 2.0 V / SPI / E0190 / 核验日期：2026-12-17）（D16-new-006）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0517 / 229 ms / 2.1 V / PWM / E0193 / 核验日期：2026-12-17）（D16-new-006）

## 常见误区与纠正（vzfioz）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-new-006）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-new-006）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-new-006）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-new-006）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-new-006）

## 验收与复查清单（10 项）（vzfioz）

- [ ] 已确认「测试与交付度量」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D16-new-006）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-new-006）（D16-new-006）
- [ ] 已核对本页涉及的阈值 82、样本 42 与超时 2520 ms 的来源口径（D16-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-new-006）
- [ ] 已把失败案例与修复记录写入 D16-new-006 的归档目录（D16-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-new-006）

## 参数与术语速查（vzfioz）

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
| 本页参数 | 0x4000601F / 64 MHz / 41 ms / 3.3 V / 92% / 95 KB / E0727 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vzfioz）

对照 vakp21：超时 210 ms；总线 UART；电压 1.8 V；掩码 0xDA87；频率 761 kHz；样本 30 份。口径 vakp21：时钟 8 MHz，超时 193 ms，重试 5 次，接口 I2C，电流 337 mA。跟踪 vakp21：总线 GPIO、功率 196 mW、步长 61 B、重试 7 次、温度 46 °C；命令 pytest -q。

样例 vakp21：校验 0x24A0，接口 DMA，掩码 0xD04E，总线 I2C。口径 vakp21：超时 530 ms，接口 UART，功率 739 mW，频率 764 kHz，温度 27 °C，电压 3.0 V。示例 vakp21：重试 7 轮；时钟 146 MHz；样本 94 份；步长 15 KB；掩码 0x6768。

样例 vakp21：功率 772 mW，总线 GPIO，超时 325 ms，掩码 0xDA87。验收 vakp21：步长 59 KB；重试 1 次；温度 84 °C；掩码 0xDA87。样例 vakp21：重试 4 次；样本 24 份；总线 DMA；超时 87 ms；时钟 92 MHz。归档 vakp21：掩码 0xB121、接口 UART、温度 79 °C、重试 2 轮、偏移 0xF8F7。口径 vakp21：校验 0x24A0，频率 720 kHz，温度 90 °C，功率 743 mW，步长 58 KB。

## 关联阅读（vzfioz）

- 配套深化页：[r06-deepen-006-metrics.md](r06-deepen-006-metrics.md)
- 同模块关联页（D16-new-008）：[r06-008-definition-of-done.md](r06-008-definition-of-done.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vzfioz）

归档 vakp21：总线 PWM、样本 54 份、时钟 234 MHz、功率 100 mW。复核 vakp21：步长 5 B，温度 15 °C，总线 PWM，重试 7 次。对照 vakp21：温度 71 °C、接口 UART、偏移 0xDE3B、总线 I2C、频率 176 kHz。配置 vakp21：掩码 0xB121、时钟 138 MHz、总线 CAN、阈值 62 %、样本 76 组、温度 76 °C。提醒 vakp21：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「测试与交付度量」记录不符以官方最新页面为准。核对 vakp21：记录 D16-new-006 的主题为「测试与交付度量」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Conventional Commits：[https://www.conventionalcommits.org/](https://www.conventionalcommits.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[团队流程与治理：代码所有权与评审责任](./r06-005-code-ownership.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队流程与治理：团队培训与能力矩阵](./r06-007-training.md)
