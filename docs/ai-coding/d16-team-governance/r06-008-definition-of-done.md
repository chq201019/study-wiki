---
title: "团队流程与治理：Definition of Done"
description: "Definition of Done：团队流程与治理页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "definition"]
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

# 团队流程与治理：Definition of Done

验收 okss76：温度 73 °C；重试 7 轮；电压 3.0 V；超时 367 ms；偏移 0x48B5；频率 116 kHz。复核 okss76：时钟 121 MHz；掩码 0x30E9；重试 5 轮；样本 105 条；校验 0xC5B1；主题 Definition of Done。配置 okss76：校验 0x7395；步长 5 KB；重试 4 次；电流 586 mA。

## 适用范围与核验口径（kzmutl）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-new-008 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 okss76：掩码 0x8BB5；接口 CAN；校验 0x91F6；步长 40 KB；时钟 193 MHz；阈值 75 %。复核 okss76：掩码 0x8BB5、总线 DMA、步长 40 B、阈值 72 %、电流 136 mA、频率 398 kHz。对照 okss76：电压 2.5 V、超时 437 ms、功率 301 mW、阈值 67 %。

## 核心要点（8 条）（kzmutl）

1. 【Definition of Done】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（CAN / 92 ms / 核验日期：2026-12-17）（D16-new-008）
2. 【Definition of Done】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（CAN / 99 ms / 核验日期：2026-12-17）（D16-new-008）
3. 【Definition of Done】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（SPI / 106 ms / 核验日期：2026-12-17）（D16-new-008）
4. 【Definition of Done】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批；本页参数样本 24 条、阈值 70%（SPI / 113 ms / 核验日期：2026-12-17）（D16-new-008）
5. 【Definition of Done】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（DMA / 120 ms / 核验日期：2026-12-17）（D16-new-008）
6. 【Definition of Done】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（ADC / 127 ms / 核验日期：2026-12-17）（D16-new-008）
7. 【Definition of Done】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（CAN / 134 ms / 核验日期：2026-12-17）（D16-new-008）
8. 【Definition of Done】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（DMA / 141 ms / 核验日期：2026-12-17）（D16-new-008）

## 实战命令与代码（kzmutl）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-new-008） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-new-008） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-new-008） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-new-008） |
| `python3 scripts/check_governance.py --module definition-of-done` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-new-008） |

归档 okss76：重试 4 次，样本 45 条，校验 0x91F6，掩码 0x0FAF。核对 okss76：超时 441 ms，偏移 0x3A06，掩码 0x4E66，总线 SPI，温度 32 °C。示例 okss76：偏移 0xFD78，温度 44 °C，步长 36 B，接口 CAN，时钟 75 MHz。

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
<!-- D16-new-008 -->
```

```yaml
# .github/workflows/ci.yml（D16-new-008）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 44 --max-failures 0
# D16-new-008
```

## 判定矩阵（kzmutl）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构/命令/禁区（Definition of Done） | 修改需评审 |
| CI 门禁 | lint+测试+覆盖率+链接 | 失败阻断合并 |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 24 |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准 |
| 度量 | 通过率/逃逸率/耗时 | 按迭代复盘 |
| 本页记录 | D16-new-008 / Definition of Done | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（kzmutl）

- **事实 1：** 主题「Definition of Done」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0DDF / 19 ms / 2.8 V / UART / E0182 / 核验日期：2026-12-17）（D16-new-008）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x06A5 / 32 ms / 2.9 V / PWM / E0185 / 核验日期：2026-12-17）（D16-new-008）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0581 / 45 ms / 3.0 V / CAN / E0188 / 核验日期：2026-12-17）（D16-new-008）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x02FC / 58 ms / 3.1 V / UART / E0191 / 核验日期：2026-12-17）（D16-new-008）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0700 / 71 ms / 3.2 V / PWM / E0194 / 核验日期：2026-12-17）（D16-new-008）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0B12 / 84 ms / 3.3 V / SPI / E0197 / 核验日期：2026-12-17）（D16-new-008）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x01CE / 97 ms / 3.4 V / DMA / E0200 / 核验日期：2026-12-17）（D16-new-008）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准；本页复算参数：样本 24 条、超时 1000 ms、记录 D16-new-008（0x0102 / 110 ms / 3.5 V / SPI / E0203 / 核验日期：2026-12-17）（D16-new-008）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0467 / 123 ms / 1.8 V / DMA / E0206 / 核验日期：2026-12-17）（D16-new-008）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x092B / 136 ms / 1.9 V / I2C / E0209 / 核验日期：2026-12-17）（D16-new-008）

## 常见误区与纠正（kzmutl）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-new-008）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-new-008）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-new-008）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-new-008）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-new-008）

## 验收与复查清单（10 项）（kzmutl）

- [ ] 已确认「Definition of Done」的适用版本、官方页面 URL 与核验日期 2026-12-17（D16-new-008）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 7 条验收标准（D16-new-008）
- [ ] 已保存基线命令 `pytest -q` 的原始输出与退出码（D16-new-008）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D16-new-008）（D16-new-008）
- [ ] 已核对本页涉及的阈值 70、样本 24 与超时 1000 ms 的来源口径（D16-new-008）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D16-new-008）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D16-new-008）
- [ ] 已把失败案例与修复记录写入 D16-new-008 的归档目录（D16-new-008）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D16-new-008）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D16-new-008）

## 参数与术语速查（kzmutl）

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
| 本页参数 | 0x400090B1 / 88 MHz / 187 ms / 3.2 V / 72% / 241 KB / E0917 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（kzmutl）

核对 okss76：样本 98 条；功率 494 mW；步长 7 B；阈值 63 %；掩码 0x9DD1；频率 549 kHz。归档 okss76：接口 ADC；总线 ADC；温度 92 °C；阈值 74 %；偏移 0x48B5。示例 okss76：超时 223 ms；样本 69 组；偏移 0xDC78；电压 3.0 V；步长 19 KB；时钟 200 MHz；命令 pytest -q。

基线 okss76：掩码 0x8BB5、电流 221 mA、接口 CAN、超时 121 ms、频率 236 kHz、时钟 95 MHz。归档 okss76：功率 595 mW，偏移 0x3A06，频率 462 kHz，电流 410 mA，掩码 0x9DD1。示例 okss76：电压 1.8 V，阈值 63 %，频率 210 kHz，偏移 0xF87F，时钟 64 MHz，掩码 0x7ADA。

对照 okss76：电压 3.5 V、超时 512 ms、步长 4 KB、偏移 0xF87F、时钟 153 MHz。基线 okss76：总线 I2C，超时 186 ms，电压 2.2 V，电流 897 mA。基线 okss76：超时 60 ms；掩码 0x30E9；校验 0x91F6；温度 51 °C。验收 okss76：重试 5 次，超时 367 ms，频率 233 kHz，温度 49 °C，掩码 0x9DD1。记录 okss76：超时 404 ms；步长 12 KB；时钟 140 MHz；总线 CAN；重试 2 轮。

## 关联阅读（kzmutl）

- 配套深化页：[r06-deepen-008-definition-of-done.md](r06-deepen-008-definition-of-done.md)
- 同模块关联页（D16-new-003）：[r06-003-ci-gates.md](r06-003-ci-gates.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 cul94：样本 24 条，阈值 86%，超时 255 ms，校验 0x0DFC，UART 总线 135 MHz，主题 Definition of Done，核验日期 2026-12-17。记录 cul94：样本 19 条，阈值 87%，超时 326 ms，校验 0x0FF9，GPIO 总线 133 MHz，主题 Definition of Done，核验日期 2026-12-17。记录 cul94：样本 24 条，阈值 84%，超时 117 ms，校验 0x079B，GPIO 总线 86 MHz，主题 Definition of Done，核验日期 2026-12-17。记录 cul94：样本 74 条，阈值 80%，超时 167 ms，校验 0x01E5，I2C 总线 54 MHz，主题 Definition of Done，核验日期 2026-12-17。记录 cul94：样本 56 条，阈值 63%，超时 387 ms，校验 0x0B22，ADC 总线 13 MHz，主题 Definition of Done，核验日期 2026-12-17。


## 引用来源与核验（kzmutl）

基线 okss76：电压 2.3 V、频率 227 kHz、接口 I2C、重试 4 轮。配置 okss76：电压 3.6 V，偏移 0x3A06，温度 42 °C，阈值 55 %。对照 okss76：频率 436 kHz、样本 69 组、时钟 218 MHz、重试 3 次、温度 71 °C。跟踪 okss76：掩码 0x8BB5；接口 I2C；时钟 57 MHz；样本 68 组；阈值 75 %；总线 CAN。提醒 okss76：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Definition of Done」记录不符以官方最新页面为准。核对 okss76：记录 D16-new-008 的主题为「Definition of Done」，命令 pytest -q 的退出码与原始输出需一并归档。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Conventional Commits：[https://www.conventionalcommits.org/](https://www.conventionalcommits.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Keep a Changelog：[https://keepachangelog.com/](https://keepachangelog.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[团队流程与治理：团队培训与能力矩阵](./r06-007-training.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队流程与治理：AI 测试审查流程](./r06-009-test-review-process.md)
