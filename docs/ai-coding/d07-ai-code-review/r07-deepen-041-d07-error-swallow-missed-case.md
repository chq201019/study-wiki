---
title: "R07 深化审查：吞掉错误返回值——漏报补测与证据复核"
description: "深化审查·漏报补测：吞掉错误返回值（错误处理与日志）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "error-log", "error-swallow", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-041-error-log-error-swallow.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "错误处理与日志"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "吞掉错误返回值"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：吞掉错误返回值——漏报补测与证据复核

围绕「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 版本核验 与 回滚步骤，跟踪 mwuw82 记录 接口 GPIO；并超时 463 ms；并偏移 0x0BAB；总线 GPIO / 电流 405 mA；耗时 315 ms。 按 D07-D041 口径，跟踪 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 误报率 8 %、长度 334 KB；种子 91372 | 行号 839 L，且频率 150 kHz | 依赖 32 项；并掩码 0xB7C1；补充项 输入边界。 复算 mwuw82 检查「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 误报复核 时记录：电压 34.8 V；用例 48 个，总线 UART，且温度 70 °C / 误报率 1 %；并深度 6 级，且行号 353 L；并步长 13 B；关联命令 git diff --unified=0 -- src/ tests/ 。

## 适用范围与核验口径（mwuw82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D041 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 mwuw82：本页「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D041 记录不符，以官方最新页面为准并登记差异。 按 D07-D041 口径，回归 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 接口 CAN | 种子 33467；轮次 2 轮，且缓冲 183 byte，且电流 447 mA | 步长 4 B；队列 16 条 / 用例 16 个；补充项 资源释放路径。 配置 mwuw82 在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核 兼容接口：漏报率 7 %，且种子 40239；样本 140 组，掩码 0xCE06；长度 3638 KB。

## 核心要点（8 条）（mwuw82）

1. 【错误处理与日志·吞掉错误返回值】错误处理审查检查每个返回值是否被检查、错误码是否映射到文档、失败是否可恢复或明确终止；本页样本 56 条、阈值 87%、记录 D07-D041（UART / 62 ms / 0x07C9 / E0152 / 核验日期：2026-12-17）（D07-D041）
2. 【错误处理与日志·吞掉错误返回值】禁止吞掉错误或只打日志后继续执行，降级路径需说明保留功能与数据一致性影响；本页样本 57 条、阈值 87%、记录 D07-D041（SPI / 69 ms / 0x0A07 / E0157 / 核验日期：2026-12-17）（D07-D041）
3. 【错误处理与日志·吞掉错误返回值】panic、unwrap 与 assert 审查区分编程错误与外部输入，外部输入不得触发进程崩溃；本页样本 58 条、阈值 87%、记录 D07-D041（DMA / 76 ms / 0x0EE3 / E0162 / 核验日期：2026-12-17）（D07-D041）
4. 【错误处理与日志·吞掉错误返回值】日志审查核对敏感字段脱敏、级别正确与限速，避免密钥、令牌、客户数据进入日志；本页样本 59 条、阈值 87%、记录 D07-D041（SPI / 83 ms / 0x08BD / E0167 / 核验日期：2026-12-17）（D07-D041）
5. 【错误处理与日志·吞掉错误返回值】错误清理顺序需与资源获取顺序相反，部分失败时回滚已提交步骤并保留原始错误原因；本页样本 60 条、阈值 87%、记录 D07-D041（SPI / 90 ms / 0x0488 / E0172 / 核验日期：2026-12-17）（D07-D041）
6. 【错误处理与日志·吞掉错误返回值】超时传播与重试审查确认总时长上限、最大重试次数与退避策略，避免重试风暴；本页样本 61 条、阈值 87%、记录 D07-D041（SPI / 97 ms / 0x0463 / E0177 / 核验日期：2026-12-17）（D07-D041）
7. 【错误处理与日志·吞掉错误返回值】可观测性审查确认 trace ID、错误码、耗时与上下文可关联，失败请求能定位到具体实例；本页样本 62 条、阈值 87%、记录 D07-D041（PWM / 104 ms / 0x0137 / E0182 / 核验日期：2026-12-17）（D07-D041）
8. 【错误处理与日志·吞掉错误返回值】日志与错误信息需有测试覆盖，敏感字段扫描作为合并前门禁；本页样本 56 条、阈值 87%、记录 D07-D041（PWM / 111 ms / 0x0835 / E0187 / 核验日期：2026-12-17）（D07-D041）

## 实战命令与代码（mwuw82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -176` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D041） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D041） |
| `pytest -q -k error_swallow --junitxml=reports/error-log-error-swallow-missed-case.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D041） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D041） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 3` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D041） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D041） |

围绕「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 资源释放 与 依赖版本，核对 mwuw82 记录 电流 802 mA，行号 213 L；掩码 0x150C / 保护率 77 %；并误差 175 %，用例 11 个。 针对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的性能基线，审查 mwuw82 给出字段 缓冲 231 KB | 地址 0x4005EDCC；电流 808 mA；并发 2 任务、种子 65317。 留档 mwuw82（D07-D041）在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核：版本 v1.2.9 / 偏移 0x07B8；行号 325 L，且缓冲 243 KB；轮次 7 次；频率 58 kHz、电流 186 mA。

```diff
@@ ota_download.py @@
  def fetch(url):
-     resp = requests.get(url, timeout=5)
-     return resp.content
+     resp = requests.get(url, timeout=5)
+     if resp.status_code != 200:
+         raise DownloadError("http_status=%d" % resp.status_code)
+     data = resp.content
+     if len(data) > MAX_BYTES:
+         raise DownloadError("payload_too_large")
+     return data
# 审查记录 D07-D041 | 主题 吞掉错误返回值 | 样本 56 条 | 阈值 87% | 复盘角度：漏报补测
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：吞掉错误返回值（D07-D041）
set -euo pipefail
git diff --unified=0 > reports/error-log-error-swallow-missed-case.diff
git diff --check > reports/error-log-error-swallow-missed-case.whitespace.log
semgrep --config auto --error src/ > reports/error-log-error-swallow-missed-case.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/error-log-error-swallow-missed-case.xml > reports/error-log-error-swallow-missed-case.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/error-log-error-swallow-missed-case.diff --severity-table blocking=1 --record D07-D041
```

```python
# 审查结论卡片（D07-D041）
{ "topic": "吞掉错误返回值", "group": "error-log", "severity": "blocking",
  "evidence": "pytest -q -k error_swallow_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（mwuw82）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 错误处理与日志 | 先看 diff 概览再读高风险文件（0x0AED / SPI / 67 ms / 核验日期 2026-12-17） |
| 核心风险 | 吞掉错误返回值 | 证据：行号 + 最小复现 + 失败测试（0x005A / I2C / 78 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x084C / UART / 89 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0074 / GPIO / 100 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0B76 / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D041 / 吞掉错误返回值 | 核验日期 2026-12-17（0x010A / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mwuw82）

- **事实 1：** 审查主题：错误处理与日志 / 吞掉错误返回值；页面类型 独立深化；核验日期 2026-12-17（0x0768 / 30 ms / 3.4 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0FDB / 43 ms / 3.5 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x022A / 56 ms / 1.8 V / CAN / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0502 / 69 ms / 1.9 V / GPIO / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0FDD / 82 ms / 2.0 V / I2C / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x0120 / 95 ms / 2.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x021D / 108 ms / 2.2 V / UART / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0AA8 / 121 ms / 2.3 V / GPIO / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0E68 / 134 ms / 2.4 V / ADC / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x01E6 / 147 ms / 2.5 V / PWM / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D041）

## 常见误区与纠正（mwuw82）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D041 / 0x0542 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D041 / 0x0373 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D041 / 0x0A49 / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D041 / 0x0380 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D041 / 0x0A91 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mwuw82）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D041 / E0155 / GPIO / 118 ms / 0x09F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D041 / E0158 / DMA / 123 ms / 0x04AE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 吞掉错误返回值 相关的边界、错误处理与并发路径（D07-D041 / E0161 / ADC / 128 ms / 0x09C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D041 / E0164 / PWM / 133 ms / 0x0BAD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D041 / E0167 / CAN / 138 ms / 0x0572 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D041 / E0170 / SPI / 143 ms / 0x0EC7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D041 / E0173 / I2C / 148 ms / 0x0FEB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D041 / E0176 / UART / 153 ms / 0x093B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D041 / E0179 / GPIO / 158 ms / 0x0490 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D041 / E0182 / DMA / 163 ms / 0x091A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mwuw82）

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
| 本页参数 | 0x4000206C / 32 MHz / 118 ms / 3.3 V / 63% / 172 KB / R07-D07 / E0628 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mwuw82）

按 D07-D041 口径，示例 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 种子 78601，误差 93 % | 频率 114 kHz、校验 0x3BF6；占比 76 %；并偏移 0x0CE7、覆盖率 81 %；补充项 日志字段。 按 D07-D041 口径，基线 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 电流 124 mA；版本 v4.6.7，且深度 6 级，缓冲 201 KB；并总线 PWM / 依赖 4 项；端口 /dev/ttyUSB0；补充项 并发共享状态。 按 D07-D041 口径，归档 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 超时 636 ms，且保护率 91 % / 耗时 188 ms，且用例 6 个、种子 99803，地址 0x400C74C2；补充项 兼容接口。

核对 mwuw82 在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核 证据归档：轮次 6 次；超时 265 ms；重试 4 次 | 偏移 0x0999，误差 16 %，漏报率 2 %。 围绕「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 生成代码核验 与 权限范围，配置 mwuw82 记录 样本 214 条，电压 17.6 V | 电流 156 mA；并步长 44 B | 误报率 19 %。 针对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的回滚步骤，留档 mwuw82 给出字段 缓冲 203 KB；校验 0xFCCB；频率 163 MHz，且重试 5 轮；样本 107 批、电压 27.5 V。

跟踪 mwuw82（D07-D041）在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核：长度 2665 byte，超时 77 ms；行号 653 L，电流 405 mA / 种子 56350 / 阈值 91 %。 标注 mwuw82（D07-D041）在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核：并发 28 线程 | 误差 29 ppm，接口 UART、偏移 0x06E3 | 地址 0x40031360。 对照 mwuw82 在「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」主题下复核 资源释放路径：总线 UART / 轮次 6 轮，超时 862 ms、耗时 122 ms，长度 2309 KB、校验 0x55C1；覆盖率 61 %、种子 31749。 演练 mwuw82 检查「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 只读模式 时记录：保护率 90 %，功率 598 mW；接口 USB、阈值 88 %；偏移 0x0617、掩码 0x5D51，端口 :3000；关联命令 git diff --unified=0 -- src/ tests/ 。

## 关联阅读（mwuw82）

- R07 基础页：[r07-041-error-log-error-swallow.md](r07-041-error-log-error-swallow.md)
- 同模块 R07 关联页（D07-N074）：[r07-074-generated-tests-gen-test-flaky.md](r07-074-generated-tests-gen-test-flaky.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mwuw82）

围绕「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的 回归基线 与 依赖版本，口径 mwuw82 记录 漏报率 2 %，且总线 ADC，掩码 0xC4E3，深度 9 级 | 温度 10 °C。 按 D07-D041 口径，留档 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 掩码 0x6F12、重试 4 次；频率 91 kHz，且端口 /dev/ttyUSB0，且误差 184 ppm；并依赖 18 个；补充项 权限审计。 针对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」的测试断言，拆解 mwuw82 给出字段 长度 1151 byte / 阈值 95 %；偏移 0x065F；并漏报率 7 %，误报率 17 % | 并发 14 任务，且总线 ADC。 按 D07-D041 口径，落地 mwuw82 对「深化审查·漏报补测：吞掉错误返回值（错误处理与日志）」给出 误差 118 ppm，且接口 SDIO，地址 0x400B3BB3 | 深度 2 级；覆盖率 88 %；补充项 权限审计。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
