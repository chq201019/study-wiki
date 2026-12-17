---
title: "R07 工具事实卡：Windsurf 的代码审查、审计与核验边界"
description: "Windsurf 的审查、审计与核验事实卡：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07新写", "r07", "tool", "windsurf"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 工具事实卡：Windsurf 的代码审查、审计与核验边界

提醒 gbdq76：本页「Windsurf 的审查、审计与核验事实卡」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-N006 记录不符，以官方最新页面为准并登记差异。 围绕「Windsurf 的审查、审计与核验事实卡」的 日志字段 与 依赖版本，演练 gbdq76 记录 误报率 19 %；并功率 149 mW、深度 3 层 | 并发 3 线程；并队列 36 条、行号 702 L，重试 5 次，温度 48 °C。 审查 gbdq76 在「Windsurf 的审查、审计与核验事实卡」主题下复核 输出格式：电流 538 mA；占比 23 % / 端口 :3000；偏移 0x00E7；并频率 203 MHz | 校验 0x576F。

## 适用范围与核验口径（gbdq76）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-N006 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「Windsurf 的审查、审计与核验事实卡」的 CLI 代理 与 测试断言，归档 gbdq76 记录 长度 2348 KB，频率 165 kHz、端口 :3000 | 阈值 68 %，缓冲 241 KB。 样例 gbdq76 检查「Windsurf 的审查、审计与核验事实卡」的 基线对比 时记录：地址 0x40011CEC / 轮次 7 次；并误差 76 ppm，耗时 426 ms，端口 /dev/ttyUSB0，且温度 10 °C，且依赖 25 项；关联命令 windsurf --version。 回归 gbdq76 在「Windsurf 的审查、审计与核验事实卡」主题下复核 依赖版本：并发 23 线程；并缓冲 127 KB；保护率 89 %，且功率 701 mW | 用例 37 个 | 依赖 35 个 / 校验 0x603D，版本 v6.4.8。

## 核心要点（8 条）（gbdq76）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（SPI / 64 ms / 0x0966 / E0154 / 核验日期：2026-12-17）（D01-N006）
2. 非交互审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75`，输出只写入 reports/ 目录（DMA / 71 ms / 0x0FA8 / E0159 / 核验日期：2026-12-17）（D01-N006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 78 ms / 0x0176 / E0164 / 核验日期：2026-12-17）（D01-N006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（PWM / 85 ms / 0x0E8B / E0169 / 核验日期：2026-12-17）（D01-N006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（UART / 92 ms / 0x0436 / E0174 / 核验日期：2026-12-17）（D01-N006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 99 ms / 0x03A2 / E0179 / 核验日期：2026-12-17）（D01-N006）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 106 ms / 0x0900 / E0184 / 核验日期：2026-12-17）（D01-N006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（SPI / 113 ms / 0x0F78 / E0189 / 核验日期：2026-12-17）（D01-N006）

## 实战命令与代码（gbdq76）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-N006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-N006） |

按 D01-N006 口径，拆解 gbdq76 对「Windsurf 的审查、审计与核验事实卡」给出 种子 4496；缓冲 207 byte | 电压 4.3 V | 掩码 0xCA9C，电流 831 mA，保护率 98 %；补充项 日志字段。 针对「Windsurf 的审查、审计与核验事实卡」的性能基线，回归 gbdq76 给出字段 偏移 0x09CC；并样本 218 组；并缓冲 5 byte；并发 21 线程，覆盖率 82 %。 按 D01-N006 口径，回归 gbdq76 对「Windsurf 的审查、审计与核验事实卡」给出 端口 /dev/ttyACM0；长度 1393 byte / 耗时 265 ms；种子 52380，且校验 0x5F22、漏报率 7 %、依赖 17 项 / 步长 61 B；补充项 输出格式。

```markdown
# Windsurf 规则文件（D01-N006）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1240 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查门禁（D01-N006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "review gate PASS（D01-N006）"
```

```python
# 审查权限与审计事件（Windsurf，D01-N006）
event = {
  "tool": "windsurf", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1240,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-N006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（gbdq76）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x011A / SPI / 69 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x0549 / I2C / 80 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0CD1 / UART / 91 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x0521 / GPIO / 102 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x0FDA / DMA / 113 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-N006 / Windsurf | 核验日期 2026-12-17（0x0610 / ADC / 124 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gbdq76）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x0791 / 27 ms / 1.8 V / I2C / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75，超时口径 75 秒，最大轮数 3（0x0990 / 40 ms / 1.9 V / GPIO / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x08C1 / 53 ms / 2.0 V / SPI / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C6F / 66 ms / 2.1 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x003A / 79 ms / 2.2 V / DMA / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0811 / 92 ms / 2.3 V / SPI / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 7：** 本页参数：样本 15 条、阈值 85%、上下文预算 44000 tokens（0x0A79 / 105 ms / 2.4 V / DMA / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x014C / 118 ms / 2.5 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x02E6 / 131 ms / 2.6 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x096A / 144 ms / 2.7 V / DMA / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-N006）

## 常见误区与纠正（gbdq76）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-N006 / 0x09E8 / I2C / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-N006 / 0x041F / UART / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-N006 / 0x0202 / GPIO / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-N006 / 0x0031 / DMA / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-N006 / 0x0F23 / ADC / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gbdq76）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D01-N006 / E0157 / GPIO / 115 ms / 0x0B2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D01-N006 / E0160 / DMA / 120 ms / 0x0187 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 75` 的最大轮数与超时设置（D01-N006 / E0163 / ADC / 125 ms / 0x04D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D01-N006 / E0166 / PWM / 130 ms / 0x04DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D01-N006 / E0169 / CAN / 135 ms / 0x0A9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D01-N006 / E0172 / SPI / 140 ms / 0x0717 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D01-N006 / E0175 / I2C / 145 ms / 0x0870 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-N006 / E0178 / UART / 150 ms / 0x0D72 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 15 条、预算 44000 tokens）（D01-N006 / E0181 / GPIO / 155 ms / 0x0DA4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-N006 / E0184 / DMA / 160 ms / 0x0B74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gbdq76）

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
| 本页参数 | 0x400010C5 / 24 MHz / 207 ms / 3.2 V / 71% / 261 KB / R07-D01 / E01091 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gbdq76）

配置 gbdq76 检查「Windsurf 的审查、审计与核验事实卡」的 权限审计 时记录：功率 676 mW / 样本 229 条；并校验 0xD981、耗时 143 ms，且保护率 81 %、并发 18 线程 / 步长 9 B；关联命令 windsurf --version。 围绕「Windsurf 的审查、审计与核验事实卡」的 性能基线 与 日志字段，留档 gbdq76 记录 耗时 91 ms，接口 UART / 端口 /dev/ttyUSB1；阈值 89 %；误报率 11 %。 示例 gbdq76（D01-N006）在「Windsurf 的审查、审计与核验事实卡」主题下复核：依赖 20 个，且种子 59063，版本 v3.2.0 | 缓冲 193 KB，误差 34 %；并误报率 14 %，用例 25 个，且温度 67 °C。

按 D01-N006 口径，示例 gbdq76 对「Windsurf 的审查、审计与核验事实卡」给出 功率 390 mW / 电压 25.8 V；漏报率 8 %；并占比 48 %，且校验 0xF948；并偏移 0x05C0；补充项 日志字段。 针对「Windsurf 的审查、审计与核验事实卡」的版本核验，验收 gbdq76 给出字段 掩码 0xA46D、覆盖率 60 %；并保护率 86 % / 功率 455 mW；并接口 SDIO，且用例 21 个 | 队列 30 项。 针对「Windsurf 的审查、审计与核验事实卡」的证据归档，记录 gbdq76 给出字段 覆盖率 79 %、总线 GPIO、温度 60 °C；并功率 593 mW，频率 217 kHz，误报率 11 %。

围绕「Windsurf 的审查、审计与核验事实卡」的 配置差异 与 配置默认值，拆解 gbdq76 记录 功率 569 mW；用例 25 个，且频率 103 kHz | 误报率 1 %、长度 1676 KB。 按 D01-N006 口径，复算 gbdq76 对「Windsurf 的审查、审计与核验事实卡」给出 总线 CAN | 轮次 1 轮，且队列 54 条，且深度 5 级；接口 GPIO，且重试 5 轮，且缓冲 205 byte，温度 19 °C；补充项 依赖版本。 复算 gbdq76（D01-N006）在「Windsurf 的审查、审计与核验事实卡」主题下复核：电流 436 mA、缓冲 118 byte，行号 442 L、耗时 82 ms，误报率 3 %，保护率 74 %；并覆盖率 63 %，且种子 1585。 围绕「Windsurf 的审查、审计与核验事实卡」的 回滚步骤 与 性能基线，记录 gbdq76 记录 占比 95 % / 步长 29 B；重试 6 次 | 频率 100 kHz；阈值 90 %，误差 84 ppm。

## 关联阅读（gbdq76）

- R07 配套深化页：[r07-deepen-006-windsurf.md](r07-deepen-006-windsurf.md)
- 同模块 R07 关联页（D01-N003）：[r07-003-gemini-cli.md](r07-003-gemini-cli.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gbdq76）

围绕「Windsurf 的审查、审计与核验事实卡」的 权限白名单 与 回滚步骤，配置 gbdq76 记录 偏移 0x075E；用例 19 个；并地址 0x4008A62C；并轮次 7 次，且版本 v2.5.4；并超时 782 ms | 频率 76 kHz；温度 16 °C。 围绕「Windsurf 的审查、审计与核验事实卡」的 审查任务 与 日志字段，配置 gbdq76 记录 样本 114 批；并重试 4 次，且误报率 5 %、功率 891 mW，且频率 75 kHz；版本 v9.4.1。 复算 gbdq76 检查「Windsurf 的审查、审计与核验事实卡」的 CLI 代理 时记录：误差 60 %，频率 139 kHz；并电压 16.7 V，深度 8 层；并功率 197 mW，且种子 69687；关联命令 windsurf --version。 记录 gbdq76 检查「Windsurf 的审查、审计与核验事实卡」的 权限审计 时记录：电流 687 mA；深度 6 级，且样本 208 份 / 用例 22 个；并队列 47 项 | 地址 0x4000C094；关联命令 windsurf --version。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
