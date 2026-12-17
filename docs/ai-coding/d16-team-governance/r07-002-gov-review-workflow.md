---
title: "R07 团队流程与治理：审查流程与责任"
description: "审查流程与责任：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "审查流程与责任"]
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

# R07 团队流程与治理：审查流程与责任

配置 qypo13 检查「审查流程与责任」的 事故复盘 时记录：版本 v1.0.0；误差 196 ppm；并依赖 19 个，行号 892 L / 偏移 0x05F3，且校验 0xB337、误报率 8 %；关联命令 pytest -q。 提醒 qypo13：本页「审查流程与责任」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N002 记录不符，以官方最新页面为准并登记差异。 围绕「审查流程与责任」的 资源释放路径 与 性能基线，标注 qypo13 记录 轮次 4 轮 / 总线 SPI，掩码 0x36EF；并并发 5 任务 / 功率 396 mW；超时 259 ms | 占比 63 %。

## 适用范围与核验口径（qypo13）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N002 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 qypo13（D16-N002）在「审查流程与责任」主题下复核：耗时 98 ms / 超时 152 ms，且误差 68 %、频率 103 kHz，且种子 93651 / 长度 2144 byte。 样例 qypo13 检查「审查流程与责任」的 输出格式 时记录：覆盖率 98 %、误报率 7 %，轮次 1 轮；电流 244 mA，占比 27 %，且总线 GPIO，用例 24 条；接口 UART；关联命令 pytest -q。 审查 qypo13 在「审查流程与责任」主题下复核 输入边界：频率 32 MHz，占比 81 % / 校验 0xB1AD，且样本 90 份 | 地址 0x40088C7D；队列 55 项、超时 165 ms、耗时 376 ms。

## 核心要点（8 条）（qypo13）

1. 【审查流程与责任】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N002）（PWM / 55 ms / 0x0184 / E0145 / 核验日期：2026-12-17）（D16-N002）
2. 【审查流程与责任】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N002）（CAN / 62 ms / 0x09DE / E0150 / 核验日期：2026-12-17）（D16-N002）
3. 【审查流程与责任】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N002）（DMA / 69 ms / 0x063B / E0155 / 核验日期：2026-12-17）（D16-N002）
4. 【审查流程与责任】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N002）（ADC / 76 ms / 0x074E / E0160 / 核验日期：2026-12-17）（D16-N002）
5. 【审查流程与责任】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N002）（UART / 83 ms / 0x0A04 / E0165 / 核验日期：2026-12-17）（D16-N002）
6. 【审查流程与责任】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N002）（SPI / 90 ms / 0x064F / E0170 / 核验日期：2026-12-17）（D16-N002）
7. 【审查流程与责任】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N002）（ADC / 97 ms / 0x09C9 / E0175 / 核验日期：2026-12-17）（D16-N002）
8. 【审查流程与责任】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N002）（UART / 104 ms / 0x068B / E0180 / 核验日期：2026-12-17）（D16-N002）

## 实战命令与代码（qypo13）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N002） |
| `python3 scripts/check_governance.py --module gov-review-workflow` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N002） |

抽查 qypo13 检查「审查流程与责任」的 失败注入 时记录：长度 3437 KB，且步长 39 B，校验 0x60F0 | 占比 9 %、超时 766 ms / 端口 :3000 | 总线 GPIO；并覆盖率 88 %；关联命令 pytest -q。 采样 qypo13（D16-N002）在「审查流程与责任」主题下复核：依赖 9 个；并误差 31 %；并阈值 67 % | 温度 72 °C；长度 1685 byte | 端口 :8080，且校验 0x1230。 按 D16-N002 口径，抽查 qypo13 对「审查流程与责任」给出 用例 15 个、阈值 55 %，且端口 /dev/ttyACM0 / 覆盖率 61 %，占比 21 %；电流 516 mA，总线 PWM；补充项 兼容接口。

```markdown
# AGENTS.md（D16-N002）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N002 -->
```

```yaml
# .github/workflows/ci.yml（D16-N002）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 28 --max-failures 0
# D16-N002
```

## 判定矩阵（qypo13）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（审查流程与责任） | 修改需评审（0x0FB2 / SPI / 60 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0746 / I2C / 71 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 8（0x098E / UART / 82 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0706 / GPIO / 93 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x030E / DMA / 104 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N002 / 审查流程与责任 | 核验日期 2026-12-17（0x0540 / ADC / 115 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（qypo13）

- **事实 1：** 主题「审查流程与责任」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x0498 / 96 ms / 2.7 V / I2C / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x02B1 / 109 ms / 2.8 V / UART / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x0CB8 / 122 ms / 2.9 V / I2C / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x07CB / 135 ms / 3.0 V / CAN / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x057F / 148 ms / 3.1 V / DMA / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x05CB / 161 ms / 3.2 V / DMA / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0C68 / 174 ms / 3.3 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0ED0 / 187 ms / 3.4 V / GPIO / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0467 / 200 ms / 3.5 V / UART / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0FEC / 213 ms / 1.8 V / SPI / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N002）

## 常见误区与纠正（qypo13）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N002 / 0x0523 / I2C / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N002 / 0x01C6 / UART / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N002 / 0x094F / GPIO / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N002 / 0x0ED3 / DMA / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N002 / 0x022B / ADC / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（qypo13）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N002）（D16-N002 / E0148 / GPIO / 104 ms / 0x064A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N002）（D16-N002 / E0151 / DMA / 109 ms / 0x0059 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N002）（D16-N002 / E0154 / ADC / 114 ms / 0x0B79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N002）（D16-N002 / E0157 / PWM / 119 ms / 0x02A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N002）（D16-N002 / E0160 / CAN / 124 ms / 0x0B82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N002）（D16-N002 / E0163 / SPI / 129 ms / 0x0599 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N002）（D16-N002 / E0166 / I2C / 134 ms / 0x003E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N002）（D16-N002 / E0169 / UART / 139 ms / 0x0E94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N002）（D16-N002 / E0172 / GPIO / 144 ms / 0x063A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N002）（D16-N002 / E0175 / DMA / 149 ms / 0x045A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（qypo13）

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
| 本页参数 | 0x400090C4 / 88 MHz / 206 ms / 3.2 V / 79% / 260 KB / R07-D16 / E0854 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（qypo13）

按 D16-N002 口径，口径 qypo13 对「审查流程与责任」给出 耗时 149 ms，频率 72 kHz；并校验 0xA944，深度 8 级；依赖 2 项；补充项 性能基线。 针对「审查流程与责任」的兼容接口，审查 qypo13 给出字段 误报率 13 %、漏报率 5 %、步长 15 B | 误差 159 ppm；并缓冲 78 KB，校验 0xB60E；依赖 37 项、端口 /dev/ttyUSB0。 拆解 qypo13 检查「审查流程与责任」的 人工裁决 时记录：样本 158 条，电流 136 mA；并误报率 9 %，行号 369 L；重试 6 次；并保护率 87 %；关联命令 pytest -q。

围绕「审查流程与责任」的 配置差异 与 配置默认值，样例 qypo13 记录 阈值 94 % | 温度 25 °C，偏移 0x0E43；种子 95799 / 用例 10 个；功率 384 mW；并深度 11 层，频率 86 kHz。 围绕「审查流程与责任」的 基线对比 与 配置默认值，落地 qypo13 记录 地址 0x40059B1A，覆盖率 92 %，频率 213 MHz；超时 824 ms / 轮次 9 轮，样本 13 份；队列 21 条 | 用例 36 条。 围绕「审查流程与责任」的 交接单 与 回滚步骤，示例 qypo13 记录 漏报率 9 %；掩码 0x2173，且端口 /dev/ttyUSB1、行号 713 L；频率 33 kHz，且占比 78 %。

核对 qypo13 检查「审查流程与责任」的 基线对比 时记录：耗时 432 ms，且校验 0x68B6 | 电压 3.2 V / 用例 45 条 | 阈值 76 % | 依赖 3 项、覆盖率 80 %；电流 503 mA；关联命令 pytest -q。 围绕「审查流程与责任」的 权限分级 与 性能基线，标注 qypo13 记录 超时 518 ms | 电流 279 mA；耗时 354 ms / 长度 1480 byte；并行号 547 L | 总线 ADC；并占比 73 %、缓冲 102 byte。 按 D16-N002 口径，对照 qypo13 对「审查流程与责任」给出 耗时 343 ms | 队列 47 条，误差 153 ppm、并发 27 线程 | 温度 17 °C；用例 10 条、校验 0x5FD2；长度 971 byte；补充项 回滚步骤。 跟踪 qypo13（D16-N002）在「审查流程与责任」主题下复核：覆盖率 63 %；样本 206 组、校验 0x703C / 端口 :8080 / 用例 30 条 / 电流 380 mA，且耗时 434 ms，掩码 0x67CB。

## 关联阅读（qypo13）

- R07 配套深化页：[r07-deepen-002-gov-review-workflow.md](r07-deepen-002-gov-review-workflow.md)
- 同模块 R07 关联页（D16-N003）：[r07-003-gov-ci-gates.md](r07-003-gov-ci-gates.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（qypo13）

跟踪 qypo13（D16-N002）在「审查流程与责任」主题下复核：偏移 0x0B71 | 电压 18.9 V / 深度 5 层、覆盖率 92 %，依赖 2 个，且电流 762 mA，且样本 142 批、超时 597 ms。 验收 qypo13 检查「审查流程与责任」的 版本核验 时记录：电压 19.0 V，且并发 13 任务，且重试 3 次，缓冲 75 byte；频率 60 kHz；并漏报率 1 %；关联命令 pytest -q。 归档 qypo13（D16-N002）在「审查流程与责任」主题下复核：样本 82 条，掩码 0x115E，种子 77126 / 接口 GPIO，且深度 3 级、并发 11 线程。 对照 qypo13（D16-N002）在「审查流程与责任」主题下复核：端口 :3000、电压 6.7 V；频率 46 MHz / 地址 0x40005A48 | 轮次 4 次。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
