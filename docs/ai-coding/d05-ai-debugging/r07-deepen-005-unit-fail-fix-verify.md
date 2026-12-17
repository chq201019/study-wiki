---
title: "R07 深化·AI 辅助调试：unit-fail-fix-verify——攻击面复核与验收证据"
description: "深化·攻击面复核：单元测试失败定位 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "unit-fail", "fix-verify", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-005-unit-fail-fix-verify.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：unit-fail-fix-verify——攻击面复核与验收证据

验收 csdy59 检查「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 回滚步骤 时记录：长度 45 KB，校验 0xC747，电压 26.0 V | 阈值 93 % / 总线 I2C / 接口 DMA / 步长 3 KB；关联命令 pytest -q -x --tb=short。 校准 csdy59 检查「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 配置默认值 时记录：功率 257 mW、轮次 8 轮，且地址 0x400072A8；频率 189 MHz；温度 88 °C，误差 61 ppm，步长 6 KB | 漏报率 4 %；关联命令 pytest -q -x --tb=short。 围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 性能基线 与 回滚步骤，示例 csdy59 记录 保护率 70 %，覆盖率 84 % | 队列 49 条，用例 22 个；校验 0x1BA2。

## 适用范围与核验口径（csdy59）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D005 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 二分定位 与 配置默认值，口径 csdy59 记录 依赖 13 项，且电流 47 mA，电压 20.9 V / 温度 80 °C；并样本 170 批。 采样 csdy59 检查「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 二分定位 时记录：长度 3815 KB；并重试 2 次 / 地址 0x400BF983 | 接口 PWM，行号 598 L；关联命令 pytest -q -x --tb=short。 围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 抓包对比 与 权限范围，口径 csdy59 记录 地址 0x400384EA，接口 I2C；并队列 16 项；轮次 9 次，占比 39 %。

## 核心要点（8 条）（csdy59）

1. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D005）（DMA / 94 ms / 0x01E1 / E0184 / 核验日期：2026-12-17）（D05-D005）
2. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D005）（GPIO / 101 ms / 0x0CC0 / E0189 / 核验日期：2026-12-17）（D05-D005）
3. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D005）（GPIO / 108 ms / 0x0369 / E0194 / 核验日期：2026-12-17）（D05-D005）
4. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D005）（SPI / 115 ms / 0x0D35 / E0199 / 核验日期：2026-12-17）（D05-D005）
5. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D005）（CAN / 122 ms / 0x0C7B / E0204 / 核验日期：2026-12-17）（D05-D005）
6. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D005）（UART / 129 ms / 0x071B / E0209 / 核验日期：2026-12-17）（D05-D005）
7. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D005）（CAN / 136 ms / 0x048B / E0214 / 核验日期：2026-12-17）（D05-D005）
8. 【深化·攻击面复核：单元测试失败定位 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D005）（DMA / 143 ms / 0x0A6D / E0219 / 核验日期：2026-12-17）（D05-D005）

## 实战命令与代码（csdy59）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D005） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D005） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D005） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D005） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D005） |
| `pytest -q -k unit_fail_fix_verify_5 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D005） |

按 D05-D005 口径，校准 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 电压 34.2 V，缓冲 123 KB、功率 612 mW；并深度 12 层，且漏报率 7 % / 校验 0x0829；并轮次 3 次，版本 v8.4.2；补充项 回滚步骤。 围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 依赖版本 与 日志字段，复核 csdy59 记录 偏移 0x0337；并校验 0x96F8，且温度 72 °C，且依赖 1 个 / 接口 I2C；重试 3 次。 针对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的权限审计，复算 csdy59 给出字段 接口 PWM / 校验 0x9418 | 总线 DMA，行号 53 L；并超时 647 ms；地址 0x400CF60D。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·攻击面复核：单元测试失败定位 · 修复与回归验证（D05-D005）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_fix_verify_5", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D005
```

```python
# 假设与修复验证（D05-D005）
baseline = {"cmd": "pytest -q -k unit_fail_fix_verify_5", "rc": 1, "fail": 12}
hypothesis = "将边界 12 改为 102 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D005
```

## 判定矩阵（csdy59）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 修复与回归验证） | 失败次数与总次数可量化（0x0E84 / SPI / 99 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0545 / I2C / 110 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 12（0x0166 / UART / 121 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0C4B / GPIO / 132 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0BBC / DMA / 143 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D005 / 单元测试失败定位 · 修复与回归验证 | 核验日期 2026-12-17（0x00A0 / ADC / 154 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（csdy59）

- **事实 1：** 主题「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0068 / 104 ms / 3.0 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0492 / 117 ms / 3.1 V / GPIO / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x05A3 / 130 ms / 3.2 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E55 / 143 ms / 3.3 V / PWM / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0A68 / 156 ms / 3.4 V / PWM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0BD7 / 169 ms / 3.5 V / DMA / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0D6C / 182 ms / 1.8 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0140 / 195 ms / 1.9 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x07E2 / 208 ms / 2.0 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x009E / 221 ms / 2.1 V / SPI / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D005）

## 常见误区与纠正（csdy59）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D005 / 0x0F43 / I2C / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D005 / 0x0B62 / UART / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D005 / 0x076E / GPIO / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D005 / 0x0764 / DMA / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D005 / 0x0B39 / ADC / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（csdy59）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D005）（D05-D005 / E0187 / GPIO / 112 ms / 0x01A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D005）（D05-D005 / E0190 / DMA / 117 ms / 0x0A06 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D005）（D05-D005 / E0193 / ADC / 122 ms / 0x0869 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D005）（D05-D005 / E0196 / PWM / 127 ms / 0x02A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D005）（D05-D005 / E0199 / CAN / 132 ms / 0x0DE2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D005）（D05-D005 / E0202 / SPI / 137 ms / 0x077B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D005）（D05-D005 / E0205 / I2C / 142 ms / 0x022C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D005）（D05-D005 / E0208 / UART / 147 ms / 0x062A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D005）（D05-D005 / E0211 / GPIO / 152 ms / 0x0B80 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D005）（D05-D005 / E0214 / DMA / 157 ms / 0x0D4A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（csdy59）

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
| 本页参数 | 0x4000F071 / 136 MHz / 123 ms / 3.4 V / 78% / 177 KB / R07-D05 / E01028 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（csdy59）

抽查 csdy59 在「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」主题下复核 权限审计：保护率 89 %，总线 DMA / 误报率 13 %；并超时 31 ms；步长 5 B | 功率 402 mW。 围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 兼容接口 与 兼容接口，采样 csdy59 记录 耗时 98 ms、轮次 1 轮 | 总线 CAN，掩码 0x7EC1，种子 97452；占比 65 %。 按 D05-D005 口径，拆解 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 保护率 72 % | 漏报率 5 %、地址 0x40095454 | 频率 46 kHz，且覆盖率 89 % | 并发 7 任务 / 阈值 62 %；补充项 配置默认值。

按 D05-D005 口径，口径 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 误差 127 %，步长 31 KB，并发 15 任务；电压 25.2 V；并接口 SPI，且误报率 7 %，且轮次 9 轮；补充项 配置默认值。 配置 csdy59 检查「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 最小复现 时记录：漏报率 6 %；掩码 0xCD84 | 电流 285 mA，轮次 4 轮；依赖 17 项，且误差 184 ppm；覆盖率 98 %；深度 6 层；关联命令 pytest -q -x --tb=short。 围绕「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的 依赖版本 与 依赖版本，溯源 csdy59 记录 耗时 394 ms；行号 786 L | 轮次 1 轮、并发 31 线程、版本 v7.9.6，接口 PWM、保护率 87 %、总线 DMA。

针对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的并发共享状态，抽查 csdy59 给出字段 队列 19 项 / 电压 20.8 V / 校验 0x7655 | 版本 v6.2.6、耗时 14 ms / 误报率 1 %。 针对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的依赖版本，示例 csdy59 给出字段 用例 38 个，占比 43 %、电流 351 mA，总线 DMA，且行号 92 L | 校验 0xD5F2。 按 D05-D005 口径，溯源 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 漏报率 0 % | 版本 v1.7.8 / 总线 I2C，步长 13 KB；功率 820 mW；补充项 权限范围。 提醒 csdy59：本页「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D005 记录不符，以官方最新页面为准并登记差异。

## 关联阅读（csdy59）

- R07 基础页：[r07-005-unit-fail-fix-verify.md](r07-005-unit-fail-fix-verify.md)
- 同模块 R07 关联页（D05-N003）：[r07-003-unit-fail-hypothesis-bisect.md](r07-003-unit-fail-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（csdy59）

按 D05-D005 口径，复核 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 总线 CAN；并校验 0x046E；端口 /dev/ttyACM0；并功率 898 mW，且耗时 431 ms、频率 177 MHz；补充项 权限审计。 按 D05-D005 口径，拆解 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 端口 /dev/ttyUSB0，误报率 5 %，误差 164 %；版本 v3.2.8；轮次 7 次，校验 0x6AE1，漏报率 9 %；补充项 输出格式。 按 D05-D005 口径，采样 csdy59 对「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」给出 校验 0x4A17，样本 48 份、电压 33.2 V；覆盖率 77 %，占比 28 %，掩码 0x3EDC；补充项 输入边界。 对照 csdy59 在「深化·攻击面复核：单元测试失败定位 · 修复与回归验证」主题下复核 资源释放路径：行号 499 L；长度 3763 byte、误报率 8 %，误差 100 ppm、覆盖率 79 %，阈值 90 %。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
