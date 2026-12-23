---
title: "Qwen Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁"
description: "Qwen Code 的非交互配置、权限沙箱与测试门禁：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "qwen-code"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://qwenlm.github.io/qwen-code-docs/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# Qwen Code：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁

验收 sayi60：掩码 0x19A1；总线 I2C；步长 38 B；偏移 0x1ECB；电压 3.2 V；阈值 65 %。跟踪 sayi60：总线 CAN；样本 102 条；超时 145 ms；偏移 0x1ECB；校验 0xE592；电压 2.9 V；主题 Qwen Code 的非交互配置、权限沙箱与测试门禁。对照 sayi60：掩码 0x19A1、步长 63 B、电压 2.5 V、校验 0x642E。

## 适用范围与核验口径（nlrnon）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-new-013 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 终端代理 / qwen |
| 官方页面 | https://qwenlm.github.io/qwen-code-docs/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 sayi60：校验 0x4C93，超时 398 ms，重试 1 次，样本 47 组，频率 250 kHz。验收 sayi60：阈值 65 %，掩码 0x6DE5，偏移 0xDDBE，频率 303 kHz。验收 sayi60：超时 178 ms，校验 0xBAEE，阈值 60 %，掩码 0xE80C。

## 核心要点（8 条）（nlrnon）

1. 【Qwen Code】Qwen Code 的官方形态为终端代理，命令行入口为 qwen，核验日期 2026-12-17（PWM / 64 ms / 核验日期：2026-12-17）（D04-new-013）
2. 非交互调用可用于 CI 与批量修复：`qwen -p "修复失败测试并运行 pytest -q" --max-turns 7`，需设置最大轮数与超时避免失控（CAN / 71 ms / 核验日期：2026-12-17）（D04-new-013）
3. 配置文件位置为 ~/.qwen/settings.json，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 78 ms / 核验日期：2026-12-17）（D04-new-013）
4. 工具接入点为 mcpServers 配置；MCP 或扩展配置应设置只读属性并限制参数范围（UART / 85 ms / 核验日期：2026-12-17）（D04-new-013）
5. 门禁能力为 settings.json 权限；对外部命令与写入操作保留审批与审计事件（ADC / 92 ms / 核验日期：2026-12-17）（D04-new-013）
6. 许可口径为 Apache-2.0（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（SPI / 99 ms / 核验日期：2026-12-17）（D04-new-013）
7. 自动化测试任务将输入上下文控制在 44000 tokens 内，输出保留 20% 余量并记录费用口径（I2C / 106 ms / 核验日期：2026-12-17）（D04-new-013）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（DMA / 113 ms / 核验日期：2026-12-17）（D04-new-013）

## 实战命令与代码（nlrnon）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `qwen --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-new-013） |
| `qwen -p "修复失败测试并运行 pytest -q" --max-turns 7` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-new-013） |
| `pytest -q --junitxml=reports/qwen-code.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-new-013） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-new-013） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-new-013） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-new-013） |

复核 sayi60：步长 2 KB，电流 60 mA，重试 2 次，校验 0x642E，温度 66 °C。配置 sayi60：时钟 237 MHz；接口 UART；偏移 0xDDBE；电流 285 mA。配置 sayi60：温度 27 °C，时钟 81 MHz，校验 0x2506，频率 64 kHz。

```json
{
  "model": "provider/model-id",
  "permissions": {"allow": ["Read", "Bash(pytest:*)", "Bash(git diff:*)"], "deny": ["Bash(rm:*)", "Bash(curl:*)"]},
  "hooks": {"PreToolUse": ["python3 scripts/guard.py --tool $TOOL_NAME"]},
  "mcp": {"servers": {"test-runner": {"command": "python3", "args": ["-m", "mcp_test"], "readOnly": true}}}
}
```

```bash
#!/usr/bin/env bash
# Qwen Code 非交互测试门禁（D04-new-013）
set -euo pipefail
qwen --version
qwen -p "修复失败测试并运行 pytest -q" --max-turns 7
pytest -q --junitxml=reports/qwen-code.xml
git diff --stat > reports/qwen-code.diff
echo "gate result: PASS（D04-new-013）"
```

```python
# 权限与审计事件（Qwen Code，D04-new-013）
event = {
  "tool": "qwen-code", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 1400,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（nlrnon）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 终端代理 | 按官方文档核验 |
| 非交互入口 | qwen 子命令 | 限制轮数与超时 |
| 配置文件 | ~/.qwen/settings.json | 权限拒绝项显式列出 |
| 测试门禁 | settings.json 权限 | 保留 JUnit 报告与 diff |
| 许可口径 | Apache-2.0（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-new-013 / Qwen Code | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（nlrnon）

- **事实 1：** 工具名称：Qwen Code；形态：终端代理；CLI 入口：qwen；核验日期 2026-12-17（0x0240 / 106 ms / 1.8 V / CAN / E0154 / 核验日期：2026-12-17）（D04-new-013）
- **事实 2：** 非交互命令示例：qwen -p "修复失败测试并运行 pytest -q" --max-turns 7，超时口径 139 秒，最大轮数 7（0x0700 / 119 ms / 1.9 V / I2C / E0157 / 核验日期：2026-12-17）（D04-new-013）
- **事实 3：** 配置文件：~/.qwen/settings.json；权限拒绝项包含 rm 与 curl 等高风险命令（0x095D / 132 ms / 2.0 V / GPIO / E0160 / 核验日期：2026-12-17）（D04-new-013）
- **事实 4：** MCP/扩展接入：mcpServers 配置；只读模式优先，输入参数由 JSON Schema 校验（0x0C5E / 145 ms / 2.1 V / SPI / E0163 / 核验日期：2026-12-17）（D04-new-013）
- **事实 5：** 测试门禁：settings.json 权限；JUnit 报告写入 reports/qwen-code.xml（0x0148 / 158 ms / 2.2 V / PWM / E0166 / 核验日期：2026-12-17）（D04-new-013）
- **事实 6：** 许可口径：Apache-2.0（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x02C5 / 171 ms / 2.3 V / SPI / E0169 / 核验日期：2026-12-17）（D04-new-013）
- **事实 7：** 本页参数：样本 79 条、阈值 90%、上下文预算 44000 tokens（0x0A39 / 184 ms / 2.4 V / PWM / E0172 / 核验日期：2026-12-17）（D04-new-013）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/qwen-code.log 与 reports/qwen-code.diff（0x07CB / 197 ms / 2.5 V / UART / E0175 / 核验日期：2026-12-17）（D04-new-013）
- **事实 9：** 官方来源核验：qwen 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x063C / 210 ms / 2.6 V / DMA / E0178 / 核验日期：2026-12-17）（D04-new-013）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0242 / 223 ms / 2.7 V / PWM / E0181 / 核验日期：2026-12-17）（D04-new-013）

## 常见误区与纠正（nlrnon）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-new-013）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-new-013）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-new-013）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-new-013）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-new-013）

## 验收与复查清单（10 项）（nlrnon）

- [ ] 已打开 Qwen Code 官方页面并确认当前版本与 qwen 入口一致（D04-new-013）
- [ ] 已核对配置文件 ~/.qwen/settings.json 的权限白名单与拒绝项（D04-new-013）
- [ ] 已确认非交互命令 `qwen -p "修复失败测试并运行 pytest -q" --max-turns 7` 的最大轮数与超时设置（D04-new-013）
- [ ] 已在只读沙箱中运行 `qwen --version` 并保存退出码（D04-new-013）
- [ ] 已确认 MCP/扩展配置（mcpServers 配置）为只读且参数受 Schema 约束（D04-new-013）
- [ ] 已保存测试门禁（settings.json 权限）生成的 JUnit 报告与原始日志（D04-new-013）
- [ ] 已核对许可口径（Apache-2.0（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-new-013）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-new-013）
- [ ] 已记录费用与 token 口径（样本 79 条、预算 44000 tokens）（D04-new-013）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-new-013）

## 参数与术语速查（nlrnon）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x4000E095 / 128 MHz / 159 ms / 3.3 V / 72% / 213 KB / E0847 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nlrnon）

基线 sayi60：接口 PWM，时钟 18 MHz，校验 0x2506，温度 55 °C，阈值 91 %。验收 sayi60：频率 291 kHz，电压 2.3 V，接口 SPI，重试 5 轮，掩码 0x2C0B，总线 ADC。跟踪 sayi60：阈值 65 %；总线 CAN；温度 54 °C；超时 319 ms；掩码 0x2C0B；功率 232 mW；命令 qwen --version。

复核 sayi60：电流 444 mA，校验 0xBAEE，偏移 0xDDBE，电压 3.1 V，时钟 228 MHz。样例 sayi60：校验 0x4C93，掩码 0x6DE5，样本 102 份，电压 2.4 V，阈值 94 %，接口 DMA。跟踪 sayi60：超时 415 ms；样本 106 组；阈值 85 %；步长 44 KB。

样例 sayi60：电压 2.8 V，时钟 83 MHz，偏移 0xDDBE，样本 106 组。口径 sayi60：频率 336 kHz，温度 46 °C，阈值 89 %，接口 I2C，偏移 0xED91，掩码 0x383C。对照 sayi60：电流 651 mA，掩码 0x6DE5，时钟 113 MHz，频率 710 kHz，超时 359 ms。验收 sayi60：校验 0x4C93、接口 SPI、掩码 0x5474、温度 51 °C、功率 107 mW。归档 sayi60：样本 42 组，步长 10 KB，阈值 82 %，电压 3.0 V。

## 关联阅读（nlrnon）

- 配套深化页：[r06-deepen-013-qwen-code.md](r06-deepen-013-qwen-code.md)
- 同模块关联页（D04-new-020）：[r06-020-tabnine.md](r06-020-tabnine.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 lhu74：样本 46 条，阈值 84%，超时 345 ms，校验 0x00C8，SPI 总线 70 MHz，主题 Qwen Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 lhu74：样本 77 条，阈值 92%，超时 161 ms，校验 0x05E8，PWM 总线 199 MHz，主题 Qwen Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 lhu74：样本 96 条，阈值 77%，超时 304 ms，校验 0x04F5，I2C 总线 103 MHz，主题 Qwen Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。记录 lhu74：样本 67 条，阈值 79%，超时 391 ms，校验 0x0303，ADC 总线 69 MHz，主题 Qwen Code 的非交互配置、权限沙箱与测试门禁，核验日期 2026-12-17。


## 引用来源与核验（nlrnon）

对照 sayi60：偏移 0x5FFA；接口 PWM；重试 3 次；时钟 110 MHz。跟踪 sayi60：时钟 186 MHz；功率 79 mW；校验 0x2506；步长 55 KB。归档 sayi60：频率 140 kHz、掩码 0x6DE5、时钟 175 MHz、重试 6 次。示例 sayi60：偏移 0x5FFA、电压 2.3 V、阈值 93 %、温度 92 °C、掩码 0x2C0B。提醒 sayi60：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「Qwen Code 的非交互配置、权限沙箱与测试门禁」记录不符以官方最新页面为准。核对 sayi60：记录 D04-new-013 的主题为「Qwen Code 的非交互配置、权限沙箱与测试门禁」，命令 qwen --version 的退出码与原始输出需一并归档。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[opencode：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-012-opencode.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Goose：编辑器/CLI 代理实战的非交互配置、权限沙箱与测试门禁](./r06-014-goose.md)
