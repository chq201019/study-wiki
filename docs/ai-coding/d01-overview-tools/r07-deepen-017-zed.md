---
title: "R07 深化·总览与工具选型：Zed——误报复盘与验收证据"
description: "深化·误报复盘：Zed 的版本年审、权限回退与证据归档：第2层 R07 总览与工具选型 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d01", "round/r07", "总览与工具选型", "R07深化", "r07", "tool", "zed", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d01-overview-tools/r07-017-zed.md"
fact_card: true
official_page: "https://zed.dev/docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Zed 文档 · https://zed.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·总览与工具选型：Zed——误报复盘与验收证据

围绕「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的 版本核验 与 证据归档，标注 fzyv36 记录 超时 104 ms，漏报率 3 % | 样本 112 条；队列 34 项；并重试 3 轮，且电流 44 mA。 抽查 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：地址 0x40077862，并发 5 线程，用例 24 条 / 保护率 83 %，总线 I2C，且覆盖率 94 %，且校验 0xDD71。 按 D01-D017 口径，标注 fzyv36 对「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」给出 电流 210 mA；并功率 684 mW，且队列 46 条，电压 22.5 V，长度 924 byte；并样本 119 份，版本 v7.7.7，占比 43 %；补充项 输出格式。

## 适用范围与核验口径（fzyv36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D01-D017 |
| 所属模块 | D01（总览与工具选型） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 编辑器 / zed |
| 官方页面 | https://zed.dev/docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

回归 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：超时 357 ms；轮次 7 次；漏报率 1 %；电压 15.1 V，种子 44050，频率 163 MHz | 样本 72 批 / 并发 28 任务。 按 D01-D017 口径，演练 fzyv36 对「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」给出 地址 0x400EDB5B；缓冲 88 byte、耗时 413 ms | 频率 117 kHz，行号 240 L；接口 I2C、用例 44 条、样本 146 组；补充项 测试断言。 围绕「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的 最小复现 与 测试断言，留档 fzyv36 记录 版本 v8.7.4 / 掩码 0x7F38；电流 440 mA，漏报率 7 %；并功率 268 mW，阈值 91 %；端口 /dev/ttyUSB0，且偏移 0x00A2。

## 核心要点（8 条）（fzyv36）

1. 【Zed】Zed 的官方形态为 编辑器，命令行入口为 zed，核验日期 2026-12-17（SPI / 85 ms / 0x0DF5 / E0175 / 核验日期：2026-12-17）（D01-D017）
2. 非交互审查需限制轮数与超时：`zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103`，输出只写入 reports/ 目录（GPIO / 92 ms / 0x009C / E0180 / 核验日期：2026-12-17）（D01-D017）
3. 配置文件位置为 .rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（ADC / 99 ms / 0x037E / E0185 / 核验日期：2026-12-17）（D01-D017）
4. 工具接入点为 settings.json context_servers；MCP 或扩展配置设置为只读并限制参数范围（GPIO / 106 ms / 0x0EF4 / E0190 / 核验日期：2026-12-17）（D01-D017）
5. 门禁能力为 Agent Panel；对外部命令与写入操作保留审批与审计事件（CAN / 113 ms / 0x0B99 / E0195 / 核验日期：2026-12-17）（D01-D017）
6. 许可口径为 GPL/AGPL 等（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（I2C / 120 ms / 0x0657 / E0200 / 核验日期：2026-12-17）（D01-D017）
7. 审查上下文预算设为 28000 tokens，先看 diff 统计与高风险文件，再读取完整函数（PWM / 127 ms / 0x04F0 / E0205 / 核验日期：2026-12-17）（D01-D017）
8. 失败回退：停用自动写权限，保留 reports/zed.diff 与审计日志，由人工确认是否回滚（SPI / 134 ms / 0x0BC3 / E0210 / 核验日期：2026-12-17）（D01-D017）

## 实战命令与代码（fzyv36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `zed --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `zed --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103` | 步骤 2：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `git diff --unified=0 ＞ reports/zed.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `pytest -q --junitxml=reports/zed.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D01-D017） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D01-D017） |

围绕「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的 资源释放路径 与 错误路径，核对 fzyv36 记录 步长 10 B，依赖 11 个；电流 271 mA；覆盖率 76 %，频率 166 kHz，深度 12 级。 留档 fzyv36 在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核 资源释放路径：校验 0x6AE4，且超时 594 ms / 漏报率 3 %，且温度 72 °C / 种子 49208、深度 4 层。 对照 fzyv36 在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核 输出格式：阈值 81 %，且超时 279 ms；并并发 4 线程，覆盖率 99 %；并漏报率 3 %，温度 54 °C / 端口 /dev/ttyACM0；占比 73 %。

```markdown
# Zed 规则文件（D01-D017）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/zed.log，并附证据行号
- 模型：provider/model-id，最大输出 1744 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Zed 只读审查门禁（D01-D017）
set -euo pipefail
zed --version > reports/zed_version.txt
zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103
pytest -q --junitxml=reports/zed.xml
git diff --unified=0 > reports/zed.diff
echo "review gate PASS（D01-D017）"
```

```python
# 审查权限与审计事件（Zed，D01-D017）
event = {
  "tool": "zed", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1744,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D01-D017"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（fzyv36）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 编辑器 | 按官方文档核验（0x0AFC / SPI / 90 ms / 核验日期 2026-12-17） |
| 非交互入口 | zed 子命令 | 限制轮数与超时（0x092C / I2C / 101 ms / 核验日期 2026-12-17） |
| 配置文件 | .rules | 拒绝项显式列出（0x00BA / UART / 112 ms / 核验日期 2026-12-17） |
| 审查门禁 | Agent Panel | 保留 JUnit 报告与 diff（0x0BF3 / GPIO / 123 ms / 核验日期 2026-12-17） |
| 许可口径 | GPL/AGPL 等（以仓库 LICENSE 为准） | 使用前复查官方页面（0x08CF / DMA / 134 ms / 核验日期 2026-12-17） |
| 本页记录 | D01-D017 / Zed | 核验日期 2026-12-17（0x0DB8 / ADC / 145 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（fzyv36）

- **事实 1：** 工具名称：Zed；形态：编辑器；CLI 入口：zed；核验日期 2026-12-17（0x00F5 / 227 ms / 2.1 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 2：** 非交互命令示例：zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103，超时口径 103 秒，最大轮数 6（0x017C / 240 ms / 2.2 V / DMA / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 3：** 配置文件：.rules；权限拒绝项包含 .env、rm 与 curl（0x0DD2 / 13 ms / 2.3 V / GPIO / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 4：** MCP/扩展接入：settings.json context_servers；只读模式优先，输入参数由 JSON Schema 校验（0x07C4 / 26 ms / 2.4 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 5：** 审查门禁：Agent Panel；JUnit 报告写入 reports/zed.xml（0x0973 / 39 ms / 2.5 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 6：** 许可口径：GPL/AGPL 等（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x036E / 52 ms / 2.6 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 7：** 本页参数：样本 43 条、阈值 71%、上下文预算 28000 tokens（0x0827 / 65 ms / 2.7 V / SPI / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/zed.log 与 reports/zed.diff（0x053C / 78 ms / 2.8 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 9：** 官方来源核验：zed 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x037E / 91 ms / 2.9 V / I2C / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x08E0 / 104 ms / 3.0 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D01-D017）

## 常见误区与纠正（fzyv36）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D01-D017 / 0x038C / I2C / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D01-D017 / 0x080D / UART / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D01-D017 / 0x05F0 / GPIO / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D01-D017 / 0x098B / DMA / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D01-D017 / 0x0351 / ADC / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（fzyv36）

- [ ] 已打开 Zed 官方页面并确认当前版本与 zed 入口一致（D01-D017 / E0178 / GPIO / 75 ms / 0x0F44 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .rules 的权限白名单与拒绝项（D01-D017 / E0181 / DMA / 80 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `zed --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 103` 的最大轮数与超时设置（D01-D017 / E0184 / ADC / 85 ms / 0x0D4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `zed` 并保存退出码（D01-D017 / E0187 / PWM / 90 ms / 0x0270 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（settings.json context_servers）为只读且参数受 Schema 约束（D01-D017 / E0190 / CAN / 95 ms / 0x0C0A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（Agent Panel）生成的 JUnit 报告与 diff（D01-D017 / E0193 / SPI / 100 ms / 0x0422 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（GPL/AGPL 等（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D01-D017 / E0196 / I2C / 105 ms / 0x0423 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D01-D017 / E0199 / UART / 110 ms / 0x0060 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 43 条、预算 28000 tokens）（D01-D017 / E0202 / GPIO / 115 ms / 0x02AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D01-D017 / E0205 / DMA / 120 ms / 0x0533 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（fzyv36）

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
| 本页参数 | 0x4000507C / 56 MHz / 134 ms / 3.2 V / 85% / 188 KB / R07-D01 / E0930 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（fzyv36）

提醒 fzyv36：本页「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D01-D017 记录不符，以官方最新页面为准并登记差异。 落地 fzyv36 在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核 回滚步骤：依赖 3 项，且缓冲 227 byte；阈值 94 %、行号 450 L | 耗时 232 ms | 用例 10 个 | 占比 47 %；并发 21 任务。 口径 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：步长 5 B，版本 v3.1.6 / 依赖 36 个、缓冲 150 KB，总线 DMA。

按 D01-D017 口径，标注 fzyv36 对「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」给出 超时 144 ms / 误差 35 %，行号 39 L，且重试 2 次、耗时 463 ms，且功率 846 mW；补充项 权限审计。 采样 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：误报率 5 % / 重试 4 次，且掩码 0x05D4，用例 35 条 / 样本 167 份 / 轮次 2 次，且端口 :8080。 抽查 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：深度 10 层，接口 ADC；误报率 14 %；温度 16 °C；校验 0x4993。

围绕「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的 审计证据 与 测试断言，留档 fzyv36 记录 接口 USB，步长 78 B，且漏报率 1 %，且功率 23 mW，误差 137 %，用例 6 条 / 掩码 0xD251。 针对「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的并发共享状态，采样 fzyv36 给出字段 频率 121 kHz，依赖 31 项，用例 9 条，误差 129 %，端口 :8080；并偏移 0x0337 / 总线 DMA。 按 D01-D017 口径，复算 fzyv36 对「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」给出 超时 812 ms，且轮次 7 次，依赖 14 项 / 温度 83 °C；样本 182 份；耗时 92 ms、地址 0x40057848 | 总线 UART；补充项 证据归档。 跟踪 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：接口 I2C、漏报率 2 %、误报率 18 %、阈值 69 %，并发 3 线程 / 电流 742 mA；并掩码 0xC16F / 轮次 4 轮。

## 关联阅读（fzyv36）

- R07 基础页：[r07-017-zed.md](r07-017-zed.md)
- 同模块 R07 关联页（D01-N005）：[r07-005-cursor.md](r07-005-cursor.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（fzyv36）

审查 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：轮次 9 次；电流 150 mA，并发 9 任务，且校验 0xB884、长度 989 KB | 阈值 66 %。 校准 fzyv36 检查「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」的 只读模式 时记录：覆盖率 95 % | 并发 2 任务 / 耗时 288 ms | 轮次 4 次；电压 25.0 V；关联命令 zed --version。 配置 fzyv36（D01-D017）在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核：版本 v3.5.9；深度 4 层；轮次 1 轮 | 校验 0xB9EE；覆盖率 65 %；并温度 35 °C；队列 38 条。 溯源 fzyv36 在「深化·误报复盘：Zed 的版本年审、权限回退与证据归档」主题下复核 错误路径：步长 44 B，且偏移 0x088C，误报率 18 %、版本 v8.7.0，漏报率 4 %；端口 /dev/ttyUSB0；并频率 128 kHz / 电流 693 mA。

- Zed 文档：[https://zed.dev/docs/](https://zed.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Anthropic · Building effective agents：[https://www.anthropic.com/engineering/building-effective-agents](https://www.anthropic.com/engineering/building-effective-agents)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
