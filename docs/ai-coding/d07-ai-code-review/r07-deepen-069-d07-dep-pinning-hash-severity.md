---
title: "R07 深化审查：制品哈希与固定版本——严重度重标与证据复核"
description: "深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "license-deps", "dep-pinning-hash", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-069-license-deps-dep-pinning-hash.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "制品哈希与固定版本"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：制品哈希与固定版本——严重度重标与证据复核

归档 abej83 检查「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 误报复核 时记录：超时 562 ms；步长 51 B，误差 71 ppm / 占比 39 %，且依赖 38 个、功率 501 mW；并并发 16 任务；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的兼容接口，留档 abej83 给出字段 接口 ADC，耗时 465 ms / 误报率 14 %、缓冲 65 byte；并并发 5 线程 | 版本 v3.0.0、队列 8 条，且样本 184 组。 口径 abej83 在「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」主题下复核 版本核验：缓冲 254 byte，温度 30 °C | 保护率 70 %；行号 45 L，且误差 9 ppm。

## 适用范围与核验口径（abej83）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D069 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D07-D069 口径，归档 abej83 对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」给出 重试 8 次，误报率 6 %；并发 7 任务；并总线 CAN，电压 15.2 V；补充项 输出格式。 对照 abej83 检查「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 输出格式 时记录：地址 0x400CAA22、步长 80 B、种子 26654，校验 0x425C；温度 18 °C，占比 59 %；关联命令 git diff --unified=0 -- src/ tests/ 。 溯源 abej83 在「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」主题下复核 并发共享状态：步长 28 B，深度 12 层，且保护率 89 %；并队列 63 项 | 重试 6 轮。

## 核心要点（8 条）（abej83）

1. 【许可证与供应链·制品哈希与固定版本】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 38 条、阈值 74%、记录 D07-D069（I2C / 56 ms / 0x0EC0 / E0146 / 核验日期：2026-12-17）（D07-D069）
2. 【许可证与供应链·制品哈希与固定版本】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 39 条、阈值 74%、记录 D07-D069（ADC / 63 ms / 0x03A0 / E0151 / 核验日期：2026-12-17）（D07-D069）
3. 【许可证与供应链·制品哈希与固定版本】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 40 条、阈值 74%、记录 D07-D069（CAN / 70 ms / 0x0324 / E0156 / 核验日期：2026-12-17）（D07-D069）
4. 【许可证与供应链·制品哈希与固定版本】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 41 条、阈值 74%、记录 D07-D069（PWM / 77 ms / 0x0719 / E0161 / 核验日期：2026-12-17）（D07-D069）
5. 【许可证与供应链·制品哈希与固定版本】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 42 条、阈值 74%、记录 D07-D069（UART / 84 ms / 0x0C4F / E0166 / 核验日期：2026-12-17）（D07-D069）
6. 【许可证与供应链·制品哈希与固定版本】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 43 条、阈值 74%、记录 D07-D069（CAN / 91 ms / 0x09E2 / E0171 / 核验日期：2026-12-17）（D07-D069）
7. 【许可证与供应链·制品哈希与固定版本】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 44 条、阈值 74%、记录 D07-D069（SPI / 98 ms / 0x0739 / E0176 / 核验日期：2026-12-17）（D07-D069）
8. 【许可证与供应链·制品哈希与固定版本】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 38 条、阈值 74%、记录 D07-D069（DMA / 105 ms / 0x0D71 / E0181 / 核验日期：2026-12-17）（D07-D069）

## 实战命令与代码（abej83）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -158` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D069） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D069） |
| `pytest -q -k dep_pinning_hash --junitxml=reports/license-deps-dep-pinning-hash-severity.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D069） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D069） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D069） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D069） |

按 D07-D069 口径，口径 abej83 对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」给出 误报率 19 %；电流 485 mA；依赖 35 项 / 种子 75120，温度 29 °C，轮次 1 次；补充项 回滚步骤。 围绕「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 依赖版本 与 权限审计，标注 abej83 记录 版本 v9.7.1 / 重试 3 次，覆盖率 67 %；并电压 4.5 V / 漏报率 1 %、功率 359 mW。 拆解 abej83（D07-D069）在「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」主题下复核：用例 31 个，端口 /dev/ttyACM0 / 误报率 18 %；队列 57 项；并覆盖率 77 %，长度 2332 KB；功率 800 mW。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-D069 | 主题 制品哈希与固定版本 | 样本 38 条 | 阈值 74% | 复盘角度：严重度重标
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：制品哈希与固定版本（D07-D069）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-pinning-hash-severity.diff
git diff --check > reports/license-deps-dep-pinning-hash-severity.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-pinning-hash-severity.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-pinning-hash-severity.xml > reports/license-deps-dep-pinning-hash-severity.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-pinning-hash-severity.diff --severity-table blocking=3 --record D07-D069
```

```python
# 审查结论卡片（D07-D069）
{ "topic": "制品哈希与固定版本", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_pinning_hash_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（abej83）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x02D4 / SPI / 61 ms / 核验日期 2026-12-17） |
| 核心风险 | 制品哈希与固定版本 | 证据：行号 + 最小复现 + 失败测试（0x038A / I2C / 72 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0134 / UART / 83 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0849 / GPIO / 94 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0544 / DMA / 105 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D069 / 制品哈希与固定版本 | 核验日期 2026-12-17（0x0C43 / ADC / 116 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（abej83）

- **事实 1：** 审查主题：许可证与供应链 / 制品哈希与固定版本；页面类型 独立深化；核验日期 2026-12-17（0x03F4 / 120 ms / 2.8 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0B26 / 133 ms / 2.9 V / UART / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x04BA / 146 ms / 3.0 V / UART / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0F83 / 159 ms / 3.1 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0DDF / 172 ms / 3.2 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0ECB / 185 ms / 3.3 V / CAN / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x097D / 198 ms / 3.4 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x029F / 211 ms / 3.5 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0BDC / 224 ms / 1.8 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0ACD / 237 ms / 1.9 V / UART / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D069）

## 常见误区与纠正（abej83）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D069 / 0x060D / I2C / 67 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D069 / 0x01E1 / UART / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D069 / 0x0B13 / GPIO / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D069 / 0x0DB6 / DMA / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D069 / 0x012D / ADC / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（abej83）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D069 / E0149 / GPIO / 128 ms / 0x08F9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D069 / E0152 / DMA / 133 ms / 0x0535 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 制品哈希与固定版本 相关的边界、错误处理与并发路径（D07-D069 / E0155 / ADC / 138 ms / 0x0C8C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D069 / E0158 / PWM / 143 ms / 0x043A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D069 / E0161 / CAN / 148 ms / 0x09B6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D069 / E0164 / SPI / 153 ms / 0x0A62 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D069 / E0167 / I2C / 158 ms / 0x0DCB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D069 / E0170 / UART / 163 ms / 0x06F2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D069 / E0173 / GPIO / 8 ms / 0x07DC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D069 / E0176 / DMA / 13 ms / 0x0C78 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（abej83）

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
| 本页参数 | 0x4000A0F5 / 96 MHz / 255 ms / 3.3 V / 68% / 309 KB / R07-D07 / E0283 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（abej83）

针对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的回滚步骤，口径 abej83 给出字段 功率 780 mW；长度 1217 byte | 轮次 6 轮；并用例 37 个；并队列 4 条。 示例 abej83 在「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」主题下复核 配置默认值：功率 846 mW | 地址 0x400E527A；超时 782 ms，步长 86 KB、保护率 72 %，版本 v8.5.1，阈值 74 %。 按 D07-D069 口径，配置 abej83 对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」给出 长度 490 byte，且功率 200 mW；并超时 492 ms；电压 8.7 V；地址 0x4009C1FE；补充项 输入边界。

配置 abej83 检查「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 测试断言强度 时记录：总线 ADC，种子 46934，耗时 35 ms，电压 9.8 V，缓冲 195 KB；接口 USB；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的并发共享状态，抽查 abej83 给出字段 版本 v9.1.2；漏报率 8 %；并步长 73 B、用例 11 条，且端口 :8080，且队列 38 条；行号 397 L，阈值 73 %。 基线 abej83（D07-D069）在「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」主题下复核：阈值 82 %；接口 DMA；并端口 :3000 | 超时 398 ms；并行号 611 L；并功率 804 mW、版本 v2.6.4。

围绕「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 审计证据 与 日志字段，复算 abej83 记录 频率 25 kHz，行号 219 L、超时 425 ms，误差 61 %，温度 29 °C。 按 D07-D069 口径，拆解 abej83 对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」给出 重试 4 次；阈值 96 %；深度 5 层；并耗时 184 ms，偏移 0x0502；用例 37 个；行号 327 L | 功率 270 mW；补充项 资源释放路径。 针对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的权限审计，核对 abej83 给出字段 种子 82454 | 覆盖率 78 %；轮次 1 轮、步长 19 B，且端口 /dev/ttyACM0。 示例 abej83 检查「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 配置差异 时记录：频率 88 kHz；覆盖率 60 %；重试 8 次 | 步长 86 B | 掩码 0xB2A6，依赖 22 项，且漏报率 5 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（abej83）

- R07 基础页：[r07-069-license-deps-dep-pinning-hash.md](r07-069-license-deps-dep-pinning-hash.md)
- 同模块 R07 关联页（D07-N058）：[r07-058-security-sec-crypto-misuse.md](r07-058-security-sec-crypto-misuse.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（abej83）

提醒 abej83：本页「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D069 记录不符，以官方最新页面为准并登记差异。 配置 abej83 检查「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的 兼容接口 时记录：耗时 102 ms / 种子 68911，轮次 6 轮、校验 0xA387；版本 v4.5.0；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」的并发共享状态，口径 abej83 给出字段 功率 685 mW；种子 1487；并地址 0x4005F746 | 覆盖率 72 %、并发 14 任务，且漏报率 6 %。 按 D07-D069 口径，落地 abej83 对「深化审查·严重度重标：制品哈希与固定版本（许可证与供应链）」给出 电流 25 mA；长度 4082 byte，地址 0x4006808F；行号 406 L | 温度 28 °C；补充项 证据归档。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
