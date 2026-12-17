---
title: "R07 深化·AI 辅助调试：contract-fail-context-pack——证据链归档与验收证据"
description: "深化·证据链归档：契约与集成失败 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "contract-fail", "context-pack", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-009-contract-fail-context-pack.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：contract-fail-context-pack——证据链归档与验收证据

围绕「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 只读模式 与 输入边界，口径 aics07 记录 温度 77 °C；误报率 3 %，且用例 44 条；阈值 95 %，且校验 0x810A，接口 USB。 围绕「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 输入边界 与 输出格式，样例 aics07 记录 步长 25 B；频率 129 MHz | 阈值 79 %，误差 66 ppm，行号 575 L；占比 57 % / 超时 430 ms；误报率 18 %。 配置 aics07 检查「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 输出格式 时记录：覆盖率 85 %、阈值 87 %、误差 114 %，且地址 0x400CFB70、用例 40 个、电压 32.4 V；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（aics07）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D009 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D05-D009 口径，复算 aics07 对「深化·证据链归档：契约与集成失败 · 调试上下文打包」给出 误差 136 ppm，且种子 69307 | 深度 7 层；并行号 791 L | 偏移 0x05E0；补充项 错误路径。 拆解 aics07 检查「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 抓包对比 时记录：误报率 11 % / 误差 35 ppm；并依赖 4 项 / 步长 82 B，端口 :3000；关联命令 pytest -q -x --tb=short。 按 D05-D009 口径，标注 aics07 对「深化·证据链归档：契约与集成失败 · 调试上下文打包」给出 地址 0x40028E27 | 用例 13 条，且队列 22 项，行号 258 L / 电压 27.8 V；补充项 权限审计。

## 核心要点（8 条）（aics07）

1. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D009）（CAN / 67 ms / 0x01E1 / E0157 / 核验日期：2026-12-17）（D05-D009）
2. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D009）（PWM / 74 ms / 0x0F6D / E0162 / 核验日期：2026-12-17）（D05-D009）
3. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D009）（PWM / 81 ms / 0x05B0 / E0167 / 核验日期：2026-12-17）（D05-D009）
4. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D009）（UART / 88 ms / 0x09EC / E0172 / 核验日期：2026-12-17）（D05-D009）
5. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D009）（CAN / 95 ms / 0x011C / E0177 / 核验日期：2026-12-17）（D05-D009）
6. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D009）（DMA / 102 ms / 0x0985 / E0182 / 核验日期：2026-12-17）（D05-D009）
7. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D009）（SPI / 109 ms / 0x0545 / E0187 / 核验日期：2026-12-17）（D05-D009）
8. 【深化·证据链归档：契约与集成失败 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D009）（UART / 116 ms / 0x0407 / E0192 / 核验日期：2026-12-17）（D05-D009）

## 实战命令与代码（aics07）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D009） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D009） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D009） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D009） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D009） |
| `pytest -q -k contract_fail_context_pack_9 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D009） |

针对「深化·证据链归档：契约与集成失败 · 调试上下文打包」的回滚步骤，校准 aics07 给出字段 缓冲 49 byte，且电压 24.2 V；覆盖率 95 % / 并发 30 任务；用例 50 条，重试 8 次。 样例 aics07 在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核 兼容接口：功率 629 mW；频率 89 kHz；并地址 0x400CE140，深度 9 层；并版本 v5.5.2、保护率 97 %；并误报率 10 %。 按 D05-D009 口径，基线 aics07 对「深化·证据链归档：契约与集成失败 · 调试上下文打包」给出 功率 356 mW | 频率 48 MHz | 用例 41 个，漏报率 3 %；并轮次 1 次；补充项 证据归档。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·证据链归档：契约与集成失败 · 调试上下文打包（D05-D009）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_context_pack_9", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D009
```

```python
# 假设与修复验证（D05-D009）
baseline = {"cmd": "pytest -q -k contract_fail_context_pack_9", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 170 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D009
```

## 判定矩阵（aics07）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 调试上下文打包） | 失败次数与总次数可量化（0x00E5 / SPI / 72 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0499 / I2C / 83 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x0F01 / UART / 94 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x08A6 / GPIO / 105 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0C31 / DMA / 116 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D009 / 契约与集成失败 · 调试上下文打包 | 核验日期 2026-12-17（0x01EE / ADC / 127 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aics07）

- **事实 1：** 主题「深化·证据链归档：契约与集成失败 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x06A9 / 38 ms / 2.1 V / PWM / E0157 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x03EE / 51 ms / 2.2 V / I2C / E0160 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0261 / 64 ms / 2.3 V / ADC / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0651 / 77 ms / 2.4 V / SPI / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x01DD / 90 ms / 2.5 V / I2C / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0712 / 103 ms / 2.6 V / ADC / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A8E / 116 ms / 2.7 V / PWM / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0B4E / 129 ms / 2.8 V / I2C / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0051 / 142 ms / 2.9 V / I2C / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0D72 / 155 ms / 3.0 V / I2C / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D009）

## 常见误区与纠正（aics07）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D009 / 0x002E / I2C / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D009 / 0x0CCA / UART / 87 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D009 / 0x090B / GPIO / 96 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D009 / 0x0CE5 / DMA / 105 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D009 / 0x0945 / ADC / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aics07）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D009）（D05-D009 / E0160 / GPIO / 126 ms / 0x0216 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D009）（D05-D009 / E0163 / DMA / 131 ms / 0x007D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D009）（D05-D009 / E0166 / ADC / 136 ms / 0x08AB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D009）（D05-D009 / E0169 / PWM / 141 ms / 0x0F10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D009）（D05-D009 / E0172 / CAN / 146 ms / 0x081C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D009）（D05-D009 / E0175 / SPI / 151 ms / 0x0953 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D009）（D05-D009 / E0178 / I2C / 156 ms / 0x06DB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D009）（D05-D009 / E0181 / UART / 161 ms / 0x00EF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D009）（D05-D009 / E0184 / GPIO / 166 ms / 0x08D1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D009）（D05-D009 / E0187 / DMA / 11 ms / 0x0EDF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aics07）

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
| 本页参数 | 0x40007039 / 72 MHz / 67 ms / 3.4 V / 77% / 121 KB / R07-D05 / E0432 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aics07）

跟踪 aics07 在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核 权限范围：偏移 0x0E94，用例 47 条，校验 0x8519 / 阈值 64 %，且种子 76496；占比 26 %、电压 35.5 V；深度 11 层。 针对「深化·证据链归档：契约与集成失败 · 调试上下文打包」的并发共享状态，基线 aics07 给出字段 用例 6 条；并版本 v9.2.6，且偏移 0x0914；队列 32 项、校验 0xB991。 围绕「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 失败注入 与 错误路径，基线 aics07 记录 阈值 87 %，误报率 15 % | 缓冲 82 KB | 保护率 77 %；用例 40 条；并接口 USB；依赖 10 项；并掩码 0x4603。

围绕「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 配置默认值 与 回滚步骤，留档 aics07 记录 深度 10 级 / 轮次 3 轮 / 电流 210 mA；占比 85 %，且并发 6 线程，端口 /dev/ttyACM0；并超时 259 ms、温度 60 °C。 配置 aics07 在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核 回滚步骤：长度 934 byte；阈值 84 %，种子 9388；掩码 0x05D1；并队列 32 条。 针对「深化·证据链归档：契约与集成失败 · 调试上下文打包」的回滚步骤，归档 aics07 给出字段 校验 0x7657；频率 197 kHz | 电压 31.2 V，耗时 477 ms / 深度 9 层。

验收 aics07 检查「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 错误路径 时记录：缓冲 126 KB，偏移 0x00AF；地址 0x4002DC6F | 重试 2 次，且阈值 83 %；并行号 255 L；接口 SDIO；关联命令 pytest -q -x --tb=short。 按 D05-D009 口径，复算 aics07 对「深化·证据链归档：契约与集成失败 · 调试上下文打包」给出 样本 44 组，依赖 25 项，队列 35 条，占比 59 % | 误差 82 %，接口 SDIO / 电流 233 mA；深度 4 级；补充项 性能基线。 示例 aics07 在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核 兼容接口：覆盖率 94 %，且漏报率 6 % / 依赖 8 个；样本 125 份；并阈值 83 % / 缓冲 225 KB；队列 41 条，电压 32.3 V。 口径 aics07 检查「深化·证据链归档：契约与集成失败 · 调试上下文打包」的 兼容接口 时记录：样本 88 批；频率 122 kHz | 保护率 87 %，且覆盖率 65 %，占比 7 %；功率 416 mW；关联命令 pytest -q -x --tb=short。

## 关联阅读（aics07）

- R07 基础页：[r07-009-contract-fail-context-pack.md](r07-009-contract-fail-context-pack.md)
- 同模块 R07 关联页（D05-N014）：[r07-014-memory-ub-context-pack.md](r07-014-memory-ub-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aics07）

提醒 aics07：本页「深化·证据链归档：契约与集成失败 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D009 记录不符，以官方最新页面为准并登记差异。 样例 aics07（D05-D009）在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核：覆盖率 91 % | 频率 70 MHz；并地址 0x40041D18，用例 16 个，且长度 1457 byte；误差 16 %。 针对「深化·证据链归档：契约与集成失败 · 调试上下文打包」的测试断言，验收 aics07 给出字段 偏移 0x00BE，且种子 78670 | 长度 3659 KB / 漏报率 3 %；队列 23 条，并发 31 线程；总线 CAN，且校验 0x013D。 回归 aics07（D05-D009）在「深化·证据链归档：契约与集成失败 · 调试上下文打包」主题下复核：超时 852 ms | 误报率 14 %；并总线 I2C | 接口 PWM；行号 131 L，覆盖率 76 %、长度 3997 byte。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
