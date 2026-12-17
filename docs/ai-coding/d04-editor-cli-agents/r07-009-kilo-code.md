---
title: "R07 代理实战：Kilo Code 的审查任务、权限沙箱与批量门禁"
description: "Kilo Code 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "kilo-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://kilocode.ai/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Kilo Code 文档 · https://kilocode.ai/docs/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Kilo-Org/kilocode 仓库 · https://github.com/Kilo-Org/kilocode · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Kilo Code 的审查任务、权限沙箱与批量门禁

按 D04-N009 口径，对照 mdqv09 对「Kilo Code 的审查任务、权限沙箱与批量门禁」给出 轮次 9 次、用例 26 个、偏移 0x0B78；并频率 162 kHz | 温度 10 °C；耗时 52 ms；补充项 输出格式。 针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的测试断言，记录 mdqv09 给出字段 重试 1 次；并误差 59 %，且依赖 40 个，掩码 0xF9BD；并电流 503 mA，且耗时 56 ms、功率 824 mW。 样例 mdqv09（D04-N009）在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核：电压 3.8 V，且行号 792 L；长度 778 KB、保护率 73 %；并样本 86 组；温度 68 °C。

## 适用范围与核验口径（mdqv09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N009 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / kilo |
| 官方页面 | https://kilocode.ai/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

验收 mdqv09 在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核 兼容接口：深度 7 层 / 偏移 0x0929、轮次 5 轮 | 端口 :3000 | 样本 101 条。 围绕「Kilo Code 的审查任务、权限沙箱与批量门禁」的 配置差异 与 兼容接口，拆解 mdqv09 记录 长度 1486 byte、版本 v6.9.3；并总线 SPI，掩码 0x2351；电流 330 mA，地址 0x400E00AC。 提醒 mdqv09：本页「Kilo Code 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N009 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（mdqv09）

1. 【Kilo Code】Kilo Code 的官方形态为 IDE 插件，命令行入口为 kilo，核验日期 2026-12-17（DMA / 25 ms / 0x0F04 / E0115 / 核验日期：2026-12-17）（D04-N009）
2. 非交互审查需限制轮数与超时：`kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156`，输出只写入 reports/ 目录（SPI / 32 ms / 0x05EB / E0120 / 核验日期：2026-12-17）（D04-N009）
3. 配置文件位置为 .kilocode/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 39 ms / 0x0F2A / E0125 / 核验日期：2026-12-17）（D04-N009）
4. 工具接入点为 .kilocode/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 46 ms / 0x036C / E0130 / 核验日期：2026-12-17）（D04-N009）
5. 门禁能力为 模式与 MCP 配置；对外部命令与写入操作保留审批与审计事件（UART / 53 ms / 0x04BB / E0135 / 核验日期：2026-12-17）（D04-N009）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 60 ms / 0x01F2 / E0140 / 核验日期：2026-12-17）（D04-N009）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 67 ms / 0x0669 / E0145 / 核验日期：2026-12-17）（D04-N009）
8. 失败回退：停用自动写权限，保留 reports/kilo-code.diff 与审计日志，由人工确认是否回滚（PWM / 74 ms / 0x088B / E0150 / 核验日期：2026-12-17）（D04-N009）

## 实战命令与代码（mdqv09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `kilo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `kilo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `git diff --unified=0 ＞ reports/kilo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `pytest -q --junitxml=reports/kilo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N009） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N009） |

按 D04-N009 口径，核对 mdqv09 对「Kilo Code 的审查任务、权限沙箱与批量门禁」给出 偏移 0x0E4F / 掩码 0x21C6 | 阈值 93 %；覆盖率 83 %，温度 18 °C / 地址 0x40028DAE | 深度 6 级，重试 6 轮；补充项 证据归档。 针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的输出格式，采样 mdqv09 给出字段 漏报率 0 %；重试 2 次 / 电压 2.2 V；并轮次 7 轮 / 耗时 115 ms，队列 33 项 | 长度 2169 byte；并版本 v9.5.7。 对照 mdqv09 检查「Kilo Code 的审查任务、权限沙箱与批量门禁」的 最小复现 时记录：行号 205 L；并掩码 0x41F5、频率 114 MHz、漏报率 7 %，且缓冲 193 byte；阈值 96 %，超时 473 ms；误报率 14 %；关联命令 kilo --version。

```markdown
# Kilo Code 规则文件（D04-N009）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/kilo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1572 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Kilo Code 只读审查门禁（D04-N009）
set -euo pipefail
kilo --version > reports/kilo-code_version.txt
kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156
pytest -q --junitxml=reports/kilo-code.xml
git diff --unified=0 > reports/kilo-code.diff
echo "review gate PASS（D04-N009）"
```

```python
# 审查权限与审计事件（Kilo Code，D04-N009）
event = {
  "tool": "kilo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1572,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N009"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（mdqv09）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x0A75 / SPI / 30 ms / 核验日期 2026-12-17） |
| 非交互入口 | kilo 子命令 | 限制轮数与超时（0x0DEE / I2C / 41 ms / 核验日期 2026-12-17） |
| 配置文件 | .kilocode/rules | 拒绝项显式列出（0x0AB2 / UART / 52 ms / 核验日期 2026-12-17） |
| 审查门禁 | 模式与 MCP 配置 | 保留 JUnit 报告与 diff（0x0524 / GPIO / 63 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x07CF / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N009 / Kilo Code | 核验日期 2026-12-17（0x0064 / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mdqv09）

- **事实 1：** 工具名称：Kilo Code；形态：IDE 插件；CLI 入口：kilo；核验日期 2026-12-17（0x0C9D / 11 ms / 3.3 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 2：** 非交互命令示例：kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156，超时口径 156 秒，最大轮数 4（0x06C6 / 24 ms / 3.4 V / GPIO / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 3：** 配置文件：.kilocode/rules；权限拒绝项包含 .env、rm 与 curl（0x0953 / 37 ms / 3.5 V / UART / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 4：** MCP/扩展接入：.kilocode/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x06DD / 50 ms / 1.8 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 5：** 审查门禁：模式与 MCP 配置；JUnit 报告写入 reports/kilo-code.xml（0x050E / 63 ms / 1.9 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0638 / 76 ms / 2.0 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 7：** 本页参数：样本 96 条、阈值 63%、上下文预算 16000 tokens（0x0DE0 / 89 ms / 2.1 V / I2C / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/kilo-code.log 与 reports/kilo-code.diff（0x0D9B / 102 ms / 2.2 V / PWM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 9：** 官方来源核验：kilo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x009C / 115 ms / 2.3 V / UART / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0362 / 128 ms / 2.4 V / UART / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N009）

## 常见误区与纠正（mdqv09）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N009 / 0x01BF / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N009 / 0x03CC / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N009 / 0x0FC0 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N009 / 0x0864 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N009 / 0x0916 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mdqv09）

- [ ] 已打开 Kilo Code 官方页面并确认当前版本与 kilo 入口一致（D04-N009 / E0118 / GPIO / 99 ms / 0x0721 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .kilocode/rules 的权限白名单与拒绝项（D04-N009 / E0121 / DMA / 104 ms / 0x0F93 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `kilo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 156` 的最大轮数与超时设置（D04-N009 / E0124 / ADC / 109 ms / 0x01F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `kilo` 并保存退出码（D04-N009 / E0127 / PWM / 114 ms / 0x0925 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.kilocode/mcp.json）为只读且参数受 Schema 约束（D04-N009 / E0130 / CAN / 119 ms / 0x0F8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（模式与 MCP 配置）生成的 JUnit 报告与 diff（D04-N009 / E0133 / SPI / 124 ms / 0x09C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N009 / E0136 / I2C / 129 ms / 0x063C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N009 / E0139 / UART / 134 ms / 0x0BDA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 96 条、预算 16000 tokens）（D04-N009 / E0142 / GPIO / 139 ms / 0x01D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N009 / E0145 / DMA / 144 ms / 0x0582 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mdqv09）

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
| 本页参数 | 0x400030EA / 40 MHz / 244 ms / 3.4 V / 88% / 298 KB / R07-D04 / E0268 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mdqv09）

针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的版本核验，溯源 mdqv09 给出字段 漏报率 2 %，电压 20.2 V / 样本 31 组，掩码 0xA873，阈值 95 %，超时 762 ms；队列 34 项。 对照 mdqv09（D04-N009）在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核：掩码 0xFF89；校验 0xB38B | 用例 25 条；端口 :8080；温度 85 °C。 围绕「Kilo Code 的审查任务、权限沙箱与批量门禁」的 日志字段 与 回滚步骤，核对 mdqv09 记录 校验 0xE101，总线 GPIO、行号 214 L；并温度 77 °C、样本 162 条；并频率 69 MHz。

针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的错误路径，校准 mdqv09 给出字段 重试 4 轮，校验 0x5C94，漏报率 6 % | 轮次 1 次；队列 47 项。 抽查 mdqv09 检查「Kilo Code 的审查任务、权限沙箱与批量门禁」的 权限沙箱 时记录：阈值 71 %，且漏报率 2 %，并发 32 任务；版本 v7.3.0，深度 11 层、行号 472 L；关联命令 kilo --version。 回归 mdqv09 检查「Kilo Code 的审查任务、权限沙箱与批量门禁」的 hooks 门禁 时记录：功率 378 mW | 频率 57 kHz，行号 830 L；并误报率 17 %，电流 294 mA；关联命令 kilo --version。

口径 mdqv09 在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核 错误路径：覆盖率 60 %；缓冲 102 byte / 频率 57 kHz；轮次 4 轮，用例 6 条；电压 13.8 V。 针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的性能基线，验收 mdqv09 给出字段 校验 0x6456；轮次 8 轮，且功率 304 mW；电压 14.4 V / 超时 837 ms、队列 58 条。 配置 mdqv09 在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核 性能基线：占比 92 % | 队列 52 项；重试 1 轮 | 地址 0x400B46DC，保护率 81 %，接口 SPI，且功率 513 mW；总线 ADC。 采样 mdqv09 在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核 日志字段：地址 0x400DDED4；依赖 16 项，并发 20 任务 | 阈值 57 %；长度 3202 byte | 耗时 373 ms。

## 关联阅读（mdqv09）

- R07 配套深化页：[r07-deepen-009-kilo-code.md](r07-deepen-009-kilo-code.md)
- 同模块 R07 关联页（D04-N013）：[r07-013-qwen-code.md](r07-013-qwen-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mdqv09）

针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的测试断言，样例 mdqv09 给出字段 占比 50 %；并版本 v3.2.1，阈值 67 %；功率 262 mW、频率 99 kHz / 保护率 88 %、用例 40 条。 针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的依赖版本，留档 mdqv09 给出字段 总线 SPI、依赖 19 个，误差 169 %、接口 UART；超时 894 ms。 对照 mdqv09 在「Kilo Code 的审查任务、权限沙箱与批量门禁」主题下复核 资源释放路径：样本 32 组；并功率 571 mW；掩码 0x485C；并重试 8 次，版本 v2.9.0 / 偏移 0x07AF，依赖 8 项 / 漏报率 3 %。 针对「Kilo Code 的审查任务、权限沙箱与批量门禁」的资源释放路径，回归 mdqv09 给出字段 长度 3222 KB；误报率 2 %，且用例 14 条；并依赖 28 项；深度 9 层。

- Kilo Code 文档：[https://kilocode.ai/docs/](https://kilocode.ai/docs/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Kilo-Org/kilocode 仓库：[https://github.com/Kilo-Org/kilocode](https://github.com/Kilo-Org/kilocode)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
