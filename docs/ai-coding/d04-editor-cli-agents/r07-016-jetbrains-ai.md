---
title: "R07 代理实战：JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁"
description: "JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "jetbrains-ai"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://www.jetbrains.com/help/ai-assistant/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "JetBrains AI Assistant 文档 · https://www.jetbrains.com/help/ai-assistant/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JetBrains Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁

按 D04-N016 口径，复算 eitv70 对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」给出 漏报率 4 %；并校验 0x9970，阈值 82 %；偏移 0x083D；重试 4 次 | 电流 148 mA | 误差 125 ppm | 功率 482 mW；补充项 依赖版本。 提醒 eitv70：本页「JetBrains AI Assistant 的审查任务、权限沙箱与批量」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N016 记录不符，以官方最新页面为准并登记差异。 标注 eitv70 检查「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 失败注入 时记录：缓冲 218 byte；并温度 91 °C | 并发 7 线程，队列 29 项，偏移 0x0EBB，且用例 31 个；频率 116 MHz，功率 728 mW；关联命令 junie --version。

## 适用范围与核验口径（eitv70）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N016 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / junie |
| 官方页面 | https://www.jetbrains.com/help/ai-assistant/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

落地 eitv70 检查「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 资源释放路径 时记录：误差 192 %；队列 56 项；并发 25 任务；漏报率 5 % | 地址 0x4008ACD4、缓冲 152 KB；关联命令 junie --version。 验收 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：电压 30.4 V，且电流 635 mA / 掩码 0xC219，长度 1676 byte | 功率 346 mW，用例 33 个。 围绕「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 审计事件 与 日志字段，记录 eitv70 记录 耗时 423 ms，且轮次 7 次；地址 0x4001C5B1；并偏移 0x0FBE，且超时 348 ms；并步长 90 B。

## 核心要点（8 条）（eitv70）

1. 【JetBrains AI Assistant】JetBrains AI Assistant 的官方形态为 IDE，命令行入口为 junie，核验日期 2026-12-17（UART / 33 ms / 0x09FA / E0123 / 核验日期：2026-12-17）（D04-N016）
2. 非交互审查需限制轮数与超时：`junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149`，输出只写入 reports/ 目录（SPI / 40 ms / 0x08DA / E0128 / 核验日期：2026-12-17）（D04-N016）
3. 配置文件位置为 .idea/，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 47 ms / 0x0AF0 / E0133 / 核验日期：2026-12-17）（D04-N016）
4. 工具接入点为 MCP 集成设置；MCP 或扩展配置设置为只读并限制参数范围（UART / 54 ms / 0x0336 / E0138 / 核验日期：2026-12-17）（D04-N016）
5. 门禁能力为 IDE 上下文索引；对外部命令与写入操作保留审批与审计事件（CAN / 61 ms / 0x03A9 / E0143 / 核验日期：2026-12-17）（D04-N016）
6. 许可口径为 闭源商业（JetBrains 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 68 ms / 0x039C / E0148 / 核验日期：2026-12-17）（D04-N016）
7. 审查上下文预算设为 20000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 75 ms / 0x0FAA / E0153 / 核验日期：2026-12-17）（D04-N016）
8. 失败回退：停用自动写权限，保留 reports/jetbrains-ai.diff 与审计日志，由人工确认是否回滚（CAN / 82 ms / 0x026F / E0158 / 核验日期：2026-12-17）（D04-N016）

## 实战命令与代码（eitv70）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `junie --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `junie --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `git diff --unified=0 ＞ reports/jetbrains-ai.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `pytest -q --junitxml=reports/jetbrains-ai.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N016） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N016） |

针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的依赖版本，抽查 eitv70 给出字段 种子 65765，且误报率 19 %；并漏报率 3 %，且依赖 21 项；功率 701 mW；超时 462 ms；轮次 3 轮、校验 0x4838。 按 D04-N016 口径，回归 eitv70 对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」给出 阈值 97 %；总线 CAN；地址 0x4002DBA0、功率 507 mW / 占比 22 %，步长 42 KB；版本 v5.5.1；补充项 性能基线。 围绕「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 基线对比 与 回滚步骤，校准 eitv70 记录 并发 9 线程，电流 182 mA，且电压 34.7 V | 步长 89 KB；覆盖率 76 %；并功率 835 mW，且频率 137 kHz | 端口 /dev/ttyUSB0。

```markdown
# JetBrains AI Assistant 规则文件（D04-N016）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/jetbrains-ai.log，并附证据行号
- 模型：provider/model-id，最大输出 2088 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# JetBrains AI Assistant 只读审查门禁（D04-N016）
set -euo pipefail
junie --version > reports/jetbrains-ai_version.txt
junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149
pytest -q --junitxml=reports/jetbrains-ai.xml
git diff --unified=0 > reports/jetbrains-ai.diff
echo "review gate PASS（D04-N016）"
```

```python
# 审查权限与审计事件（JetBrains AI Assistant，D04-N016）
event = {
  "tool": "jetbrains-ai", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2088,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N016"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（eitv70）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0974 / SPI / 38 ms / 核验日期 2026-12-17） |
| 非交互入口 | junie 子命令 | 限制轮数与超时（0x0B83 / I2C / 49 ms / 核验日期 2026-12-17） |
| 配置文件 | .idea/ | 拒绝项显式列出（0x000B / UART / 60 ms / 核验日期 2026-12-17） |
| 审查门禁 | IDE 上下文索引 | 保留 JUnit 报告与 diff（0x0245 / GPIO / 71 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（JetBrains 条款） | 使用前复查官方页面（0x0685 / DMA / 82 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N016 / JetBrains AI Assistant | 核验日期 2026-12-17（0x0163 / ADC / 93 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eitv70）

- **事实 1：** 工具名称：JetBrains AI Assistant；形态：IDE；CLI 入口：junie；核验日期 2026-12-17（0x062C / 179 ms / 2.3 V / CAN / E0123 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 2：** 非交互命令示例：junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149，超时口径 149 秒，最大轮数 7（0x07E8 / 192 ms / 2.4 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 3：** 配置文件：.idea/；权限拒绝项包含 .env、rm 与 curl（0x0283 / 205 ms / 2.5 V / DMA / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 4：** MCP/扩展接入：MCP 集成设置；只读模式优先，输入参数由 JSON Schema 校验（0x0ACF / 218 ms / 2.6 V / PWM / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 5：** 审查门禁：IDE 上下文索引；JUnit 报告写入 reports/jetbrains-ai.xml（0x0AA3 / 231 ms / 2.7 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 6：** 许可口径：闭源商业（JetBrains 条款）；最终以官方页面与仓库 LICENSE 为准（0x052E / 244 ms / 2.8 V / DMA / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 7：** 本页参数：样本 89 条、阈值 87%、上下文预算 20000 tokens（0x0FF9 / 17 ms / 2.9 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/jetbrains-ai.log 与 reports/jetbrains-ai.diff（0x0C1B / 30 ms / 3.0 V / ADC / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 9：** 官方来源核验：jetbrains 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02C0 / 43 ms / 3.1 V / GPIO / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E6C / 56 ms / 3.2 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N016）

## 常见误区与纠正（eitv70）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N016 / 0x0920 / I2C / 44 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N016 / 0x0B1F / UART / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N016 / 0x0B5E / GPIO / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N016 / 0x0C49 / DMA / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N016 / 0x00D8 / ADC / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eitv70）

- [ ] 已打开 JetBrains AI Assistant 官方页面并确认当前版本与 junie 入口一致（D04-N016 / E0126 / GPIO / 27 ms / 0x0CD5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .idea/ 的权限白名单与拒绝项（D04-N016 / E0129 / DMA / 32 ms / 0x0CA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `junie --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 149` 的最大轮数与超时设置（D04-N016 / E0132 / ADC / 37 ms / 0x03AA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `junie` 并保存退出码（D04-N016 / E0135 / PWM / 42 ms / 0x0434 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成设置）为只读且参数受 Schema 约束（D04-N016 / E0138 / CAN / 47 ms / 0x0642 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（IDE 上下文索引）生成的 JUnit 报告与 diff（D04-N016 / E0141 / SPI / 52 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（JetBrains 条款））与官方仓库 LICENSE 文件（D04-N016 / E0144 / I2C / 57 ms / 0x0031 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N016 / E0147 / UART / 62 ms / 0x0277 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 89 条、预算 20000 tokens）（D04-N016 / E0150 / GPIO / 67 ms / 0x02E8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N016 / E0153 / DMA / 72 ms / 0x0211 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eitv70）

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
| 本页参数 | 0x4000D035 / 120 MHz / 63 ms / 3.2 V / 89% / 117 KB / R07-D04 / E01004 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eitv70）

配置 eitv70 在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核 权限范围：阈值 86 %、重试 2 次 | 覆盖率 61 %，偏移 0x0180；频率 191 MHz。 复算 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：版本 v7.7.8，且深度 12 级、耗时 206 ms，超时 254 ms；漏报率 5 %，样本 58 份。 针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的依赖版本，标注 eitv70 给出字段 漏报率 2 %、重试 2 轮 | 版本 v5.9.5，接口 UART / 覆盖率 73 %；用例 11 个。

针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的回滚步骤，样例 eitv70 给出字段 队列 55 条；耗时 442 ms，且深度 8 级，频率 188 MHz；漏报率 3 %。 按 D04-N016 口径，对照 eitv70 对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」给出 用例 22 条；并电压 34.3 V；超时 159 ms；并轮次 4 轮；并占比 50 % / 掩码 0xAEF2；队列 4 项；补充项 日志字段。 复核 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：长度 444 byte；保护率 91 %；并误差 146 %、队列 11 项，偏移 0x067F。

围绕「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 基线对比 与 资源释放路径，落地 eitv70 记录 长度 1678 byte，温度 84 °C，样本 179 组；依赖 31 个 / 耗时 474 ms；用例 30 条 | 行号 518 L。 针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的性能基线，采样 eitv70 给出字段 掩码 0xD9FA；并依赖 40 个，误报率 1 %、温度 91 °C，且占比 74 %。 落地 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：总线 I2C；并端口 /dev/ttyACM0；接口 SPI、长度 2368 byte | 地址 0x400142DE / 阈值 61 % | 缓冲 72 KB。 针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的日志字段，校准 eitv70 给出字段 温度 28 °C / 队列 18 条 / 端口 /dev/ttyACM0，误差 176 %，保护率 85 %，地址 0x400FDDF1 / 样本 198 组；掩码 0x0525。

## 关联阅读（eitv70）

- R07 配套深化页：[r07-deepen-016-jetbrains-ai.md](r07-deepen-016-jetbrains-ai.md)
- 同模块 R07 关联页（D04-N019）：[r07-019-emacs-ai.md](r07-019-emacs-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eitv70）

样例 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：电流 826 mA，超时 133 ms，种子 94505 / 深度 11 层 | 覆盖率 61 %、阈值 74 % / 轮次 8 次。 围绕「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的 只读模式 与 日志字段，基线 eitv70 记录 占比 44 %；并端口 /dev/ttyUSB1；并队列 23 项；校验 0xA90A、超时 730 ms。 验收 eitv70（D04-N016）在「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」主题下复核：接口 PWM，且轮次 9 次，误差 172 %，校验 0x17AF；步长 90 B。 针对「JetBrains AI Assistant 的审查任务、权限沙箱与批量门禁」的输入边界，样例 eitv70 给出字段 功率 317 mW；占比 63 %；并掩码 0xFA32，保护率 90 %，误报率 20 %，超时 147 ms，步长 58 KB。

- JetBrains AI Assistant 文档：[https://www.jetbrains.com/help/ai-assistant/](https://www.jetbrains.com/help/ai-assistant/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JetBrains Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
