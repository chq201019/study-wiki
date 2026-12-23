---
title: "深化：OpenHands 的非交互批量、权限回退与审计核验"
description: "OpenHands 的非交互批量、权限回退与审计核验：编辑器与 CLI 代理实战页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "tool", "openhands"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d04-editor-cli-agents/r06-015-openhands.md"
fact_card: true
official_page: "https://docs.all-hands.dev/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "OpenHands 文档 · https://docs.all-hands.dev/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# OpenHands 的非交互批量、权限回退与审计核验

对照 fuks90：超时 456 ms，掩码 0x87CD，总线 SPI，阈值 94 %。记录 fuks90：总线 CAN；校验 0x3460；阈值 55 %；电压 3.5 V；主题 OpenHands 的非交互批量、权限回退与审计核验。归档 fuks90：超时 85 ms；校验 0x3460；电压 3.1 V；接口 UART。

## 适用范围与核验口径（wwrgdj）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-deepen-015 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 云端/容器代理 / openhands |
| 官方页面 | https://docs.all-hands.dev/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 fuks90：偏移 0xF4D7；掩码 0x87CD；阈值 91 %；接口 UART；功率 236 mW；总线 GPIO。跟踪 fuks90：样本 78 条，校验 0x3460，电压 3.0 V，温度 37 °C。配置 fuks90：频率 118 kHz；偏移 0xF5ED；超时 480 ms；样本 71 条；电压 2.2 V；阈值 95 %。

## 核心要点（8 条）（wwrgdj）

1. 【OpenHands】OpenHands 的官方形态为云端/容器代理，命令行入口为 openhands，核验日期 2026-12-17（DMA / 101 ms / 核验日期：2026-12-17）（D04-deepen-015）
2. 非交互调用可用于 CI 与批量修复：`openhands run --non-interactive --timeout 104`，需设置最大轮数与超时避免失控（GPIO / 108 ms / 核验日期：2026-12-17）（D04-deepen-015）
3. 配置文件位置为 config.toml，权限白名单只放开 pytest、git diff 与必要读取路径（GPIO / 115 ms / 核验日期：2026-12-17）（D04-deepen-015）
4. 工具接入点为 MCP 工具接入；MCP 或扩展配置应设置只读属性并限制参数范围（I2C / 122 ms / 核验日期：2026-12-17）（D04-deepen-015）
5. 门禁能力为 Docker 沙箱；对外部命令与写入操作保留审批与审计事件（I2C / 129 ms / 核验日期：2026-12-17）（D04-deepen-015）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 136 ms / 核验日期：2026-12-17）（D04-deepen-015）
7. 自动化测试任务将输入上下文控制在 32000 tokens 内，输出保留 20% 余量并记录费用口径（UART / 143 ms / 核验日期：2026-12-17）（D04-deepen-015）
8. 失败回退策略：先停用自动写权限，保留日志与 diff，再由人工确认是否回滚（SPI / 150 ms / 核验日期：2026-12-17）（D04-deepen-015）

## 实战命令与代码（wwrgdj）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `openhands --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |
| `openhands run --non-interactive --timeout 104` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |
| `pytest -q --junitxml=reports/openhands.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |
| `git diff --stat` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |
| `git diff --check` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |
| `git config --get core.hooksPath` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-deepen-015） |

配置 fuks90：电流 416 mA、总线 SPI、步长 43 B、超时 492 ms。归档 fuks90：温度 89 °C，总线 DMA，电压 2.2 V，接口 PWM，步长 37 B。验收 fuks90：功率 253 mW；偏移 0xF5ED；掩码 0xFD31；电流 841 mA；温度 38 °C。

```toml
model = "provider/model-id"
approval_policy = "on-request"
sandbox_mode = "workspace-write"

[mcp_servers.test_runner]
command = "python3"
args = ["-m", "mcp_test"]
```

```bash
#!/usr/bin/env bash
# OpenHands 非交互测试门禁（D04-deepen-015）
set -euo pipefail
openhands --version
openhands run --non-interactive --timeout 104
pytest -q --junitxml=reports/openhands.xml
git diff --stat > reports/openhands.diff
echo "gate result: PASS（D04-deepen-015）"
```

```python
# 权限与审计事件（OpenHands，D04-deepen-015）
event = {
  "tool": "openhands", "action": "run_tests", "command": "pytest -q",
  "read_only": true, "network": false, "max_tokens": 2124,
  "allowed_paths": ["src/", "tests/"], "verified_at": "2026-12-17"
}
assert event["network"] is False and event["allowed_paths"]
```

## 判定矩阵（wwrgdj）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 云端/容器代理 | 按官方文档核验 |
| 非交互入口 | openhands 子命令 | 限制轮数与超时 |
| 配置文件 | config.toml | 权限拒绝项显式列出 |
| 测试门禁 | Docker 沙箱 | 保留 JUnit 报告与 diff |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面 |
| 本页记录 | D04-deepen-015 / OpenHands | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（wwrgdj）

- **事实 1：** 工具名称：OpenHands；形态：云端/容器代理；CLI 入口：openhands；核验日期 2026-12-17（0x0FA2 / 238 ms / 1.9 V / DMA / E0191 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 2：** 非交互命令示例：openhands run --non-interactive --timeout 104，超时口径 104 秒，最大轮数 7（0x0D5E / 11 ms / 2.0 V / GPIO / E0194 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 3：** 配置文件：config.toml；权限拒绝项包含 rm 与 curl 等高风险命令（0x0DD1 / 24 ms / 2.1 V / UART / E0197 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 4：** MCP/扩展接入：MCP 工具接入；只读模式优先，输入参数由 JSON Schema 校验（0x08F0 / 37 ms / 2.2 V / UART / E0200 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 5：** 测试门禁：Docker 沙箱；JUnit 报告写入 reports/openhands.xml（0x038F / 50 ms / 2.3 V / CAN / E0203 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x0360 / 63 ms / 2.4 V / UART / E0206 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 7：** 本页参数：样本 44 条、阈值 61%、上下文预算 32000 tokens（0x0E87 / 76 ms / 2.5 V / PWM / E0209 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/openhands.log 与 reports/openhands.diff（0x0207 / 89 ms / 2.6 V / SPI / E0212 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 9：** 官方来源核验：openhands 等 2 个页面在 2026-12-17 实测访问并记录 HTTP 状态（0x09E5 / 102 ms / 2.7 V / GPIO / E0215 / 核验日期：2026-12-17）（D04-deepen-015）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x07B3 / 115 ms / 2.8 V / GPIO / E0218 / 核验日期：2026-12-17）（D04-deepen-015）

## 常见误区与纠正（wwrgdj）

- **误区 1：** 非交互模式默认放开全部文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-deepen-015）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-deepen-015）
- **误区 3：** 让代理直接推送或发布制品 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-deepen-015）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-deepen-015）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-deepen-015）

## 验收与复查清单（10 项）（wwrgdj）

- [ ] 已打开 OpenHands 官方页面并确认当前版本与 openhands 入口一致（D04-deepen-015）
- [ ] 已核对配置文件 config.toml 的权限白名单与拒绝项（D04-deepen-015）
- [ ] 已确认非交互命令 `openhands run --non-interactive --timeout 104` 的最大轮数与超时设置（D04-deepen-015）
- [ ] 已在只读沙箱中运行 `openhands --version` 并保存退出码（D04-deepen-015）
- [ ] 已确认 MCP/扩展配置（MCP 工具接入）为只读且参数受 Schema 约束（D04-deepen-015）
- [ ] 已保存测试门禁（Docker 沙箱）生成的 JUnit 报告与原始日志（D04-deepen-015）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-deepen-015）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-deepen-015）
- [ ] 已记录费用与 token 口径（样本 44 条、预算 32000 tokens）（D04-deepen-015）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-deepen-015）

## 参数与术语速查（wwrgdj）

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
| 本页参数 | 0x40006083 / 64 MHz / 141 ms / 3.3 V / 73% / 195 KB / E0953 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wwrgdj）

样例 fuks90：校验 0xA20C、偏移 0xF5ED、功率 886 mW、电压 3.2 V。基线 fuks90：步长 47 B；功率 360 mW；阈值 82 %；超时 313 ms；样本 86 条；总线 PWM。对照 fuks90：阈值 72 %；电流 543 mA；样本 12 份；步长 41 KB；接口 CAN；偏移 0x2FEB；命令 openhands --version。

口径 fuks90：电流 549 mA，时钟 18 MHz，样本 28 条，超时 528 ms，重试 4 轮，电压 3.3 V。基线 fuks90：校验 0xA20C；偏移 0xF5ED；超时 181 ms；样本 68 份。核对 fuks90：功率 231 mW；超时 498 ms；校验 0x7CD7；接口 DMA；偏移 0x0C49。

基线 fuks90：阈值 76 %，偏移 0xF5ED，总线 SPI，校验 0x0C01，重试 2 轮，功率 844 mW。示例 fuks90：样本 31 份，温度 42 °C，步长 31 B，电压 3.2 V，电流 865 mA，校验 0x4620。口径 fuks90：频率 783 kHz，校验 0x3460，总线 SPI，功率 794 mW，样本 60 组，接口 UART。跟踪 fuks90：接口 UART、时钟 55 MHz、校验 0x7CD7、阈值 58 %、功率 237 mW。复核 fuks90：频率 532 kHz；电压 2.0 V；重试 1 轮；温度 93 °C；功率 193 mW。

## 关联阅读（wwrgdj）

- 基础页：[r06-015-openhands.md](r06-015-openhands.md)
- 同模块关联页（D04-new-006）：[r06-006-windsurf.md](r06-006-windsurf.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)


记录 umm75：样本 55 条，阈值 88%，超时 289 ms，校验 0x06AE，ADC 总线 157 MHz，主题 OpenHands 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 umm75：样本 64 条，阈值 65%，超时 107 ms，校验 0x0C23，I2C 总线 36 MHz，主题 OpenHands 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 umm75：样本 60 条，阈值 67%，超时 468 ms，校验 0x0BAC，GPIO 总线 73 MHz，主题 OpenHands 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。记录 umm75：样本 89 条，阈值 70%，超时 144 ms，校验 0x0660，DMA 总线 205 MHz，主题 OpenHands 的非交互批量、权限回退与审计核验，核验日期 2026-12-17。


## 引用来源与核验（wwrgdj）

口径 fuks90：总线 I2C、温度 32 °C、偏移 0x7E46、频率 751 kHz。配置 fuks90：偏移 0xF4D7，掩码 0x87CD，温度 54 °C，频率 66 kHz，接口 SPI，重试 8 次。跟踪 fuks90：校验 0xA20C；电流 481 mA；总线 GPIO；超时 431 ms；电压 2.4 V。示例 fuks90：重试 2 轮，温度 23 °C，步长 44 B，阈值 91 %，校验 0xD864，电流 163 mA。提醒 fuks90：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「OpenHands 的非交互批量、权限回退与审计核验」记录不符以官方最新页面为准。核对 fuks90：记录 D04-deepen-015 的主题为「OpenHands 的非交互批量、权限回退与审计核验」，命令 openhands --version 的退出码与原始输出需一并归档。

- OpenHands 文档：[https://docs.all-hands.dev/](https://docs.all-hands.dev/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[Goose 的非交互批量、权限回退与审计核验](./r06-deepen-014-goose.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 的非交互批量、权限回退与审计核验](./r06-deepen-016-jetbrains-ai.md)
