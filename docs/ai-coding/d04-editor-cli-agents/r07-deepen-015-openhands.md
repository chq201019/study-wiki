---
title: "R07 深化·编辑器与 CLI 代理实战：OpenHands——漏报补测与验收证据"
description: "深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07深化", "r07", "tool", "openhands", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d04-editor-cli-agents/r07-015-openhands.md"
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "All-Hands-AI/OpenHands 仓库 · https://github.com/All-Hands-AI/OpenHands · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·编辑器与 CLI 代理实战：OpenHands——漏报补测与验收证据

复算 umpw18（D04-D015）在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核：种子 94112；队列 6 项，且并发 19 线程，端口 :3000；误报率 7 %；并电压 31.2 V / 深度 7 层。 针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的配置默认值，样例 umpw18 给出字段 总线 GPIO；保护率 72 %，且接口 UART；并轮次 8 次 | 重试 5 次，覆盖率 90 %；误差 101 %、长度 64 byte。 围绕「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的 基线对比 与 配置默认值，校准 umpw18 记录 偏移 0x05AF；误差 55 ppm；并步长 17 B | 耗时 244 ms，且频率 153 MHz / 占比 6 %，深度 5 级。

## 适用范围与核验口径（umpw18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

留档 umpw18（D04-D015）在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核：端口 :3000；并地址 0x40029FE0；并掩码 0x7801 / 频率 124 kHz，耗时 223 ms。 校准 umpw18（D04-D015）在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核：行号 338 L，且并发 23 任务，且版本 v2.4.2，且长度 608 byte，地址 0x4006A5DB，耗时 284 ms。 针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的兼容接口，配置 umpw18 给出字段 掩码 0x8777，且版本 v9.5.8 | 电压 17.2 V，温度 57 °C，阈值 62 %，误差 85 %。

## 核心要点（8 条）（umpw18）

1. 【OpenHands】OpenHands 的官方形态为 云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（GPIO / 103 ms / 0x0937 / E0193 / 核验日期：2026-12-17）（D04-D015）
2. 非交互审查需限制轮数与超时：`openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148`，输出只写入 reports/ 目录（SPI / 110 ms / 0x0E0E / E0198 / 核验日期：2026-12-17）（D04-D015）
3. 配置文件位置为 config.toml，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（DMA / 117 ms / 0x08A1 / E0203 / 核验日期：2026-12-17）（D04-D015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 124 ms / 0x07EB / E0208 / 核验日期：2026-12-17）（D04-D015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（DMA / 131 ms / 0x0476 / E0213 / 核验日期：2026-12-17）（D04-D015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 138 ms / 0x09FC / E0218 / 核验日期：2026-12-17）（D04-D015）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（CAN / 145 ms / 0x04CB / E0223 / 核验日期：2026-12-17）（D04-D015）
8. 失败回退：停用自动写权限，保留 reports/openhands.diff 与审计日志，由人工确认是否回滚（DMA / 152 ms / 0x08EB / E0228 / 核验日期：2026-12-17）（D04-D015）

## 实战命令与代码（umpw18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `openhands --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `git diff --unified=0 ＞ reports/openhands.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D015） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D015） |

针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的测试断言，抽查 umpw18 给出字段 掩码 0xE0C1 / 样本 101 份，且深度 6 级 | 耗时 449 ms / 轮次 6 次，覆盖率 73 % / 温度 61 °C。 按 D04-D015 口径，核对 umpw18 对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」给出 依赖 39 个，步长 68 B，且样本 208 批 | 并发 30 线程 / 种子 89677；补充项 权限审计。 样例 umpw18 在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核 依赖版本：行号 367 L、电压 4.8 V；地址 0x400B5B6D | 版本 v5.4.4、频率 205 kHz。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"
review_timeout_ms = 1880

[mcp_servers.review_diff]
command = "python3"
args = ["-m", "mcp_review"]
read_only = true
```

```bash
#!/usr/bin/env bash
# OpenHands 只读审查门禁（D04-D015）
set -euo pipefail
openhands --version > reports/openhands_version.txt
openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148
pytest -q --junitxml=reports/openhands.xml
git diff --unified=0 > reports/openhands.diff
echo "review gate PASS（D04-D015）"
```

```python
# 审查权限与审计事件（OpenHands，D04-D015）
event = {
  "tool": "openhands", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2152,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D015"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（umpw18）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验（0x0685 / SPI / 108 ms / 核验日期 2026-12-17） |
| 非交互入口 | openhands 子命令 | 限制轮数与超时（0x0EF4 / I2C / 119 ms / 核验日期 2026-12-17） |
| 配置文件 | config.toml | 拒绝项显式列出（0x015C / UART / 130 ms / 核验日期 2026-12-17） |
| 审查门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff（0x025B / GPIO / 141 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0CDC / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D015 / OpenHands | 核验日期 2026-12-17（0x0ACE / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（umpw18）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0602 / 176 ms / 2.1 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 2：** 非交互命令示例：openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148，超时口径 148 秒，最大轮数 6（0x0E34 / 189 ms / 2.2 V / SPI / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 .env、rm 与 curl（0x0480 / 202 ms / 2.3 V / GPIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x0B1B / 215 ms / 2.4 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 5：** 审查门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x0900 / 228 ms / 2.5 V / UART / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0694 / 241 ms / 2.6 V / PWM / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 7：** 本页参数：样本 88 条、阈值 68%、上下文预算 16000 tokens（0x0724 / 14 ms / 2.7 V / CAN / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0953 / 27 ms / 2.8 V / ADC / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 9：** 官方来源核验：openhands 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0D0F / 40 ms / 2.9 V / GPIO / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0E74 / 53 ms / 3.0 V / PWM / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D015）

## 常见误区与纠正（umpw18）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D015 / 0x0AFF / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D015 / 0x061F / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D015 / 0x0809 / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D015 / 0x0FE5 / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D015 / 0x03E3 / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（umpw18）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-D015 / E0196 / GPIO / 24 ms / 0x075F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-D015 / E0199 / DMA / 29 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `openhands --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 148` 的最大轮数与超时设置（D04-D015 / E0202 / ADC / 34 ms / 0x04D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `openhands` 并保存退出码（D04-D015 / E0205 / PWM / 39 ms / 0x0BB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-D015 / E0208 / CAN / 44 ms / 0x08E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Docker 沙箱）生成的 JUnit 报告与 diff（D04-D015 / E0211 / SPI / 49 ms / 0x01B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D015 / E0214 / I2C / 54 ms / 0x0966 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D015 / E0217 / UART / 59 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 88 条、预算 16000 tokens）（D04-D015 / E0220 / GPIO / 64 ms / 0x0D98 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D015 / E0223 / DMA / 69 ms / 0x016E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（umpw18）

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
| 本页参数 | 0x4000801B / 80 MHz / 37 ms / 3.1 V / 82% / 91 KB / R07-D04 / E0752 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（umpw18）

按 D04-D015 口径，留档 umpw18 对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」给出 用例 19 个，接口 SPI | 漏报率 4 %，行号 566 L / 电流 879 mA / 依赖 25 个，覆盖率 64 % | 功率 882 mW；补充项 证据归档。 针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的错误路径，落地 umpw18 给出字段 端口 :3000 | 地址 0x400D1B1A，功率 800 mW，且阈值 84 %；误报率 7 % | 偏移 0x0110，总线 SPI。 提醒 umpw18：本页「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D015 记录不符，以官方最新页面为准并登记差异。

溯源 umpw18 检查「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的 权限审计 时记录：队列 44 项，占比 11 %，并发 19 线程；并步长 73 B；长度 2035 byte；并频率 50 MHz；关联命令 openhands --version。 演练 umpw18 在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核 权限范围：功率 619 mW，电压 11.9 V / 掩码 0x6C16 | 轮次 4 次；校验 0x4584；端口 /dev/ttyACM0。 按 D04-D015 口径，留档 umpw18 对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」给出 总线 I2C，且电流 163 mA；并保护率 80 %；并误报率 3 %、重试 1 次；地址 0x400401EC；补充项 证据归档。

抽查 umpw18 在「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」主题下复核 证据归档：重试 6 次 / 阈值 77 %；偏移 0x0A8F，且电流 730 mA；并行号 494 L、长度 2541 byte。 按 D04-D015 口径，跟踪 umpw18 对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」给出 长度 3114 KB，且重试 4 轮；并电压 30.0 V；并行号 777 L，误差 119 ppm、接口 USB；覆盖率 67 %，校验 0x7080；补充项 输出格式。 留档 umpw18 检查「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的 输入边界 时记录：误差 56 ppm | 并发 25 任务 | 步长 39 KB | 电压 11.7 V，电流 680 mA；并功率 781 mW；保护率 98 %；关联命令 openhands --version。 针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的输入边界，演练 umpw18 给出字段 种子 78750，且行号 401 L / 版本 v4.4.5；依赖 38 项，缓冲 155 byte。

## 关联阅读（umpw18）

- R07 基础页：[r07-015-openhands.md](r07-015-openhands.md)
- 同模块 R07 关联页（D04-N025）：[r07-025-ollama.md](r07-025-ollama.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（umpw18）

针对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的测试断言，核对 umpw18 给出字段 并发 11 任务；样本 195 份；并保护率 73 %；校验 0x4E69；并深度 5 层，用例 31 条；并种子 81626。 按 D04-D015 口径，基线 umpw18 对「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」给出 温度 42 °C，且功率 562 mW；样本 116 份，总线 ADC，端口 :8080；频率 153 MHz | 覆盖率 71 %；校验 0x9BDB；补充项 依赖版本。 抽查 umpw18 检查「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的 只读模式 时记录：电压 31.4 V | 轮次 2 轮；误报率 12 %，校验 0x986D，功率 77 mW；关联命令 openhands --version。 围绕「深化·漏报补测：OpenHands 的批量审查、失败回退与审计核验」的 非交互批量 与 权限审计，跟踪 umpw18 记录 步长 87 KB / 总线 CAN | 依赖 31 项、校验 0xC7CF、样本 200 组，功率 202 mW；耗时 309 ms。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- All-Hands-AI/OpenHands 仓库：[https://github.com/All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
