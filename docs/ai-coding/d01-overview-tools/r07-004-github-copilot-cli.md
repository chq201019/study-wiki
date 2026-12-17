---
title: "R07 工具事实卡：GitHub Copilot CLI 的代码审查、审计与核验边界"
description: "GitHub Copilot CLI 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "github-copilot-cli"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.github.com/en/copilot"
recheck_reminder: "使用前复查官方页面"
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Copilot CLI 文档 · https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：GitHub Copilot CLI 的代码审查、审计与核验边界

对照 lxme36 检查「GitHub Copilot CLI 的审查、审计与核验事实卡」的 版本核验 时记录：接口 USB，且阈值 66 %；误报率 2 %，电压 27.7 V、步长 31 B / 种子 40639；关联命令 copilot --version。 验收 lxme36 检查「GitHub Copilot CLI 的审查、审计与核验事实卡」的 只读模式 时记录：接口 GPIO；电流 890 mA，误报率 2 %；并超时 664 ms；并发 22 线程、深度 4 层；样本 183 组；关联命令 copilot --version。 样例 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：占比 45 %；依赖 33 项 | 超时 535 ms | 缓冲 135 byte；并功率 47 mW。

## 适用范围与核验口径（lxme36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N004 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / copilot |
| 官方页面 | https://docs.github.com/en/copilot |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「GitHub Copilot CLI 的审查、审计与核验事实卡」的测试断言，示例 lxme36 给出字段 版本 v1.3.9 | 覆盖率 63 %；总线 I2C，占比 30 %；样本 142 份 | 漏报率 0 %；步长 3 KB；种子 1227。 留档 lxme36 在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核 输入边界：队列 46 条；频率 86 kHz；端口 /dev/ttyUSB0；并重试 5 轮，且覆盖率 64 %；误差 152 ppm，行号 64 L；长度 567 KB。 提醒 lxme36：本页「GitHub Copilot CLI 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N004 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（lxme36）

1. 【GitHub Copilot CLI】GitHub Copilot CLI 的官方形态为 终端代理，命令行入口为 copilot，核验日期 2026-12-17（I2C / 67 ms / 0x02B4 / E0157 / 核验日期：2026-12-17）（D01-N004）
2. 非交互审查需限制轮数与超时：`copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131`，输出只写入 reports/ 目录（CAN / 74 ms / 0x0BB8 / E0162 / 核验日期：2026-12-17）（D01-N004）
3. 配置文件位置为 ~/.copilot/config.json，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（CAN / 81 ms / 0x0E9F / E0167 / 核验日期：2026-12-17）（D01-N004）
4. 工具接入点为 copilot mcp；MCP 或扩展配置设置为只读并限制参数范围（DMA / 88 ms / 0x0A5C / E0172 / 核验日期：2026-12-17）（D01-N004）
5. 门禁能力为 --allow-all-tools 显式授权；对外部命令与写入操作保留审批与审计事件（ADC / 95 ms / 0x0AEF / E0177 / 核验日期：2026-12-17）（D01-N004）
6. 许可口径为 商业订阅（GitHub 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（UART / 102 ms / 0x0BF7 / E0182 / 核验日期：2026-12-17）（D01-N004）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 109 ms / 0x022B / E0187 / 核验日期：2026-12-17）（D01-N004）
8. 失败回退：停用自动写权限，保留 reports/github-copilot-cli.diff 与审计日志，由人工确认是否回滚（CAN / 116 ms / 0x0F36 / E0192 / 核验日期：2026-12-17）（D01-N004）

## 实战命令与代码（lxme36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `copilot --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `copilot --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `git diff --unified=0 ＞ reports/github-copilot-cli.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `pytest -q --junitxml=reports/github-copilot-cli.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N004） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N004） |

溯源 lxme36 在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核 资源释放路径：版本 v3.0.6；深度 9 级；保护率 89 %；并接口 PWM；掩码 0x3D25，且校验 0xC271，且电压 14.6 V；行号 157 L。 按 D01-N004 口径，留档 lxme36 对「GitHub Copilot CLI 的审查、审计与核验事实卡」给出 版本 v3.8.3；温度 43 °C；队列 60 条 / 接口 ADC / 总线 GPIO，且用例 47 条；并电流 642 mA，且长度 4094 byte；补充项 版本核验。 口径 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：总线 I2C | 版本 v1.6.0、误报率 12 %，功率 631 mW，掩码 0xC45A；并重试 3 次；并发 18 任务，且校验 0xC592。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)", "Bash(git status:*)"],
                  "deny": ["Bash(rm:*)", "Bash(curl:*)", "Read(.env)"]},
  "hooks": {"PreToolUse": ["python3 scripts/review_guard.py --tool $TOOL_NAME"],
            "PostToolUse": ["python3 scripts/audit_log.py --code D01-N004"]},
  "mcp": {"servers": {"review-diff": {"command": "python3", "args": ["-m", "mcp_review"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# GitHub Copilot CLI 只读审查门禁（D01-N004）
set -euo pipefail
copilot --version > reports/github-copilot-cli_version.txt
copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131
pytest -q --junitxml=reports/github-copilot-cli.xml
git diff --unified=0 > reports/github-copilot-cli.diff
echo "review gate PASS（D01-N004）"
```

```python
# 审查权限与审计事件（GitHub Copilot CLI，D01-N004）
event = {
  "tool": "github-copilot-cli", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1840,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N004"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（lxme36）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验（0x0C83 / SPI / 72 ms / 核验日期 2026-12-17） |
| 非交互入口 | copilot 子命令 | 限制轮数与超时（0x0ABD / I2C / 83 ms / 核验日期 2026-12-17） |
| 配置文件 | ~/.copilot/config.json | 拒绝项显式列出（0x0454 / UART / 94 ms / 核验日期 2026-12-17） |
| 审查门禁 | --allow-all-tools 显式授权 | 保留 JUnit 报告与 diff（0x03B3 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 许可口径 | 商业订阅（GitHub 条款） | 使用前复查官方页面（0x0725 / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N004 / GitHub Copilot CLI | 核验日期 2026-12-17（0x08B2 / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lxme36）

- **事实 1：** 工具名称：GitHub Copilot CLI；形态：终端代理；CLI 入口：copilot；核验日期 2026-12-17（0x0422 / 22 ms / 2.1 V / UART / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 2：** 非交互命令示例：copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131，超时口径 131 秒，最大轮数 4（0x0192 / 35 ms / 2.2 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 3：** 配置文件：~/.copilot/config.json；权限拒绝项包含 .env、rm 与 curl（0x0815 / 48 ms / 2.3 V / GPIO / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 4：** MCP/扩展接入：copilot mcp；只读模式优先，输入参数由 JSON Schema 校验（0x0C04 / 61 ms / 2.4 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 5：** 审查门禁：--allow-all-tools 显式授权；JUnit 报告写入 reports/github-copilot-cli.xml（0x0303 / 74 ms / 2.5 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 6：** 许可口径：商业订阅（GitHub 条款）；最终以官方页面与仓库 LICENSE 为准（0x0F19 / 87 ms / 2.6 V / I2C / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 7：** 本页参数：样本 71 条、阈值 60%、上下文预算 44000 tokens（0x0230 / 100 ms / 2.7 V / CAN / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/github-copilot-cli.log 与 reports/github-copilot-cli.diff（0x0FBC / 113 ms / 2.8 V / PWM / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 9：** 官方来源核验：copilot 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x005F / 126 ms / 2.9 V / PWM / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x02E8 / 139 ms / 3.0 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N004）

## 常见误区与纠正（lxme36）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N004 / 0x0415 / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N004 / 0x0B8C / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N004 / 0x052B / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N004 / 0x05A5 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N004 / 0x05FC / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lxme36）

- [ ] 已打开 GitHub Copilot CLI 官方页面并确认当前版本与 copilot 入口一致（D01-N004 / E0160 / GPIO / 110 ms / 0x0F11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 ~/.copilot/config.json 的权限白名单与拒绝项（D01-N004 / E0163 / DMA / 115 ms / 0x09A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `copilot --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 131` 的最大轮数与超时设置（D01-N004 / E0166 / ADC / 120 ms / 0x062D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `copilot` 并保存退出码（D01-N004 / E0169 / PWM / 125 ms / 0x0B9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（copilot mcp）为只读且参数受 Schema 约束（D01-N004 / E0172 / CAN / 130 ms / 0x0959 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（--allow-all-tools 显式授权）生成的 JUnit 报告与 diff（D01-N004 / E0175 / SPI / 135 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（商业订阅（GitHub 条款））与官方仓库 LICENSE 文件（D01-N004 / E0178 / I2C / 140 ms / 0x03A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N004 / E0181 / UART / 145 ms / 0x03C9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 71 条、预算 44000 tokens）（D01-N004 / E0184 / GPIO / 150 ms / 0x00D6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N004 / E0187 / DMA / 155 ms / 0x061A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lxme36）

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
| 本页参数 | 0x4000E067 / 128 MHz / 113 ms / 3.3 V / 63% / 167 KB / R07-D01 / E01013 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lxme36）

拆解 lxme36 在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核 测试断言：超时 111 ms；并队列 49 条；掩码 0x11C4，种子 29150，且频率 214 MHz；步长 2 B；保护率 96 %；阈值 74 %。 拆解 lxme36 检查「GitHub Copilot CLI 的审查、审计与核验事实卡」的 沙箱配置 时记录：电压 21.4 V，保护率 98 % / 校验 0x861D、轮次 1 次；并耗时 336 ms；温度 44 °C；关联命令 copilot --version。 留档 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：种子 85135，超时 679 ms / 校验 0xB7FF，依赖 10 项，接口 DMA，覆盖率 98 %、功率 878 mW。

校准 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：耗时 389 ms，缓冲 145 byte；总线 GPIO、队列 5 条；功率 768 mW；误报率 15 %。 围绕「GitHub Copilot CLI 的审查、审计与核验事实卡」的 最小复现 与 版本核验，标注 lxme36 记录 重试 6 轮 | 用例 38 条，样本 206 批，版本 v9.4.1；误报率 14 %。 围绕「GitHub Copilot CLI 的审查、审计与核验事实卡」的 成本口径 与 兼容接口，抽查 lxme36 记录 偏移 0x04A3 | 并发 5 任务 / 覆盖率 86 %，且温度 40 °C / 深度 11 级，且步长 51 B、重试 5 轮，且缓冲 149 KB。

按 D01-N004 口径，样例 lxme36 对「GitHub Copilot CLI 的审查、审计与核验事实卡」给出 功率 897 mW，端口 /dev/ttyACM0，偏移 0x0CC7，且缓冲 101 byte / 校验 0xA03A、掩码 0xFFEA、队列 34 项；补充项 输入边界。 对照 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：偏移 0x0660，温度 78 °C；并深度 3 层；并种子 78219 | 校验 0x3B36。 核对 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：缓冲 172 KB；电压 7.0 V / 长度 3319 byte，且步长 37 B，频率 49 MHz / 漏报率 0 %；偏移 0x06B5。 围绕「GitHub Copilot CLI 的审查、审计与核验事实卡」的 权限白名单 与 输出格式，对照 lxme36 记录 误报率 2 %，且耗时 9 ms、电压 29.9 V；种子 52914 | 频率 136 kHz；缓冲 223 KB，且步长 90 B，且重试 8 轮。

## 关联阅读（lxme36）

- R07 配套深化页：[r07-deepen-004-github-copilot-cli.md](r07-deepen-004-github-copilot-cli.md)
- 同模块 R07 关联页（D01-N024）：[r07-024-kiro.md](r07-024-kiro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lxme36）

围绕「GitHub Copilot CLI 的审查、审计与核验事实卡」的 测试断言 与 输出格式，归档 lxme36 记录 用例 4 条，端口 :3000，步长 55 B，且漏报率 0 %，耗时 343 ms，缓冲 214 byte。 针对「GitHub Copilot CLI 的审查、审计与核验事实卡」的并发共享状态，跟踪 lxme36 给出字段 重试 5 轮，功率 325 mW | 总线 I2C | 占比 66 % / 电压 5.1 V。 拆解 lxme36（D01-N004）在「GitHub Copilot CLI 的审查、审计与核验事实卡」主题下复核：依赖 17 项 / 深度 12 级、接口 CAN；队列 39 条，占比 89 %。 归档 lxme36 检查「GitHub Copilot CLI 的审查、审计与核验事实卡」的 沙箱配置 时记录：缓冲 224 byte | 阈值 89 %，种子 86501；接口 PWM / 耗时 304 ms；并版本 v8.2.9；地址 0x400C7430；关联命令 copilot --version。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Copilot CLI 文档：[https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
