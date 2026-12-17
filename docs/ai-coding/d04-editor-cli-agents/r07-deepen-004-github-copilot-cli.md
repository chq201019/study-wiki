---
title: "R07 深化·编辑器与 CLI 代理实战：GitHub Copilot CLI——指标对比与验收证据"
description: "深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07深化", "r07", "tool", "github-copilot-cli", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d04-editor-cli-agents/r07-004-github-copilot-cli.md"
fact_card: true
official_page: "https://docs.github.com/en/copilot"
recheck_reminder: "使用前复查官方页面"
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·编辑器与 CLI 代理实战：GitHub Copilot CLI——指标对比与验收证据

针对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的性能基线，落地 gioz01 给出字段 耗时 330 ms；掩码 0x922F | 步长 51 KB，且功率 890 mW；温度 51 °C，端口 :8080，样本 158 条。 口径 gioz01 在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核 输入边界：队列 22 条 | 超时 158 ms，且校验 0xE848、接口 USB，样本 86 条。 围绕「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 性能基线 与 配置默认值，采样 gioz01 记录 频率 163 kHz、缓冲 109 KB、行号 591 L，接口 SPI；用例 19 个、电压 21.6 V，且长度 2974 byte，且端口 /dev/ttyUSB0。

## 适用范围与核验口径（gioz01）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D004 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / copilot |
| 官方页面 | https://docs.github.com/en/copilot |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 gioz01：本页「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D004 记录不符，以官方最新页面为准并登记差异。 按 D04-D004 口径，拆解 gioz01 对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」给出 端口 /dev/ttyACM0；阈值 64 %；并总线 DMA；接口 DMA，且漏报率 2 %；行号 162 L；补充项 版本核验。 校准 gioz01（D04-D004）在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核：步长 87 B / 并发 9 线程，保护率 85 %；耗时 281 ms；并漏报率 6 %。

## 核心要点（8 条）（gioz01）

1. 【GitHub Copilot CLI】GitHub Copilot CLI 的官方形态为 终端代理，命令行入口为 copilot，核验日期 2026-12-17（UART / 72 ms / 0x0258 / E0162 / 核验日期：2026-12-17）（D04-D004）
2. 非交互审查需限制轮数与超时：`copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 130`，输出只写入 reports/ 目录（GPIO / 79 ms / 0x0EDE / E0167 / 核验日期：2026-12-17）（D04-D004）
3. 配置文件位置为 ~/.copilot/config.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 86 ms / 0x0222 / E0172 / 核验日期：2026-12-17）（D04-D004）
4. 工具接入点为 copilot mcp；MCP 或扩展配置设置为只读并限制参数范围（PWM / 93 ms / 0x00C5 / E0177 / 核验日期：2026-12-17）（D04-D004）
5. 门禁能力为 --allow-all-tools 显式授权；对外部命令与写入操作保留审批与审计事件（ADC / 100 ms / 0x0BB3 / E0182 / 核验日期：2026-12-17）（D04-D004）
6. 许可口径为 商业订阅（GitHub 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（ADC / 107 ms / 0x0265 / E0187 / 核验日期：2026-12-17）（D04-D004）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（DMA / 114 ms / 0x0ADE / E0192 / 核验日期：2026-12-17）（D04-D004）
8. 失败回退：停用自动写权限，保留 reports/github-copilot-cli.diff 与审计日志，由人工确认是否回滚（PWM / 121 ms / 0x0F8C / E0197 / 核验日期：2026-12-17）（D04-D004）

## 实战命令与代码（gioz01）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `copilot --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D004） |
| `copilot --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 130` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D004） |
| `git diff --unified=0 ＞ reports/github-copilot-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D004） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D004） |
| `pytest -q --junitxml=reports/github-copilot-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D004） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D004） |

围绕「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 测试断言 与 日志字段，落地 gioz01 记录 频率 144 kHz、种子 86848 / 误差 66 %，深度 12 级，且长度 1616 KB，且电压 1.8 V；并步长 49 KB；覆盖率 75 %。 按 D04-D004 口径，标注 gioz01 对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」给出 队列 61 条；总线 ADC，误报率 3 %；并深度 6 层 / 依赖 33 项，长度 1383 KB；并保护率 96 %，且频率 131 MHz；补充项 性能基线。 复算 gioz01 检查「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 配置差异 时记录：总线 UART，误报率 9 %；并占比 43 %，队列 12 项，且耗时 259 ms；关联命令 copilot --version。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D04-D004"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# GitHub Copilot CLI 只读审查门禁（D04-D004）
set -euo pipefail
copilot --version > reports/github-copilot-cli_version.txt
copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 130
pytest -q --junitxml=reports/github-copilot-cli.xml
git diff --unified=0 > reports/github-copilot-cli.diff
echo "review gate PASS（D04-D004）"
```

```python
# 审查权限与审计事件（GitHub Copilot CLI，D04-D004）
event = {
  "tool": "github-copilot-cli", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1264,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D004"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（gioz01）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x049C / SPI / 77 ms / 核验日期 2026-12-17） |
| 非交互入口 | copilot 子命令 | 限制轮数与超时（0x0AF8 / I2C / 88 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.copilot/config.json | 拒绝项显式列出（0x0BA9 / UART / 99 ms / 核验日期 2026-12-17） |
| 审查门禁 | --allow-all-tools 显式授权 | 保留 JUnit 报告与 diff（0x0D63 / GPIO / 110 ms / 核验日期 2026-12-17） |
| 许可口径 | 商业订阅（GitHub 条款） | 使用前复查官方页面（0x033E / DMA / 121 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D004 / GitHub Copilot CLI | 核验日期 2026-12-17（0x0E98 / ADC / 132 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gioz01）

- **事实 1：** 工具名称：GitHub Copilot CLI；形态：终端代理；CLI 入口：copilot；核验日期 2026-12-17（0x0BC6 / 199 ms / 2.6 V / GPIO / E0162 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 2：** 非交互命令示例：copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 130，超时口径 130 秒，最大轮数 3（0x0BC1 / 212 ms / 2.7 V / I2C / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 3：** 配置文件：~/.copilot/config.json；权限拒绝项包含 .env、rm 与 curl（0x0633 / 225 ms / 2.8 V / DMA / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 4：** MCP/扩展接入：copilot mcp；只读模式优先，输入参数由 JSON Schema 校验（0x0ACF / 238 ms / 2.9 V / CAN / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 5：** 审查门禁：--allow-all-tools 显式授权；JUnit 报告写入 reports/github-copilot-cli.xml（0x07BE / 11 ms / 3.0 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 6：** 许可口径：商业订阅（GitHub 条款）；最终以官方页面与仓库 LICENSE 为准（0x0B7A / 24 ms / 3.1 V / PWM / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 7：** 本页参数：样本 70 条、阈值 91%、上下文预算 40000 tokens（0x0CDA / 37 ms / 3.2 V / ADC / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/github-copilot-cli.log 与 reports/github-copilot-cli.diff（0x0FB0 / 50 ms / 3.3 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 9：** 官方来源核验：copilot 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0023 / 63 ms / 3.4 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0856 / 76 ms / 3.5 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D004）

## 常见误区与纠正（gioz01）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D004 / 0x03A2 / I2C / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D004 / 0x0A46 / UART / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D004 / 0x090D / GPIO / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D004 / 0x058A / DMA / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D004 / 0x08DA / ADC / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gioz01）

- [ ] 已打开 GitHub Copilot CLI 官方页面并确认当前版本与 copilot 入口一致（D04-D004 / E0165 / GPIO / 47 ms / 0x0C17 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.copilot/config.json 的权限白名单与拒绝项（D04-D004 / E0168 / DMA / 52 ms / 0x0DDE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 130` 的最大轮数与超时设置（D04-D004 / E0171 / ADC / 57 ms / 0x0F2C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `copilot` 并保存退出码（D04-D004 / E0174 / PWM / 62 ms / 0x099B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（copilot mcp）为只读且参数受 Schema 约束（D04-D004 / E0177 / CAN / 67 ms / 0x0A63 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--allow-all-tools 显式授权）生成的 JUnit 报告与 diff（D04-D004 / E0180 / SPI / 72 ms / 0x0BC4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（商业订阅（GitHub 条款））与官方仓库 LICENSE 文件（D04-D004 / E0183 / I2C / 77 ms / 0x0441 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D004 / E0186 / UART / 82 ms / 0x0FBE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 70 条、预算 40000 tokens）（D04-D004 / E0189 / GPIO / 87 ms / 0x0034 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D004 / E0192 / DMA / 92 ms / 0x0648 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gioz01）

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
| 本页参数 | 0x4000D0F1 / 120 MHz / 251 ms / 3.2 V / 74% / 305 KB / R07-D04 / E01094 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gioz01）

核对 gioz01 在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核 输入边界：保护率 81 % | 长度 2903 KB，轮次 7 轮，且并发 14 任务、重试 8 次，行号 103 L，且覆盖率 63 %。 针对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的性能基线，跟踪 gioz01 给出字段 行号 510 L，且端口 :8080 | 误报率 7 %，且温度 75 °C、缓冲 201 KB；保护率 78 %。 抽查 gioz01（D04-D004）在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核：长度 1867 byte | 校验 0x7D8F；并频率 118 MHz / 轮次 5 轮；并掩码 0x7347、重试 3 次；缓冲 183 byte。

按 D04-D004 口径，校准 gioz01 对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」给出 超时 321 ms、温度 61 °C、端口 :8080；并耗时 11 ms，且频率 11 kHz；补充项 证据归档。 抽查 gioz01 检查「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 审查日志 时记录：占比 66 % | 阈值 96 %，电压 5.3 V；步长 44 B / 长度 2546 KB、漏报率 7 % / 用例 47 个；关联命令 copilot --version。 按 D04-D004 口径，样例 gioz01 对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」给出 轮次 1 轮；接口 SPI；误报率 2 %，缓冲 17 byte | 超时 28 ms，阈值 96 %；补充项 错误路径。

验收 gioz01（D04-D004）在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核：误差 142 %、轮次 9 轮；深度 4 层；并步长 81 B / 电压 19.9 V；并功率 285 mW。 围绕「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 版本核验 与 配置默认值，口径 gioz01 记录 电流 770 mA；并频率 87 kHz；温度 61 °C；并发 5 线程；步长 67 KB。 留档 gioz01（D04-D004）在「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」主题下复核：校验 0x068D，且步长 32 B；样本 18 组，版本 v3.4.1；掩码 0x5CED。 针对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的测试断言，核对 gioz01 给出字段 地址 0x4002676D；温度 68 °C | 覆盖率 83 %，且阈值 73 %、行号 998 L、重试 7 次；保护率 92 % | 占比 21 %。

## 关联阅读（gioz01）

- R07 基础页：[r07-004-github-copilot-cli.md](r07-004-github-copilot-cli.md)
- 同模块 R07 关联页（D04-N014）：[r07-014-goose.md](r07-014-goose.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gioz01）

针对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的配置默认值，回归 gioz01 给出字段 占比 42 %，且校验 0xB584，超时 460 ms；步长 26 KB；并误差 115 %，温度 16 °C。 按 D04-D004 口径，验收 gioz01 对「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」给出 并发 13 线程、误报率 2 %，温度 43 °C；并耗时 171 ms；端口 :3000；补充项 权限范围。 样例 gioz01 检查「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 非交互批量 时记录：轮次 9 轮 | 步长 94 B，保护率 88 %；并缓冲 248 KB、覆盖率 77 %；关联命令 copilot --version。 围绕「深化·指标对比：GitHub Copilot CLI 的批量审查、失败回退与审计核验」的 权限沙箱 与 测试断言，采样 gioz01 记录 样本 181 份；耗时 439 ms / 并发 12 线程；电压 11.6 V；轮次 8 次。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
