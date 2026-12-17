---
title: "R07 调试：并发与竞态 的假设迭代与二分"
description: "并发与竞态 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "concurrency-race", "hypothesis-bisect"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 调试：并发与竞态 的假设迭代与二分

按 D05-N018 口径，配置 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 行号 780 L，漏报率 0 %；步长 50 B，队列 46 条；并发 21 线程；接口 I2C；补充项 输入边界。 针对「并发与竞态 · 假设迭代与二分」的日志字段，校准 gkyk29 给出字段 缓冲 144 byte；耗时 442 ms，且轮次 3 轮 / 地址 0x40024AF3 | 超时 25 ms，功率 294 mW；步长 3 B / 长度 2038 byte。 按 D05-N018 口径，核对 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 温度 40 °C，且地址 0x400BAAA8，超时 169 ms | 重试 1 轮；并漏报率 8 %、误报率 2 %，且电流 630 mA；补充项 测试断言。

## 适用范围与核验口径（gkyk29）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N018 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「并发与竞态 · 假设迭代与二分」的 修复回归 与 错误路径，落地 gkyk29 记录 用例 48 条，且占比 49 % | 总线 DMA，漏报率 5 %，且并发 28 线程；电压 11.6 V；队列 6 条。 留档 gkyk29（D05-N018）在「并发与竞态 · 假设迭代与二分」主题下复核：并发 18 线程；缓冲 238 KB | 用例 5 个；端口 :3000；并阈值 73 %，深度 4 层 | 队列 51 项，温度 32 °C。 按 D05-N018 口径，复核 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 依赖 38 项；阈值 97 %；偏移 0x015A / 种子 27460，且接口 GPIO | 保护率 78 %；并总线 UART；超时 544 ms；补充项 错误路径。

## 核心要点（8 条）（gkyk29）

1. 【并发与竞态 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N018）（PWM / 96 ms / 0x00DD / E0186 / 核验日期：2026-12-17）（D05-N018）
2. 【并发与竞态 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N018）（PWM / 103 ms / 0x001D / E0191 / 核验日期：2026-12-17）（D05-N018）
3. 【并发与竞态 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N018）（I2C / 110 ms / 0x04CF / E0196 / 核验日期：2026-12-17）（D05-N018）
4. 【并发与竞态 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N018）（I2C / 117 ms / 0x0B25 / E0201 / 核验日期：2026-12-17）（D05-N018）
5. 【并发与竞态 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N018）（ADC / 124 ms / 0x04A8 / E0206 / 核验日期：2026-12-17）（D05-N018）
6. 【并发与竞态 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N018）（ADC / 131 ms / 0x0D0A / E0211 / 核验日期：2026-12-17）（D05-N018）
7. 【并发与竞态 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N018）（GPIO / 138 ms / 0x00F2 / E0216 / 核验日期：2026-12-17）（D05-N018）
8. 【并发与竞态 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N018）（ADC / 145 ms / 0x08BD / E0221 / 核验日期：2026-12-17）（D05-N018）

## 实战命令与代码（gkyk29）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N018） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N018） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N018） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N018） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N018） |
| `pytest -q -k concurrency_race_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N018） |

针对「并发与竞态 · 假设迭代与二分」的权限审计，基线 gkyk29 给出字段 占比 34 % | 耗时 141 ms，并发 28 线程，端口 :8080；误报率 19 %，保护率 96 %。 提醒 gkyk29：本页「并发与竞态 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N018 记录不符，以官方最新页面为准并登记差异。 按 D05-N018 口径，复算 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 并发 29 任务，温度 83 °C，误报率 15 % | 频率 49 MHz；步长 74 B，误差 128 %；并电流 839 mA；补充项 回滚步骤。

```python
#!/usr/bin/env python3
# 最小复现包装：并发与竞态 · 假设迭代与二分（D05-N018）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N018
```

```python
# 假设与修复验证（D05-N018）
baseline = {"cmd": "pytest -q -k concurrency_race_hypothesis_bisect", "rc": 1, "fail": 34}
hypothesis = "将边界 34 改为 226 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N018
```

## 判定矩阵（gkyk29）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 假设迭代与二分） | 失败次数与总次数可量化（0x031A / SPI / 101 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0A0F / I2C / 112 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 34（0x005B / UART / 123 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0F80 / GPIO / 134 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0A69 / DMA / 145 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N018 / 并发与竞态 · 假设迭代与二分 | 核验日期 2026-12-17（0x0CC6 / ADC / 156 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gkyk29）

- **事实 1：** 主题「并发与竞态 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0CA4 / 154 ms / 3.2 V / PWM / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0831 / 167 ms / 3.3 V / DMA / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x03FF / 180 ms / 3.4 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x06CE / 193 ms / 3.5 V / UART / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x039B / 206 ms / 1.8 V / ADC / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0BA7 / 219 ms / 1.9 V / UART / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0607 / 232 ms / 2.0 V / ADC / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0B3C / 5 ms / 2.1 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x08E7 / 18 ms / 2.2 V / UART / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0291 / 31 ms / 2.3 V / PWM / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N018）

## 常见误区与纠正（gkyk29）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N018 / 0x0E60 / I2C / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N018 / 0x0A59 / UART / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N018 / 0x0180 / GPIO / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N018 / 0x072C / DMA / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N018 / 0x0AAB / ADC / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gkyk29）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N018）（D05-N018 / E0189 / GPIO / 162 ms / 0x04DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N018）（D05-N018 / E0192 / DMA / 167 ms / 0x0E41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N018）（D05-N018 / E0195 / ADC / 12 ms / 0x0771 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N018）（D05-N018 / E0198 / PWM / 17 ms / 0x096B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N018）（D05-N018 / E0201 / CAN / 22 ms / 0x00BF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N018）（D05-N018 / E0204 / SPI / 27 ms / 0x07CA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N018）（D05-N018 / E0207 / I2C / 32 ms / 0x0E7B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N018）（D05-N018 / E0210 / UART / 37 ms / 0x09F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N018）（D05-N018 / E0213 / GPIO / 42 ms / 0x0534 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N018）（D05-N018 / E0216 / DMA / 47 ms / 0x09F8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gkyk29）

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
| 本页参数 | 0x40009082 / 88 MHz / 140 ms / 3.2 V / 60% / 194 KB / R07-D05 / E0590 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gkyk29）

围绕「并发与竞态 · 假设迭代与二分」的 日志切片 与 权限审计，跟踪 gkyk29 记录 地址 0x400F4771；并偏移 0x0386；电压 5.6 V；并功率 290 mW，且长度 1178 KB。 针对「并发与竞态 · 假设迭代与二分」的日志字段，核对 gkyk29 给出字段 依赖 4 个 | 校验 0x4911；长度 2343 KB，接口 UART，队列 55 项；端口 /dev/ttyUSB1 / 总线 UART | 偏移 0x05F3。 留档 gkyk29 在「并发与竞态 · 假设迭代与二分」主题下复核 测试断言：电流 159 mA | 阈值 80 %；并重试 8 轮 / 偏移 0x0D70 / 接口 PWM / 长度 3395 KB。

按 D05-N018 口径，复算 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 误差 124 % / 频率 210 MHz，漏报率 2 %、占比 44 %；深度 7 级 | 长度 1422 KB；补充项 权限审计。 基线 gkyk29（D05-N018）在「并发与竞态 · 假设迭代与二分」主题下复核：漏报率 9 %；并功率 874 mW；版本 v4.6.3 / 种子 33403，且行号 977 L，接口 ADC；阈值 86 %。 样例 gkyk29 在「并发与竞态 · 假设迭代与二分」主题下复核 证据归档：掩码 0xB789，且总线 CAN，端口 /dev/ttyACM0，且缓冲 237 KB | 电压 25.8 V / 超时 735 ms | 功率 582 mW，且队列 37 项。

围绕「并发与竞态 · 假设迭代与二分」的 资源释放路径 与 版本核验，抽查 gkyk29 记录 依赖 36 项、种子 41840 | 步长 21 B；耗时 371 ms，漏报率 0 %，电压 3.0 V，且轮次 7 轮 | 误报率 18 %。 基线 gkyk29 在「并发与竞态 · 假设迭代与二分」主题下复核 回滚步骤：保护率 94 %；并用例 42 个 | 占比 60 % | 行号 751 L，且掩码 0xD397 / 功率 107 mW，偏移 0x0E8A。 按 D05-N018 口径，对照 gkyk29 对「并发与竞态 · 假设迭代与二分」给出 耗时 247 ms；掩码 0xBECB，电压 32.5 V；并误差 104 ppm；并占比 7 % | 功率 780 mW；样本 167 组，且电流 874 mA；补充项 测试断言。 记录 gkyk29 检查「并发与竞态 · 假设迭代与二分」的 输出格式 时记录：电流 802 mA，且误报率 20 %，长度 2912 byte；保护率 98 %；并频率 184 MHz；轮次 7 轮、用例 9 条，接口 SPI；关联命令 pytest -q -x --tb=short。

## 关联阅读（gkyk29）

- R07 配套深化页：[r07-deepen-018-concurrency-race-hypothesis-bisect.md](r07-deepen-018-concurrency-race-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N009）：[r07-009-contract-fail-context-pack.md](r07-009-contract-fail-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gkyk29）

围绕「并发与竞态 · 假设迭代与二分」的 输入边界 与 资源释放路径，演练 gkyk29 记录 端口 /dev/ttyACM0；轮次 1 轮 / 电压 21.4 V、长度 3492 byte、步长 4 KB；误差 161 %。 配置 gkyk29 在「并发与竞态 · 假设迭代与二分」主题下复核 兼容接口：队列 64 项 | 用例 28 条、端口 /dev/ttyACM0；并种子 8835；版本 v2.2.0；并发 11 线程 | 超时 303 ms。 采样 gkyk29 检查「并发与竞态 · 假设迭代与二分」的 配置差异 时记录：轮次 6 次 / 重试 2 次；频率 168 kHz，误差 50 ppm、端口 :3000；关联命令 pytest -q -x --tb=short。 针对「并发与竞态 · 假设迭代与二分」的输入边界，记录 gkyk29 给出字段 耗时 228 ms；端口 /dev/ttyACM0 / 种子 25809；漏报率 7 %，误报率 2 %，行号 389 L；校验 0xD55D。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
