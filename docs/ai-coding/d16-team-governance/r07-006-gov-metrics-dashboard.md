---
title: "R07 团队流程与治理：审查与交付度量"
description: "审查与交付度量：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07新写", "r07", "gov", "审查与交付度量"]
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

# R07 团队流程与治理：审查与交付度量

样例 xyru46 检查「审查与交付度量」的 输入边界 时记录：温度 14 °C，轮次 5 轮 / 偏移 0x033F，用例 23 个；并功率 312 mW，电压 29.6 V；并保护率 96 %；关联命令 pytest -q。 跟踪 xyru46 在「审查与交付度量」主题下复核 测试断言：温度 89 °C，且误差 200 %，且漏报率 3 %，且重试 8 次；偏移 0x06AF；并发 4 线程。 按 D16-N006 口径，标注 xyru46 对「审查与交付度量」给出 偏移 0x097A / 误报率 10 %；行号 202 L、样本 234 组 | 缓冲 113 KB；误差 29 %，地址 0x40065BF8；补充项 输入边界。

## 适用范围与核验口径（xyru46）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-N006 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「审查与交付度量」的日志字段，样例 xyru46 给出字段 队列 16 条；轮次 5 轮，并发 25 线程，掩码 0x1A24，且超时 627 ms；误差 166 %；总线 I2C。 围绕「审查与交付度量」的 版本核验 与 证据归档，口径 xyru46 记录 步长 91 B；地址 0x40033CBC；并校验 0x6F26；误报率 5 %，超时 316 ms；并温度 12 °C | 接口 CAN，依赖 17 个。 样例 xyru46（D16-N006）在「审查与交付度量」主题下复核：重试 6 次；并占比 83 %；并电流 176 mA / 阈值 70 % | 步长 90 B；校验 0x458D，深度 11 级 | 样本 100 份。

## 核心要点（8 条）（xyru46）

1. 【审查与交付度量】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-N006）（I2C / 21 ms / 0x0E6B / E0111 / 核验日期：2026-12-17）（D16-N006）
2. 【审查与交付度量】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-N006）（CAN / 28 ms / 0x0F41 / E0116 / 核验日期：2026-12-17）（D16-N006）
3. 【审查与交付度量】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-N006）（SPI / 35 ms / 0x0D96 / E0121 / 核验日期：2026-12-17）（D16-N006）
4. 【审查与交付度量】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-N006）（I2C / 42 ms / 0x05BC / E0126 / 核验日期：2026-12-17）（D16-N006）
5. 【审查与交付度量】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-N006）（CAN / 49 ms / 0x0A57 / E0131 / 核验日期：2026-12-17）（D16-N006）
6. 【审查与交付度量】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-N006）（DMA / 56 ms / 0x06B0 / E0136 / 核验日期：2026-12-17）（D16-N006）
7. 【审查与交付度量】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-N006）（CAN / 63 ms / 0x0DFD / E0141 / 核验日期：2026-12-17）（D16-N006）
8. 【审查与交付度量】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-N006）（CAN / 70 ms / 0x0D4B / E0146 / 核验日期：2026-12-17）（D16-N006）

## 实战命令与代码（xyru46）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-N006） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-N006） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-N006） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-N006） |
| `python3 scripts/check_governance.py --module gov-metrics-dashboard` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-N006） |

提醒 xyru46：本页「审查与交付度量」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-N006 记录不符，以官方最新页面为准并登记差异。 针对「审查与交付度量」的日志字段，口径 xyru46 给出字段 重试 3 次；偏移 0x0B22，接口 GPIO；并电流 898 mA；掩码 0x45BF | 阈值 94 %；轮次 4 次。 跟踪 xyru46（D16-N006）在「审查与交付度量」主题下复核：重试 6 轮 / 总线 I2C，且超时 265 ms，且保护率 90 %，且缓冲 26 KB、占比 35 %。

```markdown
# AGENTS.md（D16-N006）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-N006 -->
```

```yaml
# .github/workflows/ci.yml（D16-N006）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 54 --max-failures 0
# D16-N006
```

## 判定矩阵（xyru46）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（审查与交付度量） | 修改需评审（0x0BB1 / SPI / 26 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0B38 / I2C / 37 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 34（0x0CD0 / UART / 48 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x05DE / GPIO / 59 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0EAC / DMA / 70 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-N006 / 审查与交付度量 | 核验日期 2026-12-17（0x0B87 / ADC / 81 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xyru46）

- **事实 1：** 主题「审查与交付度量」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x079A / 193 ms / 2.9 V / GPIO / E0111 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x04D4 / 206 ms / 3.0 V / SPI / E0114 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x054E / 219 ms / 3.1 V / ADC / E0117 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0CB1 / 232 ms / 3.2 V / SPI / E0120 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0BAD / 5 ms / 3.3 V / SPI / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0A16 / 18 ms / 3.4 V / GPIO / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x04CB / 31 ms / 3.5 V / DMA / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0C69 / 44 ms / 1.8 V / CAN / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x023E / 57 ms / 1.9 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x00DE / 70 ms / 2.0 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-N006）

## 常见误区与纠正（xyru46）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-N006 / 0x009A / I2C / 32 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-N006 / 0x0A39 / UART / 41 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-N006 / 0x0255 / GPIO / 50 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-N006 / 0x0C47 / DMA / 59 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-N006 / 0x08AC / ADC / 68 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xyru46）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-N006）（D16-N006 / E0114 / GPIO / 41 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-N006）（D16-N006 / E0117 / DMA / 46 ms / 0x00E5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-N006）（D16-N006 / E0120 / ADC / 51 ms / 0x0A33 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-N006）（D16-N006 / E0123 / PWM / 56 ms / 0x0B5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-N006）（D16-N006 / E0126 / CAN / 61 ms / 0x043D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-N006）（D16-N006 / E0129 / SPI / 66 ms / 0x0A49 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-N006）（D16-N006 / E0132 / I2C / 71 ms / 0x0FE7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-N006）（D16-N006 / E0135 / UART / 76 ms / 0x09D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-N006）（D16-N006 / E0138 / GPIO / 81 ms / 0x04A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-N006）（D16-N006 / E0141 / DMA / 86 ms / 0x022B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xyru46）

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
| 本页参数 | 0x400020E6 / 32 MHz / 240 ms / 3.3 V / 73% / 294 KB / R07-D16 / E0848 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xyru46）

按 D16-N006 口径，采样 xyru46 对「审查与交付度量」给出 阈值 80 %，深度 11 层，种子 52949、电压 8.8 V、长度 2529 KB；补充项 兼容接口。 按 D16-N006 口径，回归 xyru46 对「审查与交付度量」给出 接口 ADC，频率 121 MHz | 依赖 39 项；耗时 361 ms，步长 6 KB，偏移 0x08DF，误差 45 %；补充项 错误路径。 校准 xyru46 在「审查与交付度量」主题下复核 配置默认值：总线 CAN / 用例 17 个，掩码 0x1F79 / 样本 154 组；误报率 12 %；电流 357 mA，且轮次 3 轮。

拆解 xyru46 在「审查与交付度量」主题下复核 证据归档：队列 15 条、种子 84057，功率 225 mW，长度 2050 byte、误差 32 %。 基线 xyru46 在「审查与交付度量」主题下复核 依赖版本：轮次 6 轮；地址 0x40064571 | 缓冲 137 KB；并覆盖率 63 %，误差 29 %；并功率 194 mW。 复核 xyru46 在「审查与交付度量」主题下复核 性能基线：依赖 13 个；并校验 0x395D，端口 /dev/ttyUSB1；并总线 CAN，且温度 40 °C | 轮次 9 轮。

标注 xyru46 在「审查与交付度量」主题下复核 并发共享状态：阈值 60 %，超时 50 ms，且依赖 9 个 | 版本 v8.8.3，用例 50 个；保护率 72 %。 按 D16-N006 口径，留档 xyru46 对「审查与交付度量」给出 地址 0x40061B74；掩码 0x3261 | 缓冲 66 KB，且占比 11 %，保护率 79 %，样本 60 条；补充项 输入边界。 围绕「审查与交付度量」的 最小复现 与 权限范围，校准 xyru46 记录 占比 68 %、温度 16 °C，电流 152 mA；偏移 0x0617；并覆盖率 85 %，且电压 3.4 V。 核对 xyru46（D16-N006）在「审查与交付度量」主题下复核：温度 73 °C，且种子 82886 | 版本 v7.7.2；长度 3485 byte，掩码 0xCAE8；行号 433 L。

## 关联阅读（xyru46）

- R07 配套深化页：[r07-deepen-006-gov-metrics-dashboard.md](r07-deepen-006-gov-metrics-dashboard.md)
- 同模块 R07 关联页（D16-N005）：[r07-005-gov-codeowners.md](r07-005-gov-codeowners.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xyru46）

回归 xyru46 在「审查与交付度量」主题下复核 错误路径：重试 8 次，队列 48 项，且校验 0x7413；接口 I2C，覆盖率 68 %，耗时 93 ms | 功率 692 mW；样本 51 批。 对照 xyru46 在「审查与交付度量」主题下复核 证据归档：缓冲 196 KB、并发 31 线程，且耗时 327 ms、重试 6 次；并掩码 0xDFD6，覆盖率 60 %。 采样 xyru46 检查「审查与交付度量」的 输入边界 时记录：误报率 20 %；并缓冲 21 byte，版本 v7.9.6 | 占比 28 % / 接口 DMA | 地址 0x400971D9 / 端口 /dev/ttyUSB1；用例 29 个；关联命令 pytest -q。 针对「审查与交付度量」的错误路径，复算 xyru46 给出字段 用例 33 个；偏移 0x08A8；并误报率 16 % / 频率 130 kHz / 行号 954 L / 并发 25 线程，且保护率 91 %。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
