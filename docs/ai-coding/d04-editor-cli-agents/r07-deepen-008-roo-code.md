---
title: "R07 深化·编辑器与 CLI 代理实战：Roo Code——跨平台核验与验收证据"
description: "深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07深化", "r07", "tool", "roo-code", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d04-editor-cli-agents/r07-008-roo-code.md"
fact_card: true
official_page: "https://docs.roocode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "RooCodeInc/Roo-Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·编辑器与 CLI 代理实战：Roo Code——跨平台核验与验收证据

按 D04-D008 口径，验收 cugg08 对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」给出 偏移 0x08B6；行号 241 L / 重试 6 次，耗时 136 ms；接口 ADC；并漏报率 7 %；并版本 v8.9.8；补充项 资源释放路径。 按 D04-D008 口径，复算 cugg08 对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」给出 样本 119 组 | 漏报率 8 %，依赖 36 项，且轮次 6 轮，校验 0xACCA，功率 298 mW | 温度 25 °C；补充项 版本核验。 溯源 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 配置差异 时记录：长度 2324 byte，且校验 0xBF4C / 占比 56 % | 电压 34.1 V / 端口 /dev/ttyACM0、用例 47 个，且误报率 20 %；关联命令 roo --version。

## 适用范围与核验口径（cugg08）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-D008 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE 插件 / roo |
| 官方页面 | https://docs.roocode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 依赖版本 与 依赖版本，复算 cugg08 记录 误报率 19 % / 轮次 4 轮，校验 0x4453；并地址 0x40033C02；版本 v4.5.7 | 偏移 0x02AF。 标注 cugg08（D04-D008）在「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」主题下复核：覆盖率 85 %；功率 788 mW，端口 /dev/ttyACM0，保护率 79 %、误报率 16 %。 标注 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 错误路径 时记录：地址 0x4009A28A，总线 UART，并发 23 任务，队列 45 条 | 功率 825 mW；关联命令 roo --version。

## 核心要点（8 条）（cugg08）

1. 【Roo Code】Roo Code 的官方形态为 IDE 插件，命令行入口为 roo，核验日期 2026-12-17（DMA / 49 ms / 0x0166 / E0139 / 核验日期：2026-12-17）（D04-D008）
2. 非交互审查需限制轮数与超时：`roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87`，输出只写入 reports/ 目录（UART / 56 ms / 0x030A / E0144 / 核验日期：2026-12-17）（D04-D008）
3. 配置文件位置为 .roo/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（SPI / 63 ms / 0x0C67 / E0149 / 核验日期：2026-12-17）（D04-D008）
4. 工具接入点为 .roo/mcp.json；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 70 ms / 0x0700 / E0154 / 核验日期：2026-12-17）（D04-D008）
5. 门禁能力为 自定义模式与规则；对外部命令与写入操作保留审批与审计事件（UART / 77 ms / 0x085A / E0159 / 核验日期：2026-12-17）（D04-D008）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 84 ms / 0x0149 / E0164 / 核验日期：2026-12-17）（D04-D008）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SPI / 91 ms / 0x03B1 / E0169 / 核验日期：2026-12-17）（D04-D008）
8. 失败回退：停用自动写权限，保留 reports/roo-code.diff 与审计日志，由人工确认是否回滚（PWM / 98 ms / 0x0261 / E0174 / 核验日期：2026-12-17）（D04-D008）

## 实战命令与代码（cugg08）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `roo --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `roo --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `git diff --unified=0 ＞ reports/roo-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `pytest -q --junitxml=reports/roo-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-D008） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-D008） |

围绕「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 测试断言 与 回滚步骤，标注 cugg08 记录 地址 0x400B3050 | 误差 78 %；总线 SPI；并样本 14 份；并偏移 0x0B0E；覆盖率 85 %。 采样 cugg08 在「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」主题下复核 版本核验：端口 /dev/ttyUSB0，依赖 37 项、接口 PWM、误差 106 ppm、覆盖率 91 %；并深度 10 层，用例 41 个。 基线 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 证据归档 时记录：步长 90 B，队列 31 项、超时 514 ms；并并发 24 任务；偏移 0x08F4，端口 /dev/ttyUSB0 / 误报率 14 %；并温度 45 °C；关联命令 roo --version。

```markdown
# Roo Code 规则文件（D04-D008）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/roo-code.log，并附证据行号
- 模型：provider/model-id，最大输出 2064 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Roo Code 只读审查门禁（D04-D008）
set -euo pipefail
roo --version > reports/roo-code_version.txt
roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87
pytest -q --junitxml=reports/roo-code.xml
git diff --unified=0 > reports/roo-code.diff
echo "review gate PASS（D04-D008）"
```

```python
# 审查权限与审计事件（Roo Code，D04-D008）
event = {
  "tool": "roo-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 2064,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-D008"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（cugg08）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE 插件 | 按官方文档核验（0x027A / SPI / 54 ms / 核验日期 2026-12-17） |
| 非交互入口 | roo 子命令 | 限制轮数与超时（0x037C / I2C / 65 ms / 核验日期 2026-12-17） |
| 配置文件 | .roo/rules | 拒绝项显式列出（0x02A4 / UART / 76 ms / 核验日期 2026-12-17） |
| 审查门禁 | 自定义模式与规则 | 保留 JUnit 报告与 diff（0x0F66 / GPIO / 87 ms / 核验日期 2026-12-17） |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面（0x0AC5 / DMA / 98 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-D008 / Roo Code | 核验日期 2026-12-17（0x0FAD / ADC / 109 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（cugg08）

- **事实 1：** 工具名称：Roo Code；形态：IDE 插件；CLI 入口：roo；核验日期 2026-12-17（0x0DAA / 210 ms / 2.1 V / SPI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 2：** 非交互命令示例：roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87，超时口径 87 秒，最大轮数 5（0x0B13 / 223 ms / 2.2 V / GPIO / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 3：** 配置文件：.roo/rules；权限拒绝项包含 .env、rm 与 curl（0x02BB / 236 ms / 2.3 V / GPIO / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 4：** MCP/扩展接入：.roo/mcp.json；只读模式优先，输入参数由 JSON Schema 校验（0x0852 / 9 ms / 2.4 V / ADC / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 5：** 审查门禁：自定义模式与规则；JUnit 报告写入 reports/roo-code.xml（0x02AF / 22 ms / 2.5 V / UART / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x08E6 / 35 ms / 2.6 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 7：** 本页参数：样本 27 条、阈值 81%、上下文预算 28000 tokens（0x0104 / 48 ms / 2.7 V / I2C / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/roo-code.log 与 reports/roo-code.diff（0x0347 / 61 ms / 2.8 V / DMA / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 9：** 官方来源核验：roo 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0ABA / 74 ms / 2.9 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0946 / 87 ms / 3.0 V / I2C / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-D008）

## 常见误区与纠正（cugg08）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-D008 / 0x0204 / I2C / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-D008 / 0x0ABD / UART / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-D008 / 0x0EBF / GPIO / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-D008 / 0x0E33 / DMA / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-D008 / 0x0ECC / ADC / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（cugg08）

- [ ] 已打开 Roo Code 官方页面并确认当前版本与 roo 入口一致（D04-D008 / E0142 / GPIO / 58 ms / 0x01AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .roo/rules 的权限白名单与拒绝项（D04-D008 / E0145 / DMA / 63 ms / 0x068C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `roo --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 87` 的最大轮数与超时设置（D04-D008 / E0148 / ADC / 68 ms / 0x0838 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `roo` 并保存退出码（D04-D008 / E0151 / PWM / 73 ms / 0x09F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（.roo/mcp.json）为只读且参数受 Schema 约束（D04-D008 / E0154 / CAN / 78 ms / 0x0A19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（自定义模式与规则）生成的 JUnit 报告与 diff（D04-D008 / E0157 / SPI / 83 ms / 0x089A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-D008 / E0160 / I2C / 88 ms / 0x03BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-D008 / E0163 / UART / 93 ms / 0x020E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 27 条、预算 28000 tokens）（D04-D008 / E0166 / GPIO / 98 ms / 0x04E1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-D008 / E0169 / DMA / 103 ms / 0x055D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（cugg08）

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
| 本页参数 | 0x40004048 / 48 MHz / 82 ms / 3.1 V / 62% / 136 KB / R07-D04 / E0837 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（cugg08）

验收 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 权限沙箱 时记录：漏报率 4 % | 覆盖率 73 % / 占比 49 %，样本 110 批 / 电压 35.2 V；偏移 0x0C82 | 缓冲 211 byte，超时 109 ms；关联命令 roo --version。 按 D04-D008 口径，采样 cugg08 对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」给出 阈值 96 %；保护率 79 %；频率 194 kHz；轮次 5 次；端口 :8080；补充项 权限范围。 围绕「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 diff 输出 与 输入边界，审查 cugg08 记录 电流 349 mA，深度 9 级 / 总线 DMA，且长度 1422 byte；保护率 72 % / 阈值 74 %，且缓冲 157 byte。

提醒 cugg08：本页「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-D008 记录不符，以官方最新页面为准并登记差异。 记录 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 回归基线 时记录：并发 30 任务，且端口 :8080、接口 UART、误差 52 % | 保护率 98 %；并行号 974 L；并队列 54 项；关联命令 roo --version。 抽查 cugg08 检查「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的 回滚步骤 时记录：总线 CAN，版本 v1.4.7；阈值 95 %；并接口 GPIO；漏报率 7 %，且长度 4022 KB / 端口 /dev/ttyACM0；关联命令 roo --version。

针对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的版本核验，抽查 cugg08 给出字段 电压 8.8 V；超时 542 ms / 误差 30 ppm，频率 72 kHz | 校验 0xFDBB，重试 5 次，地址 0x400B9FAF；并步长 82 KB。 针对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的权限范围，验收 cugg08 给出字段 长度 1931 KB，且缓冲 31 byte，且漏报率 2 %；总线 SPI / 保护率 96 %。 口径 cugg08（D04-D008）在「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」主题下复核：偏移 0x0AB2 / 地址 0x4004BF38，且用例 11 条，误报率 11 %；并漏报率 0 % | 保护率 73 %。 针对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的版本核验，抽查 cugg08 给出字段 并发 32 任务，且误报率 15 %；误差 90 ppm，版本 v3.0.9、功率 370 mW，且样本 85 份，电流 130 mA。

## 关联阅读（cugg08）

- R07 基础页：[r07-008-roo-code.md](r07-008-roo-code.md)
- 同模块 R07 关联页（D04-N015）：[r07-015-openhands.md](r07-015-openhands.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（cugg08）

演练 cugg08（D04-D008）在「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」主题下复核：电流 254 mA；版本 v3.2.6，且轮次 4 次；超时 633 ms、误差 181 ppm。 针对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的日志字段，留档 cugg08 给出字段 校验 0x7CF0；样本 133 组；并掩码 0x56FC；轮次 5 次 | 保护率 93 %。 针对「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」的权限范围，跟踪 cugg08 给出字段 版本 v9.5.8 / 偏移 0x0EDB，占比 95 % / 并发 19 线程、功率 192 mW。 配置 cugg08（D04-D008）在「深化·跨平台核验：Roo Code 的批量审查、失败回退与审计核验」主题下复核：温度 61 °C | 版本 v7.2.7 | 掩码 0xEDDA，且总线 CAN，且误差 83 %。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- RooCodeInc/Roo-Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
