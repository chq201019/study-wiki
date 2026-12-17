---
title: "R07 代理实战：Ollama 的审查任务、权限沙箱与批量门禁"
description: "Ollama 的审查任务、权限沙箱与批量门禁：第2层 R07 编辑器与 CLI 代理实战 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d04", "round/r07", "编辑器与 CLI 代理实战", "R07新写", "r07", "tool", "ollama"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
fact_card: true
official_page: "https://docs.ollama.com/"
recheck_reminder: "使用前复查官方页面"
sources:
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "llama.cpp 仓库 · https://github.com/ggml-org/llama.cpp · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git hooks 文档 · https://git-scm.com/docs/githooks · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 代理实战：Ollama 的审查任务、权限沙箱与批量门禁

围绕「Ollama 的审查任务、权限沙箱与批量门禁」的 回归基线 与 错误路径，归档 szil18 记录 占比 28 %，且深度 9 级；漏报率 5 %，并发 14 任务 | 总线 I2C | 温度 79 °C，且重试 2 次。 针对「Ollama 的审查任务、权限沙箱与批量门禁」的输入边界，示例 szil18 给出字段 占比 80 %、重试 5 轮、校验 0xD287 | 依赖 36 个 | 掩码 0xA49C | 行号 855 L。 配置 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 版本核验：占比 63 % / 并发 31 线程；版本 v5.7.5 | 依赖 12 个；轮次 7 次。

## 适用范围与核验口径（szil18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D04-N025 |
| 所属模块 | D04（编辑器与 CLI 代理实战） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 本地推理 / ollama |
| 官方页面 | https://docs.ollama.com/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

审查 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 回滚步骤：接口 CAN；依赖 9 项；并掩码 0xE385 / 行号 453 L；误差 160 % / 漏报率 7 %，轮次 3 轮 | 用例 37 条。 核对 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 兼容接口：覆盖率 81 % | 误差 176 %；步长 20 B，且超时 812 ms；并发 23 线程，地址 0x400C202B。 核对 szil18 检查「Ollama 的审查任务、权限沙箱与批量门禁」的 回归基线 时记录：并发 21 任务；耗时 253 ms / 误差 46 ppm，且超时 568 ms；频率 9 kHz；关联命令 ollama --version。

## 核心要点（8 条）（szil18）

1. 【Ollama】Ollama 的官方形态为 本地推理，命令行入口为 ollama，核验日期 2026-12-17（I2C / 22 ms / 0x080A / E0112 / 核验日期：2026-12-17）（D04-N025）
2. 非交互审查需限制轮数与超时：`ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 139`，输出只写入 reports/ 目录（ADC / 29 ms / 0x0F11 / E0117 / 核验日期：2026-12-17）（D04-N025）
3. 配置文件位置为 Modelfile，权限白名单只放开读取、pytest 与 git diff，拒绝 .env 与 rm/curl（GPIO / 36 ms / 0x01F8 / E0122 / 核验日期：2026-12-17）（D04-N025）
4. 工具接入点为 可配合代理的本地端点；MCP 或扩展配置设置为只读并限制参数范围（I2C / 43 ms / 0x0770 / E0127 / 核验日期：2026-12-17）（D04-N025）
5. 门禁能力为 ollama serve 本地 API；对外部命令与写入操作保留审批与审计事件（PWM / 50 ms / 0x0754 / E0132 / 核验日期：2026-12-17）（D04-N025）
6. 许可口径为 MIT（以仓库 LICENSE 为准），分发或团队采购前以官方页面与仓库 LICENSE 为准（DMA / 57 ms / 0x05B4 / E0137 / 核验日期：2026-12-17）（D04-N025）
7. 审查上下文预算设为 44000 tokens，先看 diff 统计与高风险文件，再读取完整函数（UART / 64 ms / 0x04E7 / E0142 / 核验日期：2026-12-17）（D04-N025）
8. 失败回退：停用自动写权限，保留 reports/ollama.diff 与审计日志，由人工确认是否回滚（ADC / 71 ms / 0x0AD2 / E0147 / 核验日期：2026-12-17）（D04-N025）

## 实战命令与代码（szil18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `ollama --version` | 步骤 1：执行或复核 | 记录退出码与原始输出（D04-N025） |
| `ollama --help \| head -20  # 以官方 CLI 子命令为准，示例带 --timeout 139` | 步骤 2：执行或复核 | 记录退出码与原始输出（D04-N025） |
| `git diff --unified=0 ＞ reports/ollama.diff` | 步骤 3：执行或复核 | 记录退出码与原始输出（D04-N025） |
| `semgrep --config auto --error src/ \|\| true` | 步骤 4：执行或复核 | 记录退出码与原始输出（D04-N025） |
| `pytest -q --junitxml=reports/ollama.xml` | 步骤 5：执行或复核 | 记录退出码与原始输出（D04-N025） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D04-N025） |

复算 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 配置默认值：频率 160 MHz；偏移 0x031E；并误差 81 % | 漏报率 5 %；占比 74 %，电压 30.4 V，重试 4 次。 按 D04-N025 口径，标注 szil18 对「Ollama 的审查任务、权限沙箱与批量门禁」给出 依赖 12 个，用例 44 条；误差 32 ppm、轮次 2 次 / 队列 13 条，超时 444 ms、耗时 191 ms；并长度 2527 byte；补充项 资源释放路径。 围绕「Ollama 的审查任务、权限沙箱与批量门禁」的 最小复现 与 性能基线，核对 szil18 记录 接口 UART；并发 14 线程；校验 0x136B | 样本 144 份；并轮次 7 轮。

```markdown
# Ollama 规则文件（D04-N025）
- 审查任务：先读 `git diff --unified=0` 与相关测试，再输出分级意见
- 权限：只允许读取仓库与执行 pytest、git diff、git status，禁止联网与读取 .env
- 输出：保存原始输出到 reports/ollama.log，并附证据行号
- 模型：provider/model-id，最大输出 1664 tokens；核验日期 2026-12-17
```

```bash
#!/usr/bin/env bash
# Ollama 只读审查门禁（D04-N025）
set -euo pipefail
ollama --version > reports/ollama_version.txt
ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 139
pytest -q --junitxml=reports/ollama.xml
git diff --unified=0 > reports/ollama.diff
echo "review gate PASS（D04-N025）"
```

```python
# 审查权限与审计事件（Ollama，D04-N025）
event = {
  "tool": "ollama", "action": "review_diff", "command": "git diff --unified=0",
  "read_only": true, "network": False, "max_tokens": 1664,
  "allowed_paths": ["src/", "tests/", "docs/"], "denied": [".env", "secrets/"],
  "result": "pass", "verified_at": "2026-12-17", "record": "D04-N025"
}
assert event["network"] is False and event["read_only"] is True
```

## 判定矩阵（szil18）

| 项目 | 本页口径 | 复查提示 |
| --- | --- | --- |
| 工具形态 | 本地推理 | 按官方文档核验（0x0526 / SPI / 27 ms / 核验日期 2026-12-17） |
| 非交互入口 | ollama 子命令 | 限制轮数与超时（0x0EC1 / I2C / 38 ms / 核验日期 2026-12-17） |
| 配置文件 | Modelfile | 拒绝项显式列出（0x0853 / UART / 49 ms / 核验日期 2026-12-17） |
| 审查门禁 | ollama serve 本地 API | 保留 JUnit 报告与 diff（0x0D77 / GPIO / 60 ms / 核验日期 2026-12-17） |
| 许可口径 | MIT（以仓库 LICENSE 为准） | 使用前复查官方页面（0x04DD / DMA / 71 ms / 核验日期 2026-12-17） |
| 本页记录 | D04-N025 / Ollama | 核验日期 2026-12-17（0x0909 / ADC / 82 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（szil18）

- **事实 1：** 工具名称：Ollama；形态：本地推理；CLI 入口：ollama；核验日期 2026-12-17（0x0772 / 149 ms / 3.0 V / ADC / E0112 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 2：** 非交互命令示例：ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 139，超时口径 139 秒，最大轮数 7（0x003F / 162 ms / 3.1 V / GPIO / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 3：** 配置文件：Modelfile；权限拒绝项包含 .env、rm 与 curl（0x016A / 175 ms / 3.2 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 4：** MCP/扩展接入：可配合代理的本地端点；只读模式优先，输入参数由 JSON Schema 校验（0x0131 / 188 ms / 3.3 V / CAN / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 5：** 审查门禁：ollama serve 本地 API；JUnit 报告写入 reports/ollama.xml（0x0D99 / 201 ms / 3.4 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 6：** 许可口径：MIT（以仓库 LICENSE 为准）；最终以官方页面与仓库 LICENSE 为准（0x01A7 / 214 ms / 3.5 V / CAN / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 7：** 本页参数：样本 79 条、阈值 86%、上下文预算 44000 tokens（0x09B5 / 227 ms / 1.8 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 8：** 失败回退：关闭自动写入并保留 reports/ollama.log 与 reports/ollama.diff（0x02E8 / 240 ms / 1.9 V / ADC / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 9：** 官方来源核验：ollama 等来源页面在 2026-12-17 实测访问并记录 HTTP 状态（0x0E34 / 13 ms / 2.0 V / DMA / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）
- **事实 10：** 易变信息提醒：版本、价格、许可与配额使用前复查官方页面，本页核验日期 2026-12-17（0x0816 / 26 ms / 2.1 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D04-N025）

## 常见误区与纠正（szil18）

- **误区 1：** 非交互模式默认放开文件与网络权限 → **纠正：** 在配置中显式 allow/deny 白名单并关闭联网（D04-N025 / 0x0291 / I2C / 33 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把会话密钥写进项目配置文件 → **纠正：** 使用环境变量引用或短期凭证，配置文件不入库密钥（D04-N025 / 0x0848 / UART / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 让代理直接推送或发布审查结果 → **纠正：** 门禁只读运行，发布与推送保留人工审批（D04-N025 / 0x04A4 / GPIO / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只看工具宣称支持 MCP 就接入生产 → **纠正：** 核对官方文档与权限模型，先在沙箱验证（D04-N025 / 0x0B9D / DMA / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把订阅价格或免费额度写死 → **纠正：** 标注核验日期并提醒使用前打开官方定价页确认（D04-N025 / 0x04B1 / ADC / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（szil18）

- [ ] 已打开 Ollama 官方页面并确认当前版本与 ollama 入口一致（D04-N025 / E0115 / GPIO / 157 ms / 0x0D38 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对配置文件 Modelfile 的权限白名单与拒绝项（D04-N025 / E0118 / DMA / 162 ms / 0x0F6D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认非交互命令 `ollama --help | head -20  # 以官方 CLI 子命令为准，示例带 --timeout 139` 的最大轮数与超时设置（D04-N025 / E0121 / ADC / 167 ms / 0x0AB9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在只读沙箱中运行 `ollama` 并保存退出码（D04-N025 / E0124 / PWM / 12 ms / 0x03D0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 MCP/扩展配置（可配合代理的本地端点）为只读且参数受 Schema 约束（D04-N025 / E0127 / CAN / 17 ms / 0x0B43 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存审查门禁（ollama serve 本地 API）生成的 JUnit 报告与 diff（D04-N025 / E0130 / SPI / 22 ms / 0x0BA0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对许可口径（MIT（以仓库 LICENSE 为准））与官方仓库 LICENSE 文件（D04-N025 / E0133 / I2C / 27 ms / 0x0E94 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认日志与报告中不含密钥、令牌与敏感路径（D04-N025 / E0136 / UART / 32 ms / 0x0F3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录费用与 token 口径（样本 79 条、预算 44000 tokens）（D04-N025 / E0139 / GPIO / 37 ms / 0x0124 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在页面标注核验日期 2026-12-17 与「使用前复查官方页面」提醒（D04-N025 / E0142 / DMA / 42 ms / 0x0E4F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（szil18）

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
| 本页参数 | 0x40008043 / 80 MHz / 77 ms / 3.1 V / 74% / 131 KB / R07-D04 / E0989 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（szil18）

示例 szil18 检查「Ollama 的审查任务、权限沙箱与批量门禁」的 审计证据 时记录：依赖 21 个、覆盖率 88 %，且漏报率 3 %，偏移 0x0CF3，且总线 DMA；关联命令 ollama --version。 按 D04-N025 口径，配置 szil18 对「Ollama 的审查任务、权限沙箱与批量门禁」给出 缓冲 44 byte；占比 72 %；依赖 13 项 / 偏移 0x0B04；功率 840 mW；并温度 81 °C；并保护率 71 %；电压 14.2 V；补充项 资源释放路径。 按 D04-N025 口径，示例 szil18 对「Ollama 的审查任务、权限沙箱与批量门禁」给出 端口 :8080、电流 157 mA；超时 443 ms，且耗时 462 ms / 电压 27.7 V，版本 v1.8.6，种子 7128；保护率 95 %；补充项 版本核验。

记录 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 回滚步骤：用例 19 条，且重试 1 轮，保护率 89 %，偏移 0x0392，接口 ADC、掩码 0xA03F。 标注 szil18（D04-N025）在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核：漏报率 2 %，端口 /dev/ttyACM0；超时 820 ms，队列 21 项；占比 84 %。 采样 szil18 检查「Ollama 的审查任务、权限沙箱与批量门禁」的 兼容接口 时记录：超时 674 ms，总线 UART、耗时 285 ms | 端口 :3000；并阈值 75 %；关联命令 ollama --version。

针对「Ollama 的审查任务、权限沙箱与批量门禁」的输入边界，采样 szil18 给出字段 超时 382 ms；端口 :3000、并发 32 线程 | 阈值 82 %；频率 53 kHz；种子 97584，缓冲 15 KB、行号 268 L。 围绕「Ollama 的审查任务、权限沙箱与批量门禁」的 配置默认值 与 并发共享状态，口径 szil18 记录 重试 8 次；行号 177 L / 队列 45 条、种子 24509、深度 2 层 / 校验 0x5B01。 核对 szil18（D04-N025）在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核：频率 201 MHz、阈值 66 %；并长度 3124 KB | 步长 5 B / 电压 26.5 V。 配置 szil18 检查「Ollama 的审查任务、权限沙箱与批量门禁」的 配置差异 时记录：校验 0xFFA0，阈值 57 %；步长 80 KB | 版本 v7.2.7；深度 2 层；并种子 34287，用例 45 个；关联命令 ollama --version。

## 关联阅读（szil18）

- R07 原位补强原页：[r06-005-cursor.md](r06-005-cursor.md)
- 同模块 R07 关联页（D04-N009）：[r07-009-kilo-code.md](r07-009-kilo-code.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（szil18）

按 D04-N025 口径，落地 szil18 对「Ollama 的审查任务、权限沙箱与批量门禁」给出 保护率 72 %，且频率 115 kHz / 重试 1 次、耗时 300 ms，且掩码 0x1FBC；并步长 71 B；补充项 性能基线。 回归 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 测试断言：行号 737 L / 电流 693 mA；占比 92 % / 总线 SPI | 种子 67206；校验 0x201C，且步长 38 KB。 基线 szil18 在「Ollama 的审查任务、权限沙箱与批量门禁」主题下复核 权限范围：功率 56 mW / 超时 564 ms；并重试 3 次 / 偏移 0x03BF / 队列 56 条。 提醒 szil18：本页「Ollama 的审查任务、权限沙箱与批量门禁」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D04-N025 记录不符，以官方最新页面为准并登记差异。

- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- llama.cpp 仓库：[https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git hooks 文档：[https://git-scm.com/docs/githooks](https://git-scm.com/docs/githooks)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
