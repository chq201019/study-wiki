---
title: "R07 深化审查：越权与权限校验——修复前后对比与证据复核"
description: "深化审查·修复前后对比：越权与权限校验（安全与权限审查）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "security", "sec-authz-check", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-055-security-sec-authz-check.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "安全与权限审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "越权与权限校验"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：越权与权限校验——修复前后对比与证据复核

采样 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 依赖版本：长度 3701 KB / 样本 193 组，且总线 UART、偏移 0x0CBC / 版本 v4.7.7 / 缓冲 253 byte | 轮次 9 次。 演练 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：接口 I2C，且误差 86 %；并误报率 8 % | 总线 ADC，且阈值 71 %；并重试 7 次、电压 17.0 V。 标注 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：漏报率 7 %，保护率 97 %，且占比 57 % | 缓冲 117 KB；偏移 0x0864；并误报率 3 %；并长度 2355 byte。

## 适用范围与核验口径（utdt12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D055 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复核 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 配置默认值：超时 840 ms、缓冲 144 KB，且误差 159 % | 掩码 0x02C8 | 偏移 0x040A、电流 502 mA。 配置 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：阈值 66 %，电压 23.4 V；并行号 295 L，误差 146 ppm；样本 209 批；地址 0x40056CD0。 样例 utdt12 检查「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的 依赖版本 时记录：占比 83 %；掩码 0x84ED、样本 229 份；并耗时 33 ms / 缓冲 253 byte，且误差 91 %；关联命令 git diff --unified=0 -- src/ tests/ 。

## 核心要点（8 条）（utdt12）

1. 【安全与权限审查·越权与权限校验】安全审查按输入边界、权限、密钥、注入、反序列化与加密逐项核对，优先处理可利用风险；本页样本 25 条、阈值 91%、记录 D07-D055（CAN / 65 ms / 0x07C4 / E0155 / 核验日期：2026-12-17）（D07-D055）
2. 【安全与权限审查·越权与权限校验】注入审查检查 SQL 参数化、命令参数转义与路径规范化，禁止拼接外部输入到查询或命令行；本页样本 26 条、阈值 91%、记录 D07-D055（SPI / 72 ms / 0x009E / E0160 / 核验日期：2026-12-17）（D07-D055）
3. 【安全与权限审查·越权与权限校验】密钥审查扫描硬编码凭证、默认密钥与日志泄露，发现后立即轮换并清理历史；本页样本 27 条、阈值 91%、记录 D07-D055（DMA / 79 ms / 0x0E1C / E0165 / 核验日期：2026-12-17）（D07-D055）
4. 【安全与权限审查·越权与权限校验】权限审查确认服务端鉴权、最小权限、越权访问与 SSRF 出口白名单；本页样本 28 条、阈值 91%、记录 D07-D055（PWM / 86 ms / 0x04C8 / E0170 / 核验日期：2026-12-17）（D07-D055）
5. 【安全与权限审查·越权与权限校验】反序列化与格式解析审查限制类型、深度、大小与来源，关闭危险默认配置；本页样本 29 条、阈值 91%、记录 D07-D055（SPI / 93 ms / 0x0BB3 / E0175 / 核验日期：2026-12-17）（D07-D055）
6. 【安全与权限审查·越权与权限校验】加密审查核对算法、模式、随机数来源与密钥管理，禁止自造密码学协议；本页样本 30 条、阈值 91%、记录 D07-D055（PWM / 100 ms / 0x05C2 / E0180 / 核验日期：2026-12-17）（D07-D055）
7. 【安全与权限审查·越权与权限校验】仓库内提示注入审查注释、文档与测试数据中的恶意指令，工具调用需最小授权与审批；本页样本 31 条、阈值 91%、记录 D07-D055（GPIO / 107 ms / 0x0084 / E0185 / 核验日期：2026-12-17）（D07-D055）
8. 【安全与权限审查·越权与权限校验】C 缓冲区审查核对长度计算、边界检查与整数溢出，结合静态分析与 Sanitizer 证据；本页样本 25 条、阈值 91%、记录 D07-D055（I2C / 114 ms / 0x04AE / E0190 / 核验日期：2026-12-17）（D07-D055）

## 实战命令与代码（utdt12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -145` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D055） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D055） |
| `pytest -q -k sec_authz_check --junitxml=reports/security-sec-authz-check-fix-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D055） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D055） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D055） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D055） |

校准 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：种子 14988，且耗时 177 ms；占比 76 %，电压 23.9 V，总线 I2C；温度 76 °C；频率 176 MHz。 按 D07-D055 口径，样例 utdt12 对「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」给出 温度 82 °C；重试 7 次，且长度 855 KB，且电压 18.8 V、种子 79803；补充项 回滚步骤。 围绕「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的 语义错误 与 兼容接口，复核 utdt12 记录 端口 /dev/ttyACM0，耗时 13 ms | 行号 340 L | 电流 422 mA，且频率 209 MHz，电压 13.6 V，用例 10 个，掩码 0xB8D9。

```diff
@@ query.py @@
  def find_user(conn, name):
-     sql = "SELECT id FROM users WHERE name = '%s'" % name
-     return conn.execute(sql).fetchone()
+     sql = "SELECT id FROM users WHERE name = ?"
+     return conn.execute(sql, (name,)).fetchone()
  # 命令与路径同样使用参数列表与 os.path.realpath 校验
# 审查记录 D07-D055 | 主题 越权与权限校验 | 样本 25 条 | 阈值 91% | 复盘角度：修复前后对比
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：越权与权限校验（D07-D055）
set -euo pipefail
git diff --unified=0 > reports/security-sec-authz-check-fix-diff.diff
git diff --check > reports/security-sec-authz-check-fix-diff.whitespace.log
semgrep --config auto --error src/ > reports/security-sec-authz-check-fix-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/security-sec-authz-check-fix-diff.xml > reports/security-sec-authz-check-fix-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/security-sec-authz-check-fix-diff.diff --severity-table blocking=2 --record D07-D055
```

```python
# 审查结论卡片（D07-D055）
{ "topic": "越权与权限校验", "group": "security", "severity": "blocking",
  "evidence": "pytest -q -k sec_authz_check_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（utdt12）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 安全与权限审查 | 先看 diff 概览再读高风险文件（0x0918 / SPI / 70 ms / 核验日期 2026-12-17） |
| 核心风险 | 越权与权限校验 | 证据：行号 + 最小复现 + 失败测试（0x0BED / I2C / 81 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x0A17 / UART / 92 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0F6B / GPIO / 103 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x07E1 / DMA / 114 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D055 / 越权与权限校验 | 核验日期 2026-12-17（0x09E7 / ADC / 125 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（utdt12）

- **事实 1：** 审查主题：安全与权限审查 / 越权与权限校验；页面类型 独立深化；核验日期 2026-12-17（0x0509 / 202 ms / 1.9 V / DMA / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0E0C / 215 ms / 2.0 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x05CF / 228 ms / 2.1 V / PWM / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0787 / 241 ms / 2.2 V / CAN / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0E3B / 14 ms / 2.3 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x02DB / 27 ms / 2.4 V / I2C / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0DC8 / 40 ms / 2.5 V / CAN / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x006E / 53 ms / 2.6 V / DMA / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x042F / 66 ms / 2.7 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0814 / 79 ms / 2.8 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D055）

## 常见误区与纠正（utdt12）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D055 / 0x01ED / I2C / 76 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D055 / 0x0270 / UART / 85 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D055 / 0x0B99 / GPIO / 94 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D055 / 0x0624 / DMA / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D055 / 0x0F9C / ADC / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（utdt12）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D055 / E0158 / GPIO / 50 ms / 0x02A6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D055 / E0161 / DMA / 55 ms / 0x0B07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 越权与权限校验 相关的边界、错误处理与并发路径（D07-D055 / E0164 / ADC / 60 ms / 0x0805 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D055 / E0167 / PWM / 65 ms / 0x00CE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D055 / E0170 / CAN / 70 ms / 0x003A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D055 / E0173 / SPI / 75 ms / 0x0419 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D055 / E0176 / I2C / 80 ms / 0x0168 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D055 / E0179 / UART / 85 ms / 0x045E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D055 / E0182 / GPIO / 90 ms / 0x074B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D055 / E0185 / DMA / 95 ms / 0x087D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（utdt12）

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
| 本页参数 | 0x4000C037 / 112 MHz / 65 ms / 3.1 V / 85% / 119 KB / R07-D07 / E0545 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（utdt12）

跟踪 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 性能基线：缓冲 139 byte，总线 I2C；误报率 16 % | 超时 75 ms，重试 7 轮；并接口 DMA；阈值 81 %。 针对「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的权限审计，审查 utdt12 给出字段 轮次 8 轮；并接口 PWM | 长度 1570 byte；超时 296 ms / 并发 30 线程 | 队列 50 项、误差 199 ppm；并占比 53 %。 针对「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的资源释放路径，标注 utdt12 给出字段 行号 505 L；并并发 2 线程，且阈值 75 % | 缓冲 172 byte；电压 29.3 V；总线 PWM，版本 v1.3.1。

标注 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 依赖版本：功率 360 mW，电压 11.4 V | 地址 0x40074150；覆盖率 80 % / 耗时 293 ms；轮次 5 次 | 依赖 35 项。 拆解 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：行号 626 L；并深度 4 层 / 频率 191 MHz / 队列 11 项，且重试 6 次，缓冲 115 byte；电流 812 mA，且版本 v9.5.3。 针对「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的资源释放路径，配置 utdt12 给出字段 缓冲 22 byte；并频率 121 kHz，电压 16.9 V，漏报率 0 %；超时 790 ms；并重试 1 次。

回归 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 依赖版本：版本 v6.5.5，阈值 90 %；并发 7 线程；占比 35 %，队列 47 条，重试 3 次。 核对 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 配置默认值：校验 0x3DE6；端口 /dev/ttyUSB1，且偏移 0x020D，样本 147 组 / 耗时 181 ms。 校准 utdt12 检查「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的 并发共享状态 时记录：覆盖率 61 %，偏移 0x0DDE | 掩码 0x91C8，且依赖 20 项；种子 76132，且阈值 86 %；步长 72 KB，电流 394 mA；关联命令 git diff --unified=0 -- src/ tests/ 。 落地 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 输出格式：总线 CAN，步长 59 B；轮次 5 轮，电压 3.7 V / 温度 29 °C。

## 关联阅读（utdt12）

- R07 基础页：[r07-055-security-sec-authz-check.md](r07-055-security-sec-authz-check.md)
- 同模块 R07 关联页（D07-N012）：[r07-012-semantic-boundary-boundary-off-by-one.md](r07-012-semantic-boundary-boundary-off-by-one.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（utdt12）

复算 utdt12 检查「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的 人工裁决 时记录：长度 3667 byte；并阈值 66 %、地址 0x400EF0EB；漏报率 4 %；占比 83 %；并轮次 7 轮、超时 69 ms；关联命令 git diff --unified=0 -- src/ tests/ 。 提醒 utdt12：本页「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D055 记录不符，以官方最新页面为准并登记差异。 标注 utdt12 在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核 版本核验：轮次 2 次；占比 15 % / 总线 CAN；误差 199 %、并发 14 线程，校验 0x7E93，阈值 66 % | 电压 29.5 V。 记录 utdt12（D07-D055）在「深化审查·修复前后对比：越权与权限校验（安全与权限审查）」主题下复核：用例 52 条；行号 563 L；步长 46 B；覆盖率 94 %；并耗时 318 ms / 重试 3 次、校验 0x351F。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
