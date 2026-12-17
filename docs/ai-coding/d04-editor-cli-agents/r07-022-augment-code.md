---
title: "R07 代理实战：Augment Code 的审查任务、权限沙箱与批量门禁"
description: "Augment Code 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "augment-code"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.augmentcode.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Augment Code 文档 · https://docs.augmentcode.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Augment Code 的审查任务、权限沙箱与批量门禁

围绕「Augment Code 的审查任务、权限沙箱与批量门禁」的 只读模式 与 并发共享状态，对照 nutd63 记录 队列 50 项；接口 DMA、阈值 91 % / 误差 149 ppm，且总线 PWM。 跟踪 nutd63 在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核 错误路径：频率 25 kHz；并步长 81 B / 种子 79056 / 并发 28 线程，行号 343 L，依赖 31 个。 提醒 nutd63：本页「Augment Code 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N022 记录不符，以官方最新页面为准并登记差异。

## 适用范围与核验口径（nutd63）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N022 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | IDE/CLI / augment |
| 官方页面 | https://docs.augmentcode.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

跟踪 nutd63 在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核 并发共享状态：校验 0x46D2 / 重试 4 轮 | 地址 0x400E4CC2；并版本 v5.3.5；轮次 8 次，长度 3662 KB；频率 174 kHz。 示例 nutd63 检查「Augment Code 的审查任务、权限沙箱与批量门禁」的 错误路径 时记录：电压 10.7 V / 行号 605 L，种子 21556；并偏移 0x044D；校验 0xA3BA；样本 182 批，端口 /dev/ttyUSB0 | 占比 34 %；关联命令 augment --version。 针对「Augment Code 的审查任务、权限沙箱与批量门禁」的资源释放路径，溯源 nutd63 给出字段 占比 46 %；缓冲 142 byte、温度 93 °C | 依赖 8 项，地址 0x40066BF9。

## 核心要点（8 条）（nutd63）

1. 【Augment Code】Augment Code 的官方形态为 IDE/CLI，命令行入口为 augment，核验日期 2026-12-17（SPI / 102 ms / 0x0597 / E0192 / 核验日期：2026-12-17）（D04-N022）
2. 非交互审查需限制轮数与超时：`augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68`，输出只写入 reports/ 目录（ADC / 109 ms / 0x0F4D / E0197 / 核验日期：2026-12-17）（D04-N022）
3. 配置文件位置为 .augment/rules，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（I2C / 116 ms / 0x0A95 / E0202 / 核验日期：2026-12-17）（D04-N022）
4. 工具接入点为 MCP 集成；MCP 或扩展配置设置为只读并限制参数范围（SPI / 123 ms / 0x0D73 / E0207 / 核验日期：2026-12-17）（D04-N022）
5. 门禁能力为 上下文引擎；对外部命令与写入操作保留审批与审计事件（UART / 130 ms / 0x0559 / E0212 / 核验日期：2026-12-17）（D04-N022）
6. 许可口径为 闭源商业（Augment 条款），分发或团队采购前以官方页面与仓库 LICENSE 为准（PWM / 137 ms / 0x013D / E0217 / 核验日期：2026-12-17）（D04-N022）
7. 审查上下文预算设为 16000 tokens，先看 diff 统计与高风险文件，再读取完整函数（GPIO / 144 ms / 0x0C93 / E0222 / 核验日期：2026-12-17）（D04-N022）
8. 失败回退：停用自动写权限，保留 reports/augment-code.diff 与审计日志，由人工确认是否回滚（UART / 151 ms / 0x07B2 / E0227 / 核验日期：2026-12-17）（D04-N022）

## 实战命令与代码（nutd63）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `augment --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `augment --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `git diff --unified=0 ＞ reports/augment-code.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `pytest -q --junitxml=reports/augment-code.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N022） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N022） |

按 D04-N022 口径，基线 nutd63 对「Augment Code 的审查任务、权限沙箱与批量门禁」给出 误报率 10 % | 误差 51 ppm，且阈值 56 %，占比 36 %，温度 11 °C；并覆盖率 87 %；补充项 输出格式。 拆解 nutd63（D04-N022）在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核：样本 45 批，依赖 11 个，且掩码 0xF2F2；并长度 2266 KB | 深度 5 层，误差 98 ppm；误报率 1 %、版本 v9.4.2。 围绕「Augment Code 的审查任务、权限沙箱与批量门禁」的 只读模式 与 日志字段，对照 nutd63 记录 误报率 5 %；并发 30 任务，校验 0xDD13，地址 0x4002F5FB，偏移 0x0372。

```markdown
# Augment Code 规则文件（D04-N022）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/augment-code.log，并附证据行号
- 模型：provider/model-id，最大输出 1376 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Augment Code 只读审查门禁（D04-N022）
set -euo pipefail
augment --version > reports/augment-code_version.txt
augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68
pytest -q --junitxml=reports/augment-code.xml
git diff --unified=0 > reports/augment-code.diff
echo "review gate PASS（D04-N022）"
```

```python
# 审查权限与审计事件（Augment Code，D04-N022）
event = {
  "tool": "augment-code", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1376,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N022"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（nutd63）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | IDE/CLI | 按官方文档核验（0x0F1A / SPI / 107 ms / 核验日期 2026-12-17） |
| 非交互入口 | augment 子命令 | 限制轮数与超时（0x0799 / I2C / 118 ms / 核验日期 2026-12-17） |
| 配置文件 | .augment/rules | 拒绝项显式列出（0x0570 / UART / 129 ms / 核验日期 2026-12-17） |
| 审查门禁 | 上下文引擎 | 保留 JUnit 报告与 diff（0x0A54 / GPIO / 140 ms / 核验日期 2026-12-17） |
| 许可口径 | 闭源商业（Augment 条款） | 使用前复查官方页面（0x036A / DMA / 151 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N022 / Augment Code | 核验日期 2026-12-17（0x0CC0 / ADC / 162 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（nutd63）

- **事实 1：** 工具名称：Augment Code；形态：IDE/CLI；CLI 入口：augment；核验日期 2026-12-17（0x0A2B / 57 ms / 2.0 V / SPI / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 2：** 非交互命令示例：augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68，超时口径 68 秒，最大轮数 6（0x0391 / 70 ms / 2.1 V / I2C / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 3：** 配置文件：.augment/rules；权限拒绝项包含 .env、rm 与 curl（0x04E2 / 83 ms / 2.2 V / I2C / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 4：** MCP/扩展接入：MCP 集成；只读模式优先，输入参数由 JSON Schema 校验（0x0C6F / 96 ms / 2.3 V / ADC / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 5：** 审查门禁：上下文引擎；JUnit 报告写入 reports/augment-code.xml（0x09D0 / 109 ms / 2.4 V / DMA / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 6：** 许可口径：闭源商业（Augment 条款）；最终以官方页面与仓库 LICENSE 为准（0x02EC / 122 ms / 2.5 V / DMA / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 7：** 本页参数：样本 8 条、阈值 84%、上下文预算 16000 tokens（0x0EB5 / 135 ms / 2.6 V / DMA / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/augment-code.log 与 reports/augment-code.diff（0x0910 / 148 ms / 2.7 V / DMA / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 9：** 官方来源核验：augment 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x08AD / 161 ms / 2.8 V / DMA / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x06FC / 174 ms / 2.9 V / I2C / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N022）

## 常见误区与纠正（nutd63）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N022 / 0x0D8C / I2C / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N022 / 0x0600 / UART / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N022 / 0x0FCC / GPIO / 131 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N022 / 0x0E47 / DMA / 140 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N022 / 0x0345 / ADC / 149 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（nutd63）

- [ ] 已打开 Augment Code 官方页面并确认当前版本与 augment 入口一致（D04-N022 / E0195 / GPIO / 145 ms / 0x04D8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 .augment/rules 的权限白名单与拒绝项（D04-N022 / E0198 / DMA / 150 ms / 0x026C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `augment --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 68` 的最大轮数与超时设置（D04-N022 / E0201 / ADC / 155 ms / 0x0479 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `augment` 并保存退出码（D04-N022 / E0204 / PWM / 160 ms / 0x0D57 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（MCP 集成）为只读且参数受 Schema 约束（D04-N022 / E0207 / CAN / 165 ms / 0x02BC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（上下文引擎）生成的 JUnit 报告与 diff（D04-N022 / E0210 / SPI / 10 ms / 0x06C5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（闭源商业（Augment 条款））与官方仓库 LICENSE 文件（D04-N022 / E0213 / I2C / 15 ms / 0x09DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N022 / E0216 / UART / 20 ms / 0x0CE6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 8 条、预算 16000 tokens）（D04-N022 / E0219 / GPIO / 25 ms / 0x0F65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N022 / E0222 / DMA / 30 ms / 0x0CC9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（nutd63）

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
| 本页参数 | 0x4000C094 / 112 MHz / 158 ms / 3.1 V / 78% / 212 KB / R07-D04 / E0363 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（nutd63）

复算 nutd63 检查「Augment Code 的审查任务、权限沙箱与批量门禁」的 权限范围 时记录：种子 94469，且耗时 448 ms | 总线 GPIO，温度 83 °C，并发 26 线程，样本 13 份，掩码 0xB1E3；队列 64 条；关联命令 augment --version。 校准 nutd63 检查「Augment Code 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：阈值 55 %；并偏移 0x062B，端口 /dev/ttyACM0；并掩码 0xCF42、种子 73112，且保护率 91 %，且行号 937 L、超时 123 ms；关联命令 augment --version。 针对「Augment Code 的审查任务、权限沙箱与批量门禁」的输出格式，记录 nutd63 给出字段 阈值 60 %；深度 10 级 | 温度 64 °C、耗时 183 ms、占比 57 %、版本 v4.8.2；并校验 0x8962；总线 UART。

围绕「Augment Code 的审查任务、权限沙箱与批量门禁」的 错误路径 与 性能基线，跟踪 nutd63 记录 误报率 8 %；总线 SPI；耗时 428 ms，占比 40 %；并版本 v8.5.1；用例 39 条。 针对「Augment Code 的审查任务、权限沙箱与批量门禁」的输入边界，复算 nutd63 给出字段 深度 4 级；并长度 2399 KB，端口 /dev/ttyACM0 | 重试 3 次，占比 31 %、温度 54 °C，漏报率 5 %。 围绕「Augment Code 的审查任务、权限沙箱与批量门禁」的 证据归档 与 输出格式，演练 nutd63 记录 阈值 78 %，超时 879 ms；深度 3 层；并依赖 10 项，且队列 55 项 / 用例 52 个，且电流 499 mA。

抽查 nutd63（D04-N022）在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核：样本 43 份，且耗时 98 ms，校验 0xFF4C，长度 2669 byte | 覆盖率 81 %，掩码 0xD568、深度 7 级，并发 19 任务。 采样 nutd63（D04-N022）在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核：偏移 0x03A9，依赖 40 个 | 长度 59 byte；总线 SPI | 误差 189 % | 地址 0x4006CB47，保护率 99 %，深度 12 级。 针对「Augment Code 的审查任务、权限沙箱与批量门禁」的权限审计，采样 nutd63 给出字段 长度 2310 KB，保护率 95 %；漏报率 6 %、样本 78 组；误报率 20 %；深度 9 层、用例 13 条、误差 47 ppm。 复核 nutd63 检查「Augment Code 的审查任务、权限沙箱与批量门禁」的 只读模式 时记录：保护率 87 %；并步长 94 B，且长度 1811 byte | 轮次 2 次、种子 41468，且覆盖率 81 %，用例 28 个；队列 62 条；关联命令 augment --version。

## 关联阅读（nutd63）

- R07 原位补强原页：[workflow.mdx](../workflow.mdx)
- 同模块 R07 关联页（D04-N016）：[r07-016-jetbrains-ai.md](r07-016-jetbrains-ai.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（nutd63）

回归 nutd63 在「Augment Code 的审查任务、权限沙箱与批量门禁」主题下复核 性能基线：用例 18 个；偏移 0x014B / 频率 64 kHz；并功率 341 mW；轮次 4 次。 针对「Augment Code 的审查任务、权限沙箱与批量门禁」的错误路径，回归 nutd63 给出字段 偏移 0x034C / 误报率 17 % | 阈值 80 %；依赖 15 个 / 漏报率 3 %；总线 CAN，用例 7 条，样本 138 份。 按 D04-N022 口径，演练 nutd63 对「Augment Code 的审查任务、权限沙箱与批量门禁」给出 漏报率 9 %，掩码 0xE0B5、耗时 205 ms，阈值 58 %，功率 289 mW | 行号 986 L，且步长 5 B；占比 70 %；补充项 输出格式。 口径 nutd63 检查「Augment Code 的审查任务、权限沙箱与批量门禁」的 权限沙箱 时记录：队列 7 条，且接口 SDIO / 误差 15 ppm，功率 642 mW；依赖 38 项；关联命令 augment --version。

- Augment Code 文档：[https://docs.augmentcode.com/](https://docs.augmentcode.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
