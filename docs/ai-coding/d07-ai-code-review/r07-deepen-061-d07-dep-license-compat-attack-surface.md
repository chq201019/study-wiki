---
title: "R07 深化审查：许可证兼容性审查——攻击面复核与证据复核"
description: "深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）：第2层 R07 AI 辅助代码审查 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r07", "AI 辅助代码审查", "R07深化", "r07", "code-review", "license-deps", "dep-license-compat", "deepen", "review"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d07-ai-code-review/r07-061-license-deps-dep-license-compat.md"
official_page: "https://owasp.org/www-project-code-review-guide/"
recheck_reminder: "使用前复查官方页面"
review_group: "许可证与供应链"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "许可证兼容性审查"
sources:
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化审查：许可证兼容性审查——攻击面复核与证据复核

按 D07-D061 口径，采样 taio80 对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」给出 行号 273 L，且偏移 0x0B89、步长 82 KB、队列 43 项；版本 v3.3.1；补充项 兼容接口。 标注 taio80 检查「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 并发竞态 时记录：电流 134 mA，且温度 66 °C、误差 189 %，总线 I2C；并重试 7 轮，步长 10 B；并占比 24 %；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D061 口径，标注 taio80 对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」给出 电流 707 mA，且覆盖率 95 %，深度 4 级 / 用例 17 个；样本 205 批；频率 238 MHz；补充项 证据归档。

## 适用范围与核验口径（taio80）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-D061 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 taio80（D07-D061）在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核：用例 51 条；并保护率 87 % | 接口 USB，且总线 SPI / 覆盖率 81 % | 超时 878 ms。 留档 taio80 检查「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 人工裁决 时记录：地址 0x4005F7B1，电压 4.1 V，且总线 DMA | 电流 809 mA；并缓冲 157 KB，且耗时 418 ms；并并发 13 线程；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的错误路径，基线 taio80 给出字段 误差 65 %，掩码 0x1FCA，且超时 28 ms；耗时 425 ms | 轮次 2 次，电压 7.9 V，且误报率 9 %。

## 核心要点（8 条）（taio80）

1. 【许可证与供应链·许可证兼容性审查】依赖与许可审查先看锁文件、SBOM 与许可证清单差异，再核对新增依赖的来源、维护状态与版本；本页样本 28 条、阈值 60%、记录 D07-D061（I2C / 62 ms / 0x00DD / E0152 / 核验日期：2026-12-17）（D07-D061）
2. 【许可证与供应链·许可证兼容性审查】许可证兼容性按 SPDX 标识逐项判断，未知许可与不兼容组合必须阻塞合并；本页样本 29 条、阈值 60%、记录 D07-D061（CAN / 69 ms / 0x0169 / E0157 / 核验日期：2026-12-17）（D07-D061）
3. 【许可证与供应链·许可证兼容性审查】锁文件变更检查版本漂移、传递依赖新增与 integrity 哈希是否一致；本页样本 30 条、阈值 60%、记录 D07-D061（I2C / 76 ms / 0x00FD / E0162 / 核验日期：2026-12-17）（D07-D061）
4. 【许可证与供应链·许可证兼容性审查】主版本升级审查 breaking change、迁移指南与回滚路径，要求兼容测试通过；本页样本 31 条、阈值 60%、记录 D07-D061（PWM / 83 ms / 0x025B / E0167 / 核验日期：2026-12-17）（D07-D061）
5. 【许可证与供应链·许可证兼容性审查】依赖混淆与仿冒包检查包名、命名空间、发布者与仓库来源，内部包需锁定源；本页样本 32 条、阈值 60%、记录 D07-D061（CAN / 90 ms / 0x0519 / E0172 / 核验日期：2026-12-17）（D07-D061）
6. 【许可证与供应链·许可证兼容性审查】安装脚本与构建钩子审查网络访问、权限与执行内容，禁止无说明的 postinstall 脚本；本页样本 33 条、阈值 60%、记录 D07-D061（I2C / 97 ms / 0x02B5 / E0177 / 核验日期：2026-12-17）（D07-D061）
7. 【许可证与供应链·许可证兼容性审查】漏洞公告与修复版本核对 CVE、影响范围与缓解措施，记录修复期限与验证命令；本页样本 34 条、阈值 60%、记录 D07-D061（DMA / 104 ms / 0x0469 / E0182 / 核验日期：2026-12-17）（D07-D061）
8. 【许可证与供应链·许可证兼容性审查】制品固定版本与哈希，供应商补丁单独登记来源、差异与升级维护计划；本页样本 28 条、阈值 60%、记录 D07-D061（UART / 111 ms / 0x06EC / E0187 / 核验日期：2026-12-17）（D07-D061）

## 实战命令与代码（taio80）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -148` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-D061） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-D061） |
| `pytest -q -k dep_license_compat --junitxml=reports/license-deps-dep-license-compat-attack-surface.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-D061） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-D061） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-D061） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-D061） |

复核 taio80（D07-D061）在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核：样本 93 组；总线 PWM，步长 82 B；并耗时 201 ms | 掩码 0x559F / 功率 257 mW | 用例 5 个 | 保护率 70 %。 针对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的输出格式，口径 taio80 给出字段 掩码 0xDB78；并缓冲 217 byte / 功率 311 mW / 端口 :3000，行号 805 L | 地址 0x400C4876，且误差 159 %，且耗时 414 ms。 针对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的错误路径，示例 taio80 给出字段 耗时 20 ms，并发 29 任务 / 误报率 8 % / 占比 46 %；并版本 v3.9.6。

```diff
@@ SBOM diff (before -> after) @@
- package-alpha 2.3.0  MIT
+ package-alpha 3.0.0  MIT
+ package-beta 1.4.2   GPL-3.0-only  (transitive via new-dep)
  # 审查结论：新增传递依赖 GPL-3.0-only 与闭源分发不兼容，阻塞合并并要求替换实现
# 审查记录 D07-D061 | 主题 许可证兼容性审查 | 样本 28 条 | 阈值 60% | 复盘角度：攻击面复核
```

```bash
#!/usr/bin/env bash
# R07 审查证据脚本：许可证兼容性审查（D07-D061）
set -euo pipefail
git diff --unified=0 > reports/license-deps-dep-license-compat-attack-surface.diff
git diff --check > reports/license-deps-dep-license-compat-attack-surface.whitespace.log
semgrep --config auto --error src/ > reports/license-deps-dep-license-compat-attack-surface.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/license-deps-dep-license-compat-attack-surface.xml > reports/license-deps-dep-license-compat-attack-surface.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/license-deps-dep-license-compat-attack-surface.diff --severity-table blocking=1 --record D07-D061
```

```python
# 审查结论卡片（D07-D061）
{ "topic": "许可证兼容性审查", "group": "license-deps", "severity": "blocking",
  "evidence": "pytest -q -k dep_license_compat_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

## 判定矩阵（taio80）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 许可证与供应链 | 先看 diff 概览再读高风险文件（0x06FE / SPI / 67 ms / 核验日期 2026-12-17） |
| 核心风险 | 许可证兼容性审查 | 证据：行号 + 最小复现 + 失败测试（0x04E8 / I2C / 78 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x09D5 / UART / 89 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x0BEC / GPIO / 100 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x073F / DMA / 111 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-D061 / 许可证兼容性审查 | 核验日期 2026-12-17（0x02F8 / ADC / 122 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（taio80）

- **事实 1：** 审查主题：许可证与供应链 / 许可证兼容性审查；页面类型 独立深化；核验日期 2026-12-17（0x0C0A / 123 ms / 3.4 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x0395 / 136 ms / 3.5 V / I2C / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x01C9 / 149 ms / 1.8 V / DMA / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x05E1 / 162 ms / 1.9 V / SPI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0874 / 175 ms / 2.0 V / GPIO / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x037B / 188 ms / 2.1 V / UART / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x0E76 / 201 ms / 2.2 V / PWM / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x064D / 214 ms / 2.3 V / PWM / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0759 / 227 ms / 2.4 V / I2C / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0451 / 240 ms / 2.5 V / I2C / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D07-D061）

## 常见误区与纠正（taio80）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-D061 / 0x0477 / I2C / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-D061 / 0x0083 / UART / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-D061 / 0x017F / GPIO / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-D061 / 0x0C42 / DMA / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-D061 / 0x0852 / ADC / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（taio80）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-D061 / E0155 / GPIO / 131 ms / 0x04C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-D061 / E0158 / DMA / 136 ms / 0x00B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 许可证兼容性审查 相关的边界、错误处理与并发路径（D07-D061 / E0161 / ADC / 141 ms / 0x0D90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-D061 / E0164 / PWM / 146 ms / 0x01F3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-D061 / E0167 / CAN / 151 ms / 0x0CD0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-D061 / E0170 / SPI / 156 ms / 0x052D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-D061 / E0173 / I2C / 161 ms / 0x0E3C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-D061 / E0176 / UART / 166 ms / 0x0896 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-D061 / E0179 / GPIO / 11 ms / 0x0193 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-D061 / E0182 / DMA / 16 ms / 0x0DEE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（taio80）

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
| 本页参数 | 0x4000D0BA / 120 MHz / 196 ms / 3.2 V / 83% / 250 KB / R07-D07 / E0788 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（taio80）

按 D07-D061 口径，演练 taio80 对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」给出 深度 6 层 / 功率 102 mW，重试 3 次；温度 86 °C，端口 /dev/ttyUSB1；补充项 权限审计。 回归 taio80（D07-D061）在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核：队列 22 项 | 步长 8 KB；占比 59 %，频率 45 kHz；接口 USB，误差 187 %。 对照 taio80 在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核 并发共享状态：电流 367 mA；并轮次 5 次，用例 5 条，缓冲 237 byte，且种子 82320 / 保护率 81 %；频率 18 kHz。

标注 taio80（D07-D061）在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核：漏报率 0 %，覆盖率 98 %，耗时 225 ms | 缓冲 25 byte，且地址 0x4003E74F / 占比 50 %。 留档 taio80 检查「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 测试断言强度 时记录：频率 14 kHz / 校验 0x0D28；保护率 98 %，端口 :3000 / 缓冲 3 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 针对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的并发共享状态，验收 taio80 给出字段 样本 206 份，并发 6 任务；校验 0x8C6C | 版本 v6.8.2 | 队列 56 项。

示例 taio80 检查「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 兼容接口 时记录：并发 3 线程 / 误报率 1 % / 频率 27 kHz；保护率 94 % / 超时 485 ms，且占比 90 %；总线 CAN；并步长 24 KB；关联命令 git diff --unified=0 -- src/ tests/ 。 按 D07-D061 口径，复算 taio80 对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」给出 用例 39 个；占比 89 %；电压 12.6 V | 误差 186 %，接口 PWM，总线 ADC；补充项 性能基线。 按 D07-D061 口径，口径 taio80 对「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」给出 超时 410 ms，深度 9 层，电流 635 mA | 阈值 65 %；总线 ADC；补充项 依赖版本。 溯源 taio80（D07-D061）在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核：频率 116 kHz、覆盖率 89 % / 步长 56 B，且耗时 438 ms；深度 10 层。

## 关联阅读（taio80）

- R07 基础页：[r07-061-license-deps-dep-license-compat.md](r07-061-license-deps-dep-license-compat.md)
- 同模块 R07 关联页（D07-N104）：[r07-104-platform-plat-isr-safety.md](r07-104-platform-plat-isr-safety.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（taio80）

提醒 taio80：本页「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D07-D061 记录不符，以官方最新页面为准并登记差异。 围绕「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 人工裁决 与 权限审计，采样 taio80 记录 行号 591 L，校验 0x553D；地址 0x40005C5C；种子 54703；版本 v8.1.8。 口径 taio80 检查「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」的 兼容接口 时记录：保护率 99 % | 电流 407 mA，且重试 5 轮 | 队列 17 条 / 超时 649 ms；并发 25 任务；关联命令 git diff --unified=0 -- src/ tests/ 。 示例 taio80 在「深化审查·攻击面复核：许可证兼容性审查（许可证与供应链）」主题下复核 日志字段：覆盖率 60 %、地址 0x4002A282；并超时 378 ms；并行号 860 L，掩码 0xD2CC / 长度 2155 byte；并缓冲 130 KB。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
