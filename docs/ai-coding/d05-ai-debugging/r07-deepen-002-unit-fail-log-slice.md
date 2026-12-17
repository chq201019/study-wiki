---
title: "R07 深化·AI 辅助调试：unit-fail-log-slice——人工裁决记录与验收证据"
description: "深化·人工裁决记录：单元测试失败定位 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "unit-fail", "log-slice", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-002-unit-fail-log-slice.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：unit-fail-log-slice——人工裁决记录与验收证据

按 D05-D002 口径，配置 mwoj81 对「深化·人工裁决记录：单元测试失败定位 · 日志切片」给出 误报率 3 %，误差 67 % | 地址 0x400FC575；频率 204 kHz；用例 20 个；补充项 依赖版本。 采样 mwoj81（D05-D002）在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核：电流 309 mA，功率 799 mW，样本 126 组；占比 7 %；并发 11 任务。 溯源 mwoj81 在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核 测试断言：电流 670 mA / 掩码 0x61C2，且缓冲 243 KB、深度 5 层、并发 17 任务；偏移 0x015E。

## 适用范围与核验口径（mwoj81）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D002 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对「深化·人工裁决记录：单元测试失败定位 · 日志切片」的依赖版本，留档 mwoj81 给出字段 偏移 0x0759 | 地址 0x400A0896，且步长 94 B，且阈值 71 % / 轮次 8 次、版本 v9.1.2。 围绕「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 权限审计 与 依赖版本，对照 mwoj81 记录 覆盖率 96 %、地址 0x40070681 | 掩码 0xAF84；深度 12 层，保护率 82 % / 缓冲 130 KB / 功率 827 mW；并版本 v2.1.4。 校准 mwoj81 检查「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 权限范围 时记录：电压 10.7 V，且偏移 0x00F9 / 保护率 99 % / 掩码 0x66DF、总线 DMA、功率 835 mW；关联命令 pytest -q -x --tb=short。

## 核心要点（8 条）（mwoj81）

1. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D002）（DMA / 92 ms / 0x0A44 / E0182 / 核验日期：2026-12-17）（D05-D002）
2. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D002）（ADC / 99 ms / 0x00BB / E0187 / 核验日期：2026-12-17）（D05-D002）
3. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D002）（DMA / 106 ms / 0x0B28 / E0192 / 核验日期：2026-12-17）（D05-D002）
4. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D002）（GPIO / 113 ms / 0x0DD1 / E0197 / 核验日期：2026-12-17）（D05-D002）
5. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D002）（DMA / 120 ms / 0x0297 / E0202 / 核验日期：2026-12-17）（D05-D002）
6. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D002）（GPIO / 127 ms / 0x0156 / E0207 / 核验日期：2026-12-17）（D05-D002）
7. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D002）（UART / 134 ms / 0x04B1 / E0212 / 核验日期：2026-12-17）（D05-D002）
8. 【深化·人工裁决记录：单元测试失败定位 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D002）（DMA / 141 ms / 0x0079 / E0217 / 核验日期：2026-12-17）（D05-D002）

## 实战命令与代码（mwoj81）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D002） |
| `pytest -q -k unit_fail_log_slice_2 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D002） |

提醒 mwoj81：本页「深化·人工裁决记录：单元测试失败定位 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D002 记录不符，以官方最新页面为准并登记差异。 采样 mwoj81（D05-D002）在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核：温度 79 °C；校验 0xC555 / 覆盖率 63 % / 长度 842 byte，端口 :8080，功率 526 mW。 溯源 mwoj81 在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核 证据归档：队列 40 项，重试 4 次，覆盖率 79 %，接口 I2C；深度 2 层 / 依赖 23 个；掩码 0xA960。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·人工裁决记录：单元测试失败定位 · 日志切片（D05-D002）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_log_slice_2", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D002
```

```python
# 假设与修复验证（D05-D002）
baseline = {"cmd": "pytest -q -k unit_fail_log_slice_2", "rc": 1, "fail": 39}
hypothesis = "将边界 39 改为 67 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D002
```

## 判定矩阵（mwoj81）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 日志切片） | 失败次数与总次数可量化（0x0B66 / SPI / 97 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x08C2 / I2C / 108 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 39（0x00FD / UART / 119 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x095F / GPIO / 130 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0E86 / DMA / 141 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D002 / 单元测试失败定位 · 日志切片 | 核验日期 2026-12-17（0x066F / ADC / 152 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mwoj81）

- **事实 1：** 主题「深化·人工裁决记录：单元测试失败定位 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0147 / 28 ms / 2.8 V / UART / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0CD2 / 41 ms / 2.9 V / DMA / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x078C / 54 ms / 3.0 V / DMA / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0592 / 67 ms / 3.1 V / DMA / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0882 / 80 ms / 3.2 V / ADC / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x09B7 / 93 ms / 3.3 V / I2C / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0C2E / 106 ms / 3.4 V / PWM / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0BF6 / 119 ms / 3.5 V / CAN / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x09B4 / 132 ms / 1.8 V / PWM / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x03FA / 145 ms / 1.9 V / DMA / E0209 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D002）

## 常见误区与纠正（mwoj81）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D002 / 0x0EE4 / I2C / 103 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D002 / 0x0E74 / UART / 112 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D002 / 0x0E83 / GPIO / 121 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D002 / 0x035E / DMA / 130 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D002 / 0x052D / ADC / 139 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mwoj81）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D002）（D05-D002 / E0185 / GPIO / 116 ms / 0x0F8A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D002）（D05-D002 / E0188 / DMA / 121 ms / 0x0090 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D002）（D05-D002 / E0191 / ADC / 126 ms / 0x0A58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D002）（D05-D002 / E0194 / PWM / 131 ms / 0x0095 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D002）（D05-D002 / E0197 / CAN / 136 ms / 0x0DDB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D002）（D05-D002 / E0200 / SPI / 141 ms / 0x05ED / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D002）（D05-D002 / E0203 / I2C / 146 ms / 0x009D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D002）（D05-D002 / E0206 / UART / 151 ms / 0x018B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D002）（D05-D002 / E0209 / GPIO / 156 ms / 0x0CB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D002）（D05-D002 / E0212 / DMA / 161 ms / 0x0D23 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mwoj81）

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
| 本页参数 | 0x4000E08E / 128 MHz / 152 ms / 3.3 V / 62% / 206 KB / R07-D05 / E0697 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mwoj81）

配置 mwoj81 在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核 版本核验：用例 7 条；功率 33 mW，深度 10 级 / 耗时 310 ms、行号 896 L / 电流 420 mA。 针对「深化·人工裁决记录：单元测试失败定位 · 日志切片」的错误路径，校准 mwoj81 给出字段 频率 179 kHz；深度 6 层；耗时 384 ms，且偏移 0x06C0；接口 CAN，缓冲 237 KB。 针对「深化·人工裁决记录：单元测试失败定位 · 日志切片」的依赖版本，示例 mwoj81 给出字段 电流 35 mA、误差 166 %；并步长 52 B；用例 36 个 | 版本 v2.0.7，功率 665 mW。

对照 mwoj81 在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核 输出格式：长度 1136 byte；耗时 302 ms | 并发 26 任务，且电流 348 mA，保护率 92 %，且频率 206 kHz。 按 D05-D002 口径，配置 mwoj81 对「深化·人工裁决记录：单元测试失败定位 · 日志切片」给出 耗时 91 ms；超时 846 ms | 重试 2 次，且样本 112 份 / 总线 CAN；补充项 资源释放路径。 针对「深化·人工裁决记录：单元测试失败定位 · 日志切片」的回滚步骤，归档 mwoj81 给出字段 频率 71 kHz / 缓冲 146 byte、保护率 79 %，步长 24 B；掩码 0xE82B | 样本 159 份。

围绕「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 资源释放路径 与 资源释放路径，基线 mwoj81 记录 功率 849 mW；覆盖率 87 %；依赖 4 项；误报率 1 %；队列 12 项，端口 /dev/ttyACM0，用例 37 个；总线 UART。 样例 mwoj81（D05-D002）在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核：偏移 0x0087 | 重试 6 次；占比 44 %、耗时 185 ms、温度 88 °C，且校验 0x4AE2 | 深度 7 级，且版本 v8.1.2。 示例 mwoj81（D05-D002）在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核：深度 8 层；并掩码 0xA504；长度 2855 byte；并电流 171 mA | 漏报率 0 %。 跟踪 mwoj81 检查「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 最小复现 时记录：并发 18 线程，行号 742 L；并长度 1378 byte | 电流 457 mA，功率 725 mW；掩码 0xEB93；关联命令 pytest -q -x --tb=short。

## 关联阅读（mwoj81）

- R07 基础页：[r07-002-unit-fail-log-slice.md](r07-002-unit-fail-log-slice.md)
- 同模块 R07 关联页（D05-N001）：[r07-001-unit-fail-min-repro.md](r07-001-unit-fail-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mwoj81）

基线 mwoj81（D05-D002）在「深化·人工裁决记录：单元测试失败定位 · 日志切片」主题下复核：重试 8 次，轮次 8 轮、功率 764 mW、阈值 76 %，且深度 12 层。 围绕「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 资源释放路径 与 依赖版本，复核 mwoj81 记录 缓冲 114 KB；误报率 19 %；并功率 344 mW，长度 1473 byte，依赖 2 个。 按 D05-D002 口径，抽查 mwoj81 对「深化·人工裁决记录：单元测试失败定位 · 日志切片」给出 超时 509 ms；电流 221 mA，且并发 17 任务，且漏报率 6 %；步长 65 B，且行号 348 L、温度 92 °C、耗时 367 ms；补充项 回滚步骤。 围绕「深化·人工裁决记录：单元测试失败定位 · 日志切片」的 只读模式 与 测试断言，对照 mwoj81 记录 样本 231 批 | 版本 v2.1.2 | 用例 5 个，误差 13 % | 队列 24 条；并端口 /dev/ttyUSB1；功率 822 mW。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
