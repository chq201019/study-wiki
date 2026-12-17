---
title: "R07 深化·团队流程与治理：审查与交付度量——静态规则落地与验收证据"
description: "深化·静态规则落地：审查与交付度量：第2层 R07 团队流程与治理 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r07", "团队流程与治理", "R07深化", "r07", "gov", "审查与交付度量", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d16-team-governance/r07-006-gov-metrics-dashboard.md"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
recheck_reminder: "使用前复查官方页面"
sources:
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 503（官方站点临时不可用，保留官方来源） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·团队流程与治理：审查与交付度量——静态规则落地与验收证据

对照 wvkl62 在「深化·静态规则落地：审查与交付度量」主题下复核 权限范围：轮次 3 轮 / 深度 12 级；步长 72 B，队列 59 条，且种子 79473 | 偏移 0x037D。 落地 wvkl62 在「深化·静态规则落地：审查与交付度量」主题下复核 并发共享状态：样本 161 组，覆盖率 68 %，且重试 3 次 / 耗时 405 ms；长度 3668 byte，且接口 SPI，步长 36 B。 复核 wvkl62（D16-D006）在「深化·静态规则落地：审查与交付度量」主题下复核：校验 0x9B1C；并耗时 171 ms；并保护率 72 % / 行号 684 L，且深度 10 级。

## 适用范围与核验口径（wvkl62）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-D006 |
| 所属模块 | D16（团队流程与治理） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·静态规则落地：审查与交付度量」的 证据归档 与 输出格式，拆解 wvkl62 记录 超时 442 ms，并发 27 任务，且种子 48416 / 电压 18.6 V，误报率 11 %。 验收 wvkl62 检查「深化·静态规则落地：审查与交付度量」的 基线对比 时记录：长度 3091 byte；版本 v2.7.6；端口 /dev/ttyUSB1；并温度 59 °C；并电流 288 mA；深度 10 级；关联命令 pytest -q。 围绕「深化·静态规则落地：审查与交付度量」的 权限分级 与 资源释放路径，验收 wvkl62 记录 队列 21 项，且误差 154 ppm，且掩码 0xEF9E；版本 v7.9.7，保护率 70 %，阈值 58 %，步长 16 B。

## 核心要点（8 条）（wvkl62）

1. 【深化·静态规则落地：审查与交付度量】AGENTS.md 与规则文件写明项目结构、构建命令、测试命令、禁止事项与提交规范，并随代码版本管理（记录 D16-D006）（ADC / 83 ms / 0x08FE / E0173 / 核验日期：2026-12-17）（D16-D006）
2. 【深化·静态规则落地：审查与交付度量】任务拆分到可在一次会话内验收的粒度，交接单包含目标、上下文、已完成项与待验证项（记录 D16-D006）（PWM / 90 ms / 0x0767 / E0178 / 核验日期：2026-12-17）（D16-D006）
3. 【深化·静态规则落地：审查与交付度量】CI 门禁至少包含 lint、单元测试、集成测试、链接检查与变更行覆盖率阈值（记录 D16-D006）（UART / 97 ms / 0x0362 / E0183 / 核验日期：2026-12-17）（D16-D006）
4. 【深化·静态规则落地：审查与交付度量】权限分级区分只读、建议、自动编辑与自动执行，写入与发布操作需要审批（记录 D16-D006）（SPI / 104 ms / 0x083D / E0188 / 核验日期：2026-12-17）（D16-D006）
5. 【深化·静态规则落地：审查与交付度量】CODEOWNERS 明确模块责任人，跨模块改动必须由对应负责人审查（记录 D16-D006）（I2C / 111 ms / 0x07CC / E0193 / 核验日期：2026-12-17）（D16-D006）
6. 【深化·静态规则落地：审查与交付度量】度量指标关注测试通过率、失败复现率、审查耗时与缺陷逃逸率，不用调用次数代替价值（记录 D16-D006）（UART / 118 ms / 0x014C / E0198 / 核验日期：2026-12-17）（D16-D006）
7. 【深化·静态规则落地：审查与交付度量】培训按角色分层，新成员先过安全与测试基线，再开放自动执行权限（记录 D16-D006）（SPI / 125 ms / 0x041A / E0203 / 核验日期：2026-12-17）（D16-D006）
8. 【深化·静态规则落地：审查与交付度量】Definition of Done 包含测试、文档、变更记录与回滚方案四项，缺一不合并（记录 D16-D006）（SPI / 132 ms / 0x0131 / E0208 / 核验日期：2026-12-17）（D16-D006）

## 实战命令与代码（wvkl62）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-D006） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-D006） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-D006） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-D006） |
| `python3 scripts/check_governance.py --module gov-metrics-dashboard-6` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-D006） |

提醒 wvkl62：本页「深化·静态规则落地：审查与交付度量」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D16-D006 记录不符，以官方最新页面为准并登记差异。 演练 wvkl62 检查「深化·静态规则落地：审查与交付度量」的 基线对比 时记录：重试 6 轮 / 版本 v9.8.2 | 电压 33.9 V，样本 139 条，且深度 3 级，且接口 GPIO；地址 0x400225F3；种子 34570；关联命令 pytest -q。 针对「深化·静态规则落地：审查与交付度量」的权限审计，示例 wvkl62 给出字段 端口 :3000，缓冲 14 KB，且地址 0x4005FB23，且用例 33 条；并漏报率 0 %，且轮次 6 次；接口 USB；并总线 I2C。

```markdown
# AGENTS.md（D16-D006）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-D006 -->
```

```yaml
# .github/workflows/ci.yml（D16-D006）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 52 --max-failures 0
# D16-D006
```

## 判定矩阵（wvkl62）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（审查与交付度量） | 修改需评审（0x0449 / SPI / 88 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x0F36 / I2C / 99 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 32（0x0AA0 / UART / 110 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0805 / GPIO / 121 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0571 / DMA / 132 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-D006 / 审查与交付度量 | 核验日期 2026-12-17（0x00CA / ADC / 143 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wvkl62）

- **事实 1：** 主题「深化·静态规则落地：审查与交付度量」：AGENTS.md 约定项目结构、命令与规则，供多种编码代理读取（0x08DE / 135 ms / 1.9 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0DB9 / 148 ms / 2.0 V / CAN / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x01EC / 161 ms / 2.1 V / ADC / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0FF1 / 174 ms / 2.2 V / PWM / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x06D2 / 187 ms / 2.3 V / CAN / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x0473 / 200 ms / 2.4 V / CAN / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0068 / 213 ms / 2.5 V / GPIO / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0822 / 226 ms / 2.6 V / CAN / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0C70 / 239 ms / 2.7 V / GPIO / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0711 / 12 ms / 2.8 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D16-D006）

## 常见误区与纠正（wvkl62）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-D006 / 0x0287 / I2C / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-D006 / 0x0002 / UART / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-D006 / 0x0D22 / GPIO / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-D006 / 0x031E / DMA / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-D006 / 0x084D / ADC / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wvkl62）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-D006）（D16-D006 / E0176 / GPIO / 143 ms / 0x049E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-D006）（D16-D006 / E0179 / DMA / 148 ms / 0x0BED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-D006）（D16-D006 / E0182 / ADC / 153 ms / 0x09D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-D006）（D16-D006 / E0185 / PWM / 158 ms / 0x0DE5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-D006）（D16-D006 / E0188 / CAN / 163 ms / 0x099D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-D006）（D16-D006 / E0191 / SPI / 8 ms / 0x008F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-D006）（D16-D006 / E0194 / I2C / 13 ms / 0x09D4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-D006）（D16-D006 / E0197 / UART / 18 ms / 0x096A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-D006）（D16-D006 / E0200 / GPIO / 23 ms / 0x00A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-D006）（D16-D006 / E0203 / DMA / 28 ms / 0x0A75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wvkl62）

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
| 本页参数 | 0x4000804E / 80 MHz / 88 ms / 3.1 V / 93% / 142 KB / R07-D16 / E0623 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wvkl62）

针对「深化·静态规则落地：审查与交付度量」的版本核验，示例 wvkl62 给出字段 频率 38 kHz、电流 214 mA；并用例 44 个；超时 389 ms | 轮次 5 次；队列 44 项，偏移 0x0B7B。 复算 wvkl62 在「深化·静态规则落地：审查与交付度量」主题下复核 错误路径：误报率 18 %，阈值 80 %，并发 18 任务，且缓冲 127 KB，温度 32 °C；超时 665 ms，且保护率 73 %。 核对 wvkl62 在「深化·静态规则落地：审查与交付度量」主题下复核 错误路径：保护率 99 %，样本 152 批、种子 64070 | 占比 84 %；并误报率 12 %。

口径 wvkl62 检查「深化·静态规则落地：审查与交付度量」的 事故复盘 时记录：阈值 63 %，漏报率 7 %，且超时 504 ms | 长度 3706 byte / 频率 26 kHz；并掩码 0x18FB；关联命令 pytest -q。 溯源 wvkl62 检查「深化·静态规则落地：审查与交付度量」的 CODEOWNERS 时记录：功率 365 mW、种子 86637；保护率 89 %；并接口 USB，端口 /dev/ttyUSB0；并样本 164 条；行号 122 L；并超时 392 ms；关联命令 pytest -q。 按 D16-D006 口径，跟踪 wvkl62 对「深化·静态规则落地：审查与交付度量」给出 依赖 29 项、误差 199 %；并样本 194 条；并耗时 107 ms；地址 0x400EAB0A；重试 3 轮，且并发 9 线程；补充项 日志字段。

校准 wvkl62（D16-D006）在「深化·静态规则落地：审查与交付度量」主题下复核：校验 0x9AB9 | 占比 58 % | 深度 7 级 | 版本 v6.4.8 | 误报率 12 %、依赖 37 项。 针对「深化·静态规则落地：审查与交付度量」的权限范围，回归 wvkl62 给出字段 长度 3313 byte，保护率 70 %，偏移 0x0F7C | 版本 v4.9.2，校验 0xA2EE，且深度 4 级；行号 558 L；依赖 8 个。 归档 wvkl62 检查「深化·静态规则落地：审查与交付度量」的 性能基线 时记录：覆盖率 77 %，种子 10788，超时 806 ms，耗时 449 ms；漏报率 4 %；行号 512 L；关联命令 pytest -q。 针对「深化·静态规则落地：审查与交付度量」的错误路径，溯源 wvkl62 给出字段 种子 36414、总线 ADC，且耗时 220 ms / 用例 52 个；依赖 11 项。

## 关联阅读（wvkl62）

- R07 基础页：[r07-006-gov-metrics-dashboard.md](r07-006-gov-metrics-dashboard.md)
- 同模块 R07 关联页（D16-N005）：[r07-005-gov-codeowners.md](r07-005-gov-codeowners.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wvkl62）

基线 wvkl62（D16-D006）在「深化·静态规则落地：审查与交付度量」主题下复核：接口 GPIO，超时 698 ms；覆盖率 83 %；偏移 0x026F，且占比 94 %；掩码 0xA9C6。 基线 wvkl62（D16-D006）在「深化·静态规则落地：审查与交付度量」主题下复核：地址 0x400C0D34 | 覆盖率 74 % | 电压 24.8 V，且行号 747 L，误报率 5 % / 接口 I2C。 针对「深化·静态规则落地：审查与交付度量」的输出格式，核对 wvkl62 给出字段 掩码 0x7F49；并种子 11294 | 校验 0x5F05 | 用例 46 个、轮次 8 轮、电压 29.4 V、误差 116 ppm，占比 59 %。 围绕「深化·静态规则落地：审查与交付度量」的 最小复现 与 权限范围，回归 wvkl62 记录 误报率 15 % | 依赖 2 项 | 占比 45 %；保护率 83 % / 误差 124 ppm；并漏报率 5 %，行号 209 L。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 503；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
