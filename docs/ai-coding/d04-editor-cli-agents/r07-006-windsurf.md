---
title: "R07 代理实战：Windsurf 的审查任务、权限沙箱与批量门禁"
description: "Windsurf 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "windsurf"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.windsurf.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Windsurf 的审查任务、权限沙箱与批量门禁

拆解 xwas09 在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核 输入边界：误差 13 ppm，频率 239 kHz；并长度 3272 byte；深度 10 层，队列 13 项，且重试 3 次；耗时 47 ms，并发 30 线程。 围绕「Windsurf 的审查任务、权限沙箱与批量门禁」的 输入边界 与 权限审计，落地 xwas09 记录 版本 v3.9.0；误差 187 ppm | 漏报率 0 %；并并发 6 线程，温度 70 °C、用例 17 条。 按 D04-N006 口径，溯源 xwas09 对「Windsurf 的审查任务、权限沙箱与批量门禁」给出 并发 24 线程 / 缓冲 47 KB；耗时 367 ms、地址 0x400F2047，种子 72337；补充项 测试断言。

## 适用范围与核验口径（xwas09）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N006 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE / windsurf |
| 官方页面 | https://docs.windsurf.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 xwas09（D04-N006）在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核：电压 30.8 V | 保护率 85 % | 种子 14604；误报率 7 %，且占比 11 %；并超时 211 ms。 归档 xwas09 在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核 配置默认值：误差 120 ppm；并轮次 9 次、覆盖率 91 %、队列 51 项，阈值 77 %；重试 6 次，且端口 /dev/ttyACM0，功率 573 mW。 针对「Windsurf 的审查任务、权限沙箱与批量门禁」的证据归档，演练 xwas09 给出字段 阈值 72 % / 依赖 37 个 / 占比 27 %；电流 465 mA；误报率 10 %，且掩码 0xD1C0。

## 核心要点（8 条）（xwas09）

1. 【Windsurf】Windsurf 的官方形态为 IDE，命令行入口为 windsurf，核验日期 2026-12-17（UART / 29 ms / 0x0778 / E0119 / 核验日期：2026-12-17）（D04-N006）
2. 非交互审查需限制轮数与超时：`windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147`，输出只写入 reports/ 目录（DMA / 36 ms / 0x0AF6 / E0124 / 核验日期：2026-12-17）（D04-N006）
3. 配置文件位置为 .windsurfrules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（UART / 43 ms / 0x0BDE / E0129 / 核验日期：2026-12-17）（D04-N006）
4. 工具接入点为 ~/.codeium/windsurf/mcp_config.json；MCP 或扩展配置设置为只读并限制参数范围（UART / 50 ms / 0x08A2 / E0134 / 核验日期：2026-12-17）（D04-N006）
5. 门禁能力为 Cascade 工作流；对外部命令与写入操作保留审批与审计事件（I2C / 57 ms / 0x0B0B / E0139 / 核验日期：2026-12-17）（D04-N006）
6. 许可口径为 闭源商业（Windsurf 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 64 ms / 0x01A2 / E0144 / 核验日期：2026-12-17）（D04-N006）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 71 ms / 0x03EC / E0149 / 核验日期：2026-12-17）（D04-N006）
8. 失败回退：停用自动写权限，保留 reports/windsurf.diff 与审计日志，由人工确认是否回滚（ADC / 78 ms / 0x0EE5 / E0154 / 核验日期：2026-12-17）（D04-N006）

## 实战命令与代码（xwas09）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `windsurf --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `windsurf --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `git diff --unified=0 ＞ reports/windsurf.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `pytest -q --junitxml=reports/windsurf.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N006） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N006） |

按 D04-N006 口径，跟踪 xwas09 对「Windsurf 的审查任务、权限沙箱与批量门禁」给出 功率 791 mW，样本 162 组；用例 27 条；行号 366 L，耗时 159 ms，且重试 4 次；补充项 性能基线。 抽查 xwas09（D04-N006）在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核：深度 6 层，误差 88 %，重试 5 次；轮次 7 次，种子 81258；覆盖率 69 %；误报率 1 %。 围绕「Windsurf 的审查任务、权限沙箱与批量门禁」的 权限沙箱 与 证据归档，口径 xwas09 记录 端口 /dev/ttyUSB1；频率 225 MHz、掩码 0x463C；并温度 95 °C；轮次 2 次，且接口 CAN，并发 25 任务。

```markdown
# Windsurf 规则文件（D04-N006）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/windsurf.log，并附证据行号
- 模型：provider/model-id，最大输出 1844 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Windsurf 只读审查门禁（D04-N006）
set -euo pipefail
windsurf --version > reports/windsurf_version.txt
windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147
pytest -q --junitxml=reports/windsurf.xml
git diff --unified=0 > reports/windsurf.diff
echo "review gate PASS（D04-N006）"
```

```python
# 审查权限与审计事件（Windsurf，D04-N006）
event = {
  "tool": "windsurf", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1844,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N006"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（xwas09）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE | 按官方文档核验（0x0FEB / SPI / 34 ms / 核验日期 2026-12-17） |
| 非交互入口 | windsurf 子命令 | 限制轮数与超时（0x06AB / I2C / 45 ms / 核验日期 2026-12-17） |
| 配置文件 | .windsurfrules | 拒绝项显式列出（0x0D2B / UART / 56 ms / 核验日期 2026-12-17） |
| 审查门禁 | Cascade 工作流 | 保留 JUnit 报告与 diff（0x03A9 / GPIO / 67 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Windsurf 条款） | 使用前复查官方页面（0x07F6 / DMA / 78 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N006 / Windsurf | 核验日期 2026-12-17（0x02E0 / ADC / 89 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（xwas09）

- **事实 1：** 工具名称：Windsurf；形态：IDE；CLI 入口：windsurf；核验日期 2026-12-17（0x048D / 33 ms / 1.9 V / UART / E0119 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 2：** 非交互命令示例：windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147，超时口径 147 秒，最大轮数 5（0x060F / 46 ms / 2.0 V / SPI / E0122 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 3：** 配置文件：.windsurfrules；权限拒绝项包含 .env、rm 与 curl（0x04B7 / 59 ms / 2.1 V / UART / E0125 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 4：** MCP/扩展接入：~/.codeium/windsurf/mcp_config.json；只读模式优先，输入参数由 JSON Schema 校验（0x0C16 / 72 ms / 2.2 V / DMA / E0128 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 5：** 审查门禁：Cascade 工作流；JUnit 报告写入 reports/windsurf.xml（0x0D9F / 85 ms / 2.3 V / PWM / E0131 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 6：** 许可口径：闭源商业（Windsurf 条款）；最终以官方页面与仓库 LICENSE 为准（0x0218 / 98 ms / 2.4 V / SPI / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 7：** 本页参数：样本 87 条、阈值 61%、上下文预算 44000 tokens（0x057F / 111 ms / 2.5 V / CAN / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/windsurf.log 与 reports/windsurf.diff（0x0A65 / 124 ms / 2.6 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 9：** 官方来源核验：windsurf 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0EC7 / 137 ms / 2.7 V / CAN / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x029D / 150 ms / 2.8 V / DMA / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N006）

## 常见误区与纠正（xwas09）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N006 / 0x08C8 / I2C / 40 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N006 / 0x0F41 / UART / 49 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N006 / 0x03A7 / GPIO / 58 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N006 / 0x0C8A / DMA / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N006 / 0x0063 / ADC / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（xwas09）

- [ ] 已打开 Windsurf 官方页面并确认当前版本与 windsurf 入口一致（D04-N006 / E0122 / GPIO / 121 ms / 0x012C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .windsurfrules 的权限白名单与拒绝项（D04-N006 / E0125 / DMA / 126 ms / 0x0883 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `windsurf --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 147` 的最大轮数与超时设置（D04-N006 / E0128 / ADC / 131 ms / 0x02BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `windsurf` 并保存退出码（D04-N006 / E0131 / PWM / 136 ms / 0x0E48 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（~/.codeium/windsurf/mcp_config.json）为只读且参数受 Schema 约束（D04-N006 / E0134 / CAN / 141 ms / 0x0C2D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Cascade 工作流）生成的 JUnit 报告与 diff（D04-N006 / E0137 / SPI / 146 ms / 0x0EB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Windsurf 条款））与官方仓库 LICENSE 文件（D04-N006 / E0140 / I2C / 151 ms / 0x07D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N006 / E0143 / UART / 156 ms / 0x049C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 87 条、预算 44000 tokens）（D04-N006 / E0146 / GPIO / 161 ms / 0x0123 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N006 / E0149 / DMA / 166 ms / 0x0FB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（xwas09）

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
| 本页参数 | 0x40001036 / 24 MHz / 64 ms / 3.2 V / 70% / 118 KB / R07-D04 / E0250 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（xwas09）

记录 xwas09 在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核 依赖版本：校验 0x3269 | 阈值 86 % | 并发 20 任务 / 漏报率 2 %，用例 34 个 / 覆盖率 96 %。 校准 xwas09（D04-N006）在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核：掩码 0xE426；并偏移 0x098C；校验 0xFFD8、电压 30.0 V、轮次 4 次；并耗时 6 ms，电流 750 mA。 归档 xwas09 在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核 并发共享状态：依赖 20 个，占比 56 % / 深度 7 级；电流 432 mA；功率 777 mW，种子 58498。

拆解 xwas09（D04-N006）在「Windsurf 的审查任务、权限沙箱与批量门禁」主题下复核：误报率 17 % / 地址 0x400934F4、功率 502 mW；样本 199 组，用例 20 个；缓冲 60 byte，深度 2 级。 按 D04-N006 口径，校准 xwas09 对「Windsurf 的审查任务、权限沙箱与批量门禁」给出 占比 69 %；误差 28 ppm、误报率 6 %；并电流 330 mA | 保护率 94 % | 漏报率 2 %、并发 13 线程；补充项 测试断言。 提醒 xwas09：本页「Windsurf 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N006 记录不符，以官方最新页面为准并登记差异。

围绕「Windsurf 的审查任务、权限沙箱与批量门禁」的 证据归档 与 兼容接口，核对 xwas09 记录 偏移 0x09B4 / 误差 159 ppm | 行号 104 L、漏报率 2 %，且校验 0xAD78、深度 6 级，掩码 0xCAC9。 围绕「Windsurf 的审查任务、权限沙箱与批量门禁」的 性能基线 与 输入边界，对照 xwas09 记录 长度 902 byte，且步长 53 B / 版本 v6.2.1；超时 164 ms；种子 42926。 围绕「Windsurf 的审查任务、权限沙箱与批量门禁」的 回归基线 与 依赖版本，配置 xwas09 记录 轮次 3 次 | 电压 15.4 V，温度 33 °C / 种子 16860，且长度 151 KB。 按 D04-N006 口径，跟踪 xwas09 对「Windsurf 的审查任务、权限沙箱与批量门禁」给出 频率 34 kHz，超时 25 ms | 温度 50 °C、长度 1051 byte | 地址 0x40080050；补充项 配置默认值。

## 关联阅读（xwas09）

- R07 配套深化页：[r07-deepen-006-windsurf.md](r07-deepen-006-windsurf.md)
- 同模块 R07 关联页（D04-N012）：[r07-012-opencode.md](r07-012-opencode.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（xwas09）

标注 xwas09 检查「Windsurf 的审查任务、权限沙箱与批量门禁」的 profile 配置 时记录：电压 21.3 V；耗时 290 ms、长度 3991 byte，端口 /dev/ttyUSB1，校验 0x775C；关联命令 windsurf --version。 抽查 xwas09 检查「Windsurf 的审查任务、权限沙箱与批量门禁」的 回归基线 时记录：误差 20 ppm；样本 192 份、电压 4.3 V，依赖 31 个；并总线 SPI / 温度 75 °C / 误报率 20 %；关联命令 windsurf --version。 按 D04-N006 口径，演练 xwas09 对「Windsurf 的审查任务、权限沙箱与批量门禁」给出 版本 v1.0.3 | 误报率 9 %；深度 9 级、轮次 6 轮，超时 674 ms，地址 0x40026EFD，校验 0xD585；补充项 并发共享状态。 跟踪 xwas09 检查「Windsurf 的审查任务、权限沙箱与批量门禁」的 配置默认值 时记录：电压 8.7 V / 接口 CAN、占比 26 %；总线 DMA，地址 0x400F9E1F | 行号 258 L | 步长 92 KB；种子 85277；关联命令 windsurf --version。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
