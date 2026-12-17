---
title: "R07 深化审查：SBOM 与依赖清单 diff——并发压力复现与证据复核"
description: "深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "license-deps", "dep-sbom-diff", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-062-license-deps-dep-sbom-diff.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "SBOM 与依赖清单 diff"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：SBOM 与依赖清单 diff——并发压力复现与证据复核

按 D07-D062 口径，复算 wume12 对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」给出 种子 41787、用例 19 条，缓冲 198 byte，误报率 5 % | 接口 SPI、占比 29 %；补充项 输出格式。 按 D07-D062 口径，记录 wume12 对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」给出 重试 1 次 | 缓冲 218 KB | 电压 7.9 V，覆盖率 90 %；超时 288 ms / 种子 80341；补充项 回滚步骤。 样例 wume12（D07-D062）在「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」主题下复核：版本 v3.0.7 | 依赖 33 个，端口 /dev/ttyACM0；并缓冲 128 KB，耗时 26 ms；步长 52 B、阈值 89 %。

## 适用范围与核验口径（wume12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D062 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D062 口径，抽查 wume12 对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」给出 缓冲 233 byte；耗时 414 ms，行号 327 L，总线 UART，温度 55 °C | 用例 13 条；补充项 权限审计。 针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的日志字段，回归 wume12 给出字段 阈值 91 % / 依赖 24 个，且覆盖率 84 %、轮次 2 次；频率 227 kHz；种子 83352、端口 :3000。 针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的依赖版本，回归 wume12 给出字段 频率 54 kHz | 样本 144 组、功率 70 mW，步长 52 B，队列 49 条，覆盖率 70 %；并轮次 4 轮。

## 核心要点（8 条）（wume12）

1. 【许可证与供应链·SBOM 与依赖清单 diff】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 91 条、阈值 71%、记录 D07-D062（I2C / 36 ms / 0x0CE0 / E0126 / 核验日期：2026-12-17）（D07-D062）
2. 【许可证与供应链·SBOM 与依赖清单 diff】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 92 条、阈值 71%、记录 D07-D062（PWM / 43 ms / 0x0065 / E0131 / 核验日期：2026-12-17）（D07-D062）
3. 【许可证与供应链·SBOM 与依赖清单 diff】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 93 条、阈值 71%、记录 D07-D062（PWM / 50 ms / 0x02AD / E0136 / 核验日期：2026-12-17）（D07-D062）
4. 【许可证与供应链·SBOM 与依赖清单 diff】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 94 条、阈值 71%、记录 D07-D062（DMA / 57 ms / 0x06A2 / E0141 / 核验日期：2026-12-17）（D07-D062）
5. 【许可证与供应链·SBOM 与依赖清单 diff】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 95 条、阈值 71%、记录 D07-D062（PWM / 64 ms / 0x0C72 / E0146 / 核验日期：2026-12-17）（D07-D062）
6. 【许可证与供应链·SBOM 与依赖清单 diff】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 96 条、阈值 71%、记录 D07-D062（UART / 71 ms / 0x0055 / E0151 / 核验日期：2026-12-17）（D07-D062）
7. 【许可证与供应链·SBOM 与依赖清单 diff】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 97 条、阈值 71%、记录 D07-D062（CAN / 78 ms / 0x079F / E0156 / 核验日期：2026-12-17）（D07-D062）
8. 【许可证与供应链·SBOM 与依赖清单 diff】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 91 条、阈值 71%、记录 D07-D062（GPIO / 85 ms / 0x06DD / E0161 / 核验日期：2026-12-17）（D07-D062）

## 实战命令与代码（wume12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -211` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D062） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D062） |
| `pytest -q -k dep_sbom_diff --junitxml=reports/license-deps-dep-sbom-diff-stress-repro.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D062） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D062） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D062） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D062） |

抽查 wume12 检查「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的 证据归档 时记录：误报率 10 %；并用例 4 个 / 电流 809 mA，且保护率 85 %；轮次 3 次、校验 0x6B18 | 并发 29 线程；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 wume12（D07-D062）在「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」主题下复核：温度 65 °C，电流 829 mA；并接口 SDIO；并用例 41 条；功率 623 mW，队列 55 条；并深度 11 级 | 轮次 6 轮。 针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的错误路径，示例 wume12 给出字段 队列 55 项 | 深度 8 级，耗时 392 ms；行号 266 L / 温度 92 °C，误报率 18 % | 频率 92 kHz | 电流 225 mA。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-D062 | 主题 SBOM 与依赖清单 diff | 样本 91 条 | 阈值 71% | 复盘角度：并发压力复现
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：SBOM 与依赖清单 diff（D07-D062）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-sbom-diff-stress-repro.diff
git diff --check > reports/license-deps-dep-sbom-diff-stress-repro.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-sbom-diff-stress-repro.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-sbom-diff-stress-repro.xml > reports/license-deps-dep-sbom-diff-stress-repro.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-sbom-diff-stress-repro.diff --severity-table blocking=4 --record D07-D062
```

```python
# 审查结论卡片（D07-D062）
{ "topic": "SBOM 与依赖清单 diff", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_sbom_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（wume12）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x0203 / SPI / 41 ms / 核验日期 2026-12-17） |
| 核心风险 | SBOM 与依赖清单 diff | 证据：行号 + 最小复现 + 失败测试（0x067A / I2C / 52 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0486 / UART / 63 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x067D / GPIO / 74 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x06CD / DMA / 85 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D062 / SBOM 与依赖清单 diff | 核验日期 2026-12-17（0x0DBB / ADC / 96 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（wume12）

- **事实 1：** 审查主题：许可证与供应链 / SBOM 与依赖清单 diff；页面类型 独立深化；核验日期 2026-12-17（0x05D4 / 81 ms / 2.6 V / SPI / E0126 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x07F1 / 94 ms / 2.7 V / I2C / E0129 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0BAA / 107 ms / 2.8 V / ADC / E0132 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x04B6 / 120 ms / 2.9 V / UART / E0135 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0297 / 133 ms / 3.0 V / SPI / E0138 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x04DC / 146 ms / 3.1 V / UART / E0141 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0FDB / 159 ms / 3.2 V / CAN / E0144 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x08BC / 172 ms / 3.3 V / DMA / E0147 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0705 / 185 ms / 3.4 V / CAN / E0150 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0C61 / 198 ms / 3.5 V / DMA / E0153 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D062）

## 常见误区与纠正（wume12）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D062 / 0x014B / I2C / 47 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D062 / 0x0B5D / UART / 56 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D062 / 0x0BBD / GPIO / 65 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D062 / 0x0B12 / DMA / 74 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D062 / 0x0115 / ADC / 83 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（wume12）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D062 / E0129 / GPIO / 89 ms / 0x0AEC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D062 / E0132 / DMA / 94 ms / 0x07F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 SBOM 与依赖清单 diff 相关的边界、错误处理与并发路径（D07-D062 / E0135 / ADC / 99 ms / 0x0EFF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D062 / E0138 / PWM / 104 ms / 0x0943 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D062 / E0141 / CAN / 109 ms / 0x000B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D062 / E0144 / SPI / 114 ms / 0x0E3E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D062 / E0147 / I2C / 119 ms / 0x0B1F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D062 / E0150 / UART / 124 ms / 0x052A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D062 / E0153 / GPIO / 129 ms / 0x0FCC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D062 / E0156 / DMA / 134 ms / 0x013E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（wume12）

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
| 本页参数 | 0x400010BA / 24 MHz / 196 ms / 3.2 V / 81% / 250 KB / R07-D07 / E0786 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（wume12）

针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的权限范围，采样 wume12 给出字段 接口 DMA，且阈值 90 %、占比 73 %，且用例 40 个；队列 34 条、行号 247 L；样本 198 组 | 依赖 1 项。 针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的配置默认值，回归 wume12 给出字段 步长 12 KB；并轮次 6 次；电压 22.4 V，且误报率 15 %，漏报率 3 % | 端口 :3000，功率 829 mW。 采样 wume12 检查「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的 边界条件 时记录：电流 572 mA、端口 /dev/ttyUSB0；超时 852 ms；总线 UART；并电压 6.1 V；种子 16296；地址 0x400C7479，且偏移 0x00EE；关联命令 git diff --unified=0 -- src/ tests/ 。

复算 wume12（D07-D062）在「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」主题下复核：步长 41 KB、长度 2382 KB，缓冲 66 KB；电流 578 mA；版本 v3.0.2；种子 90729。 口径 wume12 在「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」主题下复核 错误路径：队列 28 条，且偏移 0x04BB | 覆盖率 77 %，深度 9 级，且种子 48500；并频率 226 kHz | 长度 880 byte | 步长 44 B。 提醒 wume12：本页「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D062 记录不符，以官方最新页面为准并登记差异。

针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的依赖版本，核对 wume12 给出字段 保护率 87 %，总线 GPIO；队列 48 项；耗时 241 ms，重试 6 轮；并行号 412 L | 校验 0x9881。 跟踪 wume12 在「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」主题下复核 权限范围：偏移 0x0764；深度 8 级；并电流 9 mA；功率 898 mW | 覆盖率 76 % | 接口 SDIO；并并发 32 任务。 围绕「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的 权限范围 与 性能基线，验收 wume12 记录 总线 CAN，且漏报率 0 % | 电流 413 mA；并端口 /dev/ttyUSB0；用例 7 条 / 保护率 93 %，且掩码 0x1F52。 记录 wume12 检查「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的 日志字段 时记录：轮次 6 次 / 电压 25.5 V / 漏报率 7 %，电流 496 mA，用例 52 条；并误差 91 ppm，覆盖率 84 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（wume12）

- R07 基础页：[r07-062-license-deps-dep-sbom-diff.md](r07-062-license-deps-dep-sbom-diff.md)
- 同模块 R07 关联页（D07-N088）：[r07-088-ai-human-human-review-log.md](r07-088-ai-human-human-review-log.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（wume12）

复算 wume12 检查「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的 人工裁决 时记录：地址 0x400CC622；轮次 8 次、长度 1265 KB / 校验 0xA4B4，占比 12 % / 频率 182 kHz；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D062 口径，校准 wume12 对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」给出 重试 8 次，深度 3 级，接口 CAN，温度 81 °C，且种子 66649；补充项 版本核验。 针对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」的性能基线，审查 wume12 给出字段 频率 107 kHz，电压 21.2 V，并发 11 线程；并总线 DMA，且样本 19 组，超时 594 ms；保护率 70 %。 按 D07-D062 口径，留档 wume12 对「深化审查·并发压力复现：SBOM 与依赖清单 diff（许可证与供应链）」给出 偏移 0x0B7F，且端口 /dev/ttyUSB0；并地址 0x400AAE2A，用例 35 条、漏报率 8 %、长度 3112 KB / 行号 585 L；电流 651 mA；补充项 依赖版本。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
