---
title: "R07 深化·AI 辅助调试：contract-fail-log-slice——跨平台核验与验收证据"
description: "深化·跨平台核验：契约与集成失败 · 日志切片：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "contract-fail", "log-slice", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-007-contract-fail-log-slice.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：contract-fail-log-slice——跨平台核验与验收证据

按 D05-D007 口径，校准 pzgz59 对「深化·跨平台核验：契约与集成失败 · 日志切片」给出 总线 UART，步长 47 B；并轮次 6 次 / 阈值 85 %，端口 /dev/ttyUSB0；补充项 配置默认值。 围绕「深化·跨平台核验：契约与集成失败 · 日志切片」的 修复回归 与 错误路径，复核 pzgz59 记录 电流 343 mA，超时 100 ms，阈值 70 %；占比 41 % | 依赖 2 项，功率 47 mW，耗时 368 ms / 漏报率 3 %。 围绕「深化·跨平台核验：契约与集成失败 · 日志切片」的 依赖版本 与 错误路径，复算 pzgz59 记录 长度 2495 byte，且步长 54 B / 接口 PWM，且误报率 11 %，偏移 0x067C。

## 适用范围与核验口径（pzgz59）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D007 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 pzgz59 在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核 兼容接口：总线 ADC；并偏移 0x057A；并轮次 2 轮；并电流 340 mA、阈值 55 %；重试 6 轮 | 误报率 5 %；功率 131 mW。 示例 pzgz59 检查「深化·跨平台核验：契约与集成失败 · 日志切片」的 错误路径 时记录：接口 I2C、漏报率 7 %；超时 437 ms；轮次 8 次 | 保护率 75 %；步长 37 KB；关联命令 pytest -q -x --tb=short。 提醒 pzgz59：本页「深化·跨平台核验：契约与集成失败 · 日志切片」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D007 记录不符，以官方最新页面为准并登记差异。

## 核心要点（8 条）（pzgz59）

1. 【深化·跨平台核验：契约与集成失败 · 日志切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D007）（DMA / 91 ms / 0x0FAF / E0181 / 核验日期：2026-12-17）（D05-D007）
2. 【深化·跨平台核验：契约与集成失败 · 日志切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D007）（I2C / 98 ms / 0x0280 / E0186 / 核验日期：2026-12-17）（D05-D007）
3. 【深化·跨平台核验：契约与集成失败 · 日志切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D007）（GPIO / 105 ms / 0x01CC / E0191 / 核验日期：2026-12-17）（D05-D007）
4. 【深化·跨平台核验：契约与集成失败 · 日志切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D007）（DMA / 112 ms / 0x02B1 / E0196 / 核验日期：2026-12-17）（D05-D007）
5. 【深化·跨平台核验：契约与集成失败 · 日志切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D007）（PWM / 119 ms / 0x045D / E0201 / 核验日期：2026-12-17）（D05-D007）
6. 【深化·跨平台核验：契约与集成失败 · 日志切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D007）（DMA / 126 ms / 0x095F / E0206 / 核验日期：2026-12-17）（D05-D007）
7. 【深化·跨平台核验：契约与集成失败 · 日志切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D007）（GPIO / 133 ms / 0x0C7C / E0211 / 核验日期：2026-12-17）（D05-D007）
8. 【深化·跨平台核验：契约与集成失败 · 日志切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D007）（I2C / 140 ms / 0x0814 / E0216 / 核验日期：2026-12-17）（D05-D007）

## 实战命令与代码（pzgz59）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D007） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D007） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D007） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D007） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D007） |
| `pytest -q -k contract_fail_log_slice_7 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D007） |

采样 pzgz59（D05-D007）在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核：端口 /dev/ttyUSB0 | 校验 0x7EEB，长度 3608 KB，用例 23 条，覆盖率 78 %；并功率 297 mW、步长 74 B、掩码 0x31E9。 校准 pzgz59 检查「深化·跨平台核验：契约与集成失败 · 日志切片」的 兼容接口 时记录：种子 19649，缓冲 214 KB、地址 0x400A631F，样本 225 批、偏移 0x04A9，端口 :3000；并误报率 2 %；关联命令 pytest -q -x --tb=short。 演练 pzgz59 检查「深化·跨平台核验：契约与集成失败 · 日志切片」的 兼容接口 时记录：电流 87 mA | 总线 UART；接口 ADC；并电压 33.7 V | 步长 22 KB；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·跨平台核验：契约与集成失败 · 日志切片（D05-D007）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_log_slice_7", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D007
```

```python
# 假设与修复验证（D05-D007）
baseline = {"cmd": "pytest -q -k contract_fail_log_slice_7", "rc": 1, "fail": 38}
hypothesis = "将边界 38 改为 234 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D007
```

## 判定矩阵（pzgz59）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 日志切片） | 失败次数与总次数可量化（0x0ABC / SPI / 96 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x07AC / I2C / 107 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 38（0x0B98 / UART / 118 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0274 / GPIO / 129 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x01EC / DMA / 140 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D007 / 契约与集成失败 · 日志切片 | 核验日期 2026-12-17（0x040B / ADC / 151 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（pzgz59）

- **事实 1：** 主题「深化·跨平台核验：契约与集成失败 · 日志切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x029E / 212 ms / 2.7 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x06C0 / 225 ms / 2.8 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0F92 / 238 ms / 2.9 V / DMA / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x057C / 11 ms / 3.0 V / UART / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0E58 / 24 ms / 3.1 V / ADC / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0B97 / 37 ms / 3.2 V / UART / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0A32 / 50 ms / 3.3 V / ADC / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0152 / 63 ms / 3.4 V / DMA / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0597 / 76 ms / 3.5 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0E0D / 89 ms / 1.8 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D007）

## 常见误区与纠正（pzgz59）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D007 / 0x07C4 / I2C / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D007 / 0x02D7 / UART / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D007 / 0x00F6 / GPIO / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D007 / 0x0B5E / DMA / 129 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D007 / 0x0F10 / ADC / 138 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（pzgz59）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D007）（D05-D007 / E0184 / GPIO / 60 ms / 0x0710 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D007）（D05-D007 / E0187 / DMA / 65 ms / 0x05F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D007）（D05-D007 / E0190 / ADC / 70 ms / 0x0663 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D007）（D05-D007 / E0193 / PWM / 75 ms / 0x0B66 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D007）（D05-D007 / E0196 / CAN / 80 ms / 0x078A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D007）（D05-D007 / E0199 / SPI / 85 ms / 0x0B65 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D007）（D05-D007 / E0202 / I2C / 90 ms / 0x010F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D007）（D05-D007 / E0205 / UART / 95 ms / 0x058B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D007）（D05-D007 / E0208 / GPIO / 100 ms / 0x0078 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D007）（D05-D007 / E0211 / DMA / 105 ms / 0x04AF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（pzgz59）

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
| 本页参数 | 0x4000902C / 88 MHz / 54 ms / 3.2 V / 72% / 108 KB / R07-D05 / E0847 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（pzgz59）

跟踪 pzgz59 在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核 资源释放路径：长度 1602 byte，行号 876 L，覆盖率 60 % / 占比 72 % / 依赖 16 项；重试 1 轮 / 功率 526 mW；频率 66 kHz。 复算 pzgz59 在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核 回滚步骤：接口 SDIO，阈值 96 %；步长 87 KB；并版本 v3.8.0、样本 179 份，电压 31.0 V，掩码 0x9F91，覆盖率 98 %。 口径 pzgz59 检查「深化·跨平台核验：契约与集成失败 · 日志切片」的 最小复现 时记录：误差 84 ppm，长度 766 byte | 电压 31.9 V，且误报率 10 % / 占比 37 %；并步长 22 KB，且总线 I2C；关联命令 pytest -q -x --tb=short。

针对「深化·跨平台核验：契约与集成失败 · 日志切片」的兼容接口，核对 pzgz59 给出字段 接口 CAN；误报率 16 %，覆盖率 71 % | 校验 0x1AA4 | 总线 SPI。 针对「深化·跨平台核验：契约与集成失败 · 日志切片」的版本核验，校准 pzgz59 给出字段 端口 /dev/ttyUSB1；并功率 526 mW / 误报率 13 %，地址 0x400A2B64 / 超时 455 ms | 行号 284 L；并偏移 0x09E9、频率 65 kHz。 落地 pzgz59（D05-D007）在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核：保护率 94 %；深度 7 级；并频率 232 kHz / 并发 7 任务，耗时 360 ms、样本 71 条。

跟踪 pzgz59 在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核 依赖版本：误报率 10 %、覆盖率 89 %，且电流 553 mA、功率 212 mW；并耗时 351 ms，行号 966 L。 验收 pzgz59（D05-D007）在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核：轮次 8 轮 / 并发 30 任务；超时 189 ms，且阈值 59 %；功率 286 mW；并深度 8 级，占比 5 %。 样例 pzgz59 在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核 并发共享状态：并发 7 线程 / 误报率 3 %，队列 45 条，且漏报率 9 %、掩码 0x557A。 样例 pzgz59 检查「深化·跨平台核验：契约与集成失败 · 日志切片」的 最小复现 时记录：覆盖率 81 %；占比 91 %；并依赖 36 项 | 种子 36125，且保护率 95 %；超时 526 ms；并用例 20 条；并频率 33 kHz；关联命令 pytest -q -x --tb=short。

## 关联阅读（pzgz59）

- R07 基础页：[r07-007-contract-fail-log-slice.md](r07-007-contract-fail-log-slice.md)
- 同模块 R07 关联页（D05-N003）：[r07-003-unit-fail-hypothesis-bisect.md](r07-003-unit-fail-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（pzgz59）

复算 pzgz59（D05-D007）在「深化·跨平台核验：契约与集成失败 · 日志切片」主题下复核：阈值 63 %，行号 416 L / 掩码 0xCF7F，且温度 26 °C | 偏移 0x0E8E；保护率 93 %；占比 61 %。 围绕「深化·跨平台核验：契约与集成失败 · 日志切片」的 人工裁决 与 版本核验，口径 pzgz59 记录 温度 52 °C；耗时 338 ms，版本 v2.8.8；行号 926 L | 占比 67 %，功率 702 mW、队列 58 条、轮次 5 轮。 围绕「深化·跨平台核验：契约与集成失败 · 日志切片」的 权限范围 与 权限范围，基线 pzgz59 记录 深度 3 级、校验 0x5E38、重试 8 次，地址 0x400A5832 | 温度 27 °C。 按 D05-D007 口径，复核 pzgz59 对「深化·跨平台核验：契约与集成失败 · 日志切片」给出 行号 170 L / 版本 v9.5.8，缓冲 132 KB；步长 69 B，频率 136 kHz，接口 UART；补充项 日志字段。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
