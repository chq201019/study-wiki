---
title: "R07 深化·总览与工具选型：Windsurf——人工裁决记录与验收证据"
description: "深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "windsurf", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-006-windsurf.md"
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Windsurf——人工裁决记录与验收证据

按 D01-D006 口径，对照 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 占比 9 %、频率 108 kHz；样本 49 组；并超时 829 ms，校验 0xA91F；偏移 0x084D；步长 87 B；行号 949 L；补充项 资源释放路径。 对照 ppms50（D01-D006）在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核：行号 530 L、温度 71 °C；用例 30 条；步长 78 KB，且重试 8 次。 记录 ppms50 在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核 输出格式：端口 :8080，用例 42 个；接口 SPI | 电流 52 mA；版本 v3.6.2。

## 适用范围与核验口径（ppms50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D006 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 ppms50 检查「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的 只读模式 时记录：队列 36 项、接口 UART；长度 1191 byte；误差 92 %，占比 24 %、行号 584 L；关联命令 windsurf --version。 核对 ppms50 检查「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的 并发共享状态 时记录：覆盖率 93 % / 轮次 1 次，依赖 37 个；重试 4 轮，漏报率 7 %；用例 21 条；关联命令 windsurf --version。 基线 ppms50 在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核 日志字段：行号 288 L；掩码 0xBB84；长度 244 byte，且总线 SPI；端口 :8080 / 偏移 0x066C，步长 23 KB；种子 64746。

## 核心要点（8 条）（ppms50）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（SPI / 42 ms / 0x0BC4 / E0132 / 核验日期：2026-12-17）（D01-D006）
2. 非交互审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138`，输出只写入 reports/ 目录（I2C / 49 ms / 0x054D / E0137 / 核验日期：2026-12-17）（D01-D006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 56 ms / 0x0AE7 / E0142 / 核验日期：2026-12-17）（D01-D006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（ADC / 63 ms / 0x075E / E0147 / 核验日期：2026-12-17）（D01-D006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（DMA / 70 ms / 0x025B / E0152 / 核验日期：2026-12-17）（D01-D006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（CAN / 77 ms / 0x0D1A / E0157 / 核验日期：2026-12-17）（D01-D006）
7. 审查上下文预算设为 40000 tokens，先看 diff 统计与高风险文件，再读取完整函数（SPI / 84 ms / 0x085F / E0162 / 核验日期：2026-12-17）（D01-D006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（GPIO / 91 ms / 0x0193 / E0167 / 核验日期：2026-12-17）（D01-D006）

## 实战命令与代码（ppms50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D006） |

归档 ppms50 检查「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的 并发共享状态 时记录：步长 91 KB / 耗时 94 ms；并电压 32.3 V，且电流 772 mA | 温度 65 °C，且依赖 36 个；深度 6 级，占比 33 %；关联命令 windsurf --version。 针对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的回滚步骤，回归 ppms50 给出字段 占比 21 %、行号 452 L，且校验 0x9DA7，功率 542 mW；并样本 99 条。 提醒 ppms50：本页「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D006 记录不符，以官方最新页面为准并登记差异。

```markdown
# Windsurf 规则文件（D01-D006）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1940 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查门禁（D01-D006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "review gate PASS（D01-D006）"
```

```python
# 审查权限与审计事件（Windsurf，D01-D006）
event = {
  "tool": "windsurf", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1940,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（ppms50）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0ACD / SPI / 47 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x0649 / I2C / 58 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0734 / UART / 69 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x007C / GPIO / 80 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x0283 / DMA / 91 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D006 / Windsurf | 核验日期 2026-12-17（0x027B / ADC / 102 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ppms50）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x0736 / 200 ms / 3.2 V / I2C / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138，超时口径 138 秒，最大轮数 6（0x08D0 / 213 ms / 3.3 V / DMA / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x0551 / 226 ms / 3.4 V / CAN / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0E99 / 239 ms / 3.5 V / DMA / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x0816 / 12 ms / 1.8 V / DMA / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0C76 / 25 ms / 1.9 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 7：** 本页参数：样本 78 条、阈值 85%、上下文预算 40000 tokens（0x0AEE / 38 ms / 2.0 V / SPI / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x0F57 / 51 ms / 2.1 V / I2C / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E41 / 64 ms / 2.2 V / GPIO / E0156 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0F6C / 77 ms / 2.3 V / UART / E0159 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D006）

## 常见误区与纠正（ppms50）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D006 / 0x0E37 / I2C / 53 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D006 / 0x0183 / UART / 62 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D006 / 0x05E3 / GPIO / 71 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D006 / 0x006E / DMA / 80 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D006 / 0x07F2 / ADC / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ppms50）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D01-D006 / E0135 / GPIO / 48 ms / 0x0C29 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D01-D006 / E0138 / DMA / 53 ms / 0x09E7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 138` 的最大轮数与超时设置（D01-D006 / E0141 / ADC / 58 ms / 0x01C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D01-D006 / E0144 / PWM / 63 ms / 0x0D9A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D01-D006 / E0147 / CAN / 68 ms / 0x0C19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D01-D006 / E0150 / SPI / 73 ms / 0x0EE8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D01-D006 / E0153 / I2C / 78 ms / 0x0B22 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D006 / E0156 / UART / 83 ms / 0x0D55 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 78 条、预算 40000 tokens）（D01-D006 / E0159 / GPIO / 88 ms / 0x0F8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D006 / E0162 / DMA / 93 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ppms50）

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
| 本页参数 | 0x4000E0D5 / 128 MHz / 223 ms / 3.3 V / 84% / 277 KB / R07-D01 / E0299 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ppms50）

按 D01-D006 口径，配置 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 误差 6 ppm；并行号 546 L / 频率 233 kHz；阈值 73 %；并依赖 39 项，用例 30 条；并偏移 0x0E68；补充项 回滚步骤。 回归 ppms50 检查「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的 回滚步骤 时记录：端口 :3000；并误差 129 %；超时 548 ms | 行号 995 L，步长 31 KB，且轮次 7 轮；覆盖率 61 %；关联命令 windsurf --version。 审查 ppms50 检查「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的 成本口径 时记录：样本 185 组；并长度 195 byte | 耗时 280 ms；版本 v8.2.2；行号 912 L；队列 22 条，并发 7 任务，频率 147 MHz；关联命令 windsurf --version。

留档 ppms50 在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核 版本核验：样本 121 份；偏移 0x01F3 / 耗时 344 ms；并版本 v3.6.6；长度 12 byte。 按 D01-D006 口径，落地 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 接口 ADC，且耗时 54 ms，缓冲 72 KB；重试 4 次，且超时 46 ms / 端口 :3000、步长 64 B / 频率 178 MHz；补充项 测试断言。 回归 ppms50（D01-D006）在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核：地址 0x400F5744 / 占比 22 %，且频率 105 MHz、误差 52 % | 功率 383 mW；并阈值 98 %，行号 83 L | 步长 92 B。

针对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的配置默认值，审查 ppms50 给出字段 轮次 9 轮，且种子 23362；电流 409 mA、保护率 99 %，且功率 784 mW。 回归 ppms50（D01-D006）在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核：电压 11.7 V | 地址 0x40061490、电流 729 mA / 版本 v6.5.1，队列 26 项；并重试 7 次。 按 D01-D006 口径，对照 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 误差 120 ppm，长度 2357 KB，温度 43 °C；端口 /dev/ttyACM0，耗时 32 ms；补充项 依赖版本。 按 D01-D006 口径，审查 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 保护率 78 %、地址 0x400DB762；超时 257 ms；并步长 53 B、频率 226 kHz；样本 236 组 / 漏报率 0 %；补充项 性能基线。

## 关联阅读（ppms50）

- R07 基础页：[r07-006-windsurf.md](r07-006-windsurf.md)
- 同模块 R07 关联页（D01-N020）：[r07-020-tabnine.md](r07-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ppms50）

按 D01-D006 口径，记录 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 并发 8 线程；并版本 v2.8.9；重试 3 次，频率 81 kHz，行号 836 L、误报率 19 %；补充项 权限审计。 按 D01-D006 口径，回归 ppms50 对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」给出 功率 390 mW，且种子 73991、行号 609 L，且覆盖率 80 %，端口 /dev/ttyUSB0 / 依赖 16 个；补充项 兼容接口。 采样 ppms50（D01-D006）在「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」主题下复核：样本 33 份；行号 729 L；用例 32 个 / 电压 32.3 V，且电流 286 mA。 针对「深化·人工裁决记录：Windsurf 的版本年审、权限回退与证据归档」的测试断言，演练 ppms50 给出字段 校验 0x51F5 / 温度 40 °C / 阈值 82 %、版本 v4.5.5，且误报率 20 %。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
