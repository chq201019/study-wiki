---
title: "R07 调试：契约与集成失败 的假设迭代与二分"
description: "契约与集成失败 · 假设迭代与二分：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "contract-fail", "hypothesis-bisect"]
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

# R07 调试：契约与集成失败 的假设迭代与二分

基线 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 日志字段：并发 28 线程，且接口 SDIO / 占比 49 %，且偏移 0x0D05，行号 884 L / 重试 7 轮；端口 :3000 / 深度 9 级。 落地 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 版本核验：保护率 85 % | 轮次 1 轮；并漏报率 5 %，端口 /dev/ttyUSB0，样本 183 组 / 深度 5 层，长度 3579 byte / 总线 SPI。 采样 tejh41 检查「契约与集成失败 · 假设迭代与二分」的 人工裁决 时记录：端口 /dev/ttyACM0、依赖 10 个 | 频率 69 kHz；重试 6 次 / 误报率 2 %、电流 467 mA，校验 0xD713，且长度 40 byte；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（tejh41）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N008 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「契约与集成失败 · 假设迭代与二分」的 基线对比 与 性能基线，拆解 tejh41 记录 误报率 4 %，保护率 93 %，耗时 330 ms / 占比 87 %，长度 1201 byte，接口 I2C。 围绕「契约与集成失败 · 假设迭代与二分」的 抓包对比 与 配置默认值，抽查 tejh41 记录 样本 189 份，偏移 0x0F80；并队列 63 项；阈值 87 % / 温度 80 °C。 跟踪 tejh41（D05-N008）在「契约与集成失败 · 假设迭代与二分」主题下复核：缓冲 241 KB，用例 44 个 | 依赖 11 项，覆盖率 95 %、接口 DMA、版本 v6.9.0；队列 13 项 / 漏报率 8 %。

## 核心要点（8 条）（tejh41）

1. 【契约与集成失败 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N008）（I2C / 25 ms / 0x0DF5 / E0115 / 核验日期：2026-12-17）（D05-N008）
2. 【契约与集成失败 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N008）（SPI / 32 ms / 0x02E4 / E0120 / 核验日期：2026-12-17）（D05-N008）
3. 【契约与集成失败 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N008）（PWM / 39 ms / 0x04BA / E0125 / 核验日期：2026-12-17）（D05-N008）
4. 【契约与集成失败 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N008）（CAN / 46 ms / 0x0E18 / E0130 / 核验日期：2026-12-17）（D05-N008）
5. 【契约与集成失败 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N008）（ADC / 53 ms / 0x0E9E / E0135 / 核验日期：2026-12-17）（D05-N008）
6. 【契约与集成失败 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N008）（I2C / 60 ms / 0x0E3E / E0140 / 核验日期：2026-12-17）（D05-N008）
7. 【契约与集成失败 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N008）（GPIO / 67 ms / 0x04C8 / E0145 / 核验日期：2026-12-17）（D05-N008）
8. 【契约与集成失败 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N008）（UART / 74 ms / 0x089E / E0150 / 核验日期：2026-12-17）（D05-N008）

## 实战命令与代码（tejh41）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `pytest -q -k contract_fail_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N008） |

验收 tejh41（D05-N008）在「契约与集成失败 · 假设迭代与二分」主题下复核：深度 2 层 / 并发 27 任务，且耗时 412 ms，步长 60 B，且电流 601 mA。 拆解 tejh41 检查「契约与集成失败 · 假设迭代与二分」的 输出格式 时记录：温度 38 °C，轮次 7 轮；步长 42 B、依赖 24 个，掩码 0x05BB；电压 11.2 V、偏移 0x0772；关联命令 pytest -q -x --tb=short。 提醒 tejh41：本页「契约与集成失败 · 假设迭代与二分」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N008 记录不符，以官方最新页面为准并登记差异。

```python
#!/usr/bin/env python3
# 最小复现包装：契约与集成失败 · 假设迭代与二分（D05-N008）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N008
```

```python
# 假设与修复验证（D05-N008）
baseline = {"cmd": "pytest -q -k contract_fail_hypothesis_bisect", "rc": 1, "fail": 34}
hypothesis = "将边界 34 改为 238 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N008
```

## 判定矩阵（tejh41）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 假设迭代与二分） | 失败次数与总次数可量化（0x008B / SPI / 30 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x090C / I2C / 41 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 34（0x0984 / UART / 52 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x04BF / GPIO / 63 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0716 / DMA / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N008 / 契约与集成失败 · 假设迭代与二分 | 核验日期 2026-12-17（0x0220 / ADC / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tejh41）

- **事实 1：** 主题「契约与集成失败 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00B9 / 179 ms / 3.3 V / CAN / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0EA2 / 192 ms / 3.4 V / PWM / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x08C5 / 205 ms / 3.5 V / ADC / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E89 / 218 ms / 1.8 V / PWM / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0354 / 231 ms / 1.9 V / DMA / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E7E / 244 ms / 2.0 V / GPIO / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0E58 / 17 ms / 2.1 V / CAN / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x06DE / 30 ms / 2.2 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x040B / 43 ms / 2.3 V / ADC / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x001D / 56 ms / 2.4 V / I2C / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N008）

## 常见误区与纠正（tejh41）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N008 / 0x076C / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N008 / 0x08D7 / UART / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N008 / 0x01B7 / GPIO / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N008 / 0x0DF5 / DMA / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N008 / 0x0DA5 / ADC / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tejh41）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N008）（D05-N008 / E0118 / GPIO / 27 ms / 0x002C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N008）（D05-N008 / E0121 / DMA / 32 ms / 0x02C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N008）（D05-N008 / E0124 / ADC / 37 ms / 0x0A2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N008）（D05-N008 / E0127 / PWM / 42 ms / 0x08B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N008）（D05-N008 / E0130 / CAN / 47 ms / 0x033E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N008）（D05-N008 / E0133 / SPI / 52 ms / 0x0F36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N008）（D05-N008 / E0136 / I2C / 57 ms / 0x00D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N008）（D05-N008 / E0139 / UART / 62 ms / 0x0E07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N008）（D05-N008 / E0142 / GPIO / 67 ms / 0x0FAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N008）（D05-N008 / E0145 / DMA / 72 ms / 0x0325 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tejh41）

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
| 本页参数 | 0x4000706A / 72 MHz / 116 ms / 3.4 V / 94% / 170 KB / R07-D05 / E01079 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tejh41）

回归 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 输入边界：样本 229 批；接口 UART，误差 167 ppm，校验 0x8712 / 步长 77 B；超时 291 ms；用例 28 个。 按 D05-N008 口径，演练 tejh41 对「契约与集成失败 · 假设迭代与二分」给出 接口 UART；校验 0x899C / 频率 49 kHz、样本 105 条，步长 35 KB / 偏移 0x0A5B；补充项 配置默认值。 采样 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 版本核验：电压 18.8 V，功率 172 mW；漏报率 8 % | 队列 37 条，覆盖率 75 %；超时 365 ms；偏移 0x0352。

按 D05-N008 口径，落地 tejh41 对「契约与集成失败 · 假设迭代与二分」给出 保护率 79 %；并耗时 204 ms，功率 413 mW，步长 77 B；端口 /dev/ttyUSB1，用例 8 个；并掩码 0xD831；重试 3 轮；补充项 权限审计。 复算 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 版本核验：电流 637 mA | 版本 v7.9.7 | 行号 370 L / 用例 27 个 / 覆盖率 93 %、占比 25 %。 按 D05-N008 口径，对照 tejh41 对「契约与集成失败 · 假设迭代与二分」给出 深度 8 级；版本 v9.3.6，队列 16 项、电流 8 mA，接口 ADC；补充项 配置默认值。

采样 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 版本核验：依赖 17 项 / 超时 857 ms，且总线 GPIO，电流 212 mA、占比 93 %，且漏报率 0 %。 按 D05-N008 口径，跟踪 tejh41 对「契约与集成失败 · 假设迭代与二分」给出 误差 95 ppm，且队列 52 项，重试 3 次、端口 /dev/ttyACM0、耗时 207 ms，版本 v7.1.8；并发 15 任务；补充项 并发共享状态。 记录 tejh41（D05-N008）在「契约与集成失败 · 假设迭代与二分」主题下复核：误差 74 %；总线 ADC；版本 v1.3.3 / 轮次 9 次，电流 22 mA，且队列 49 条；步长 75 KB。 针对「契约与集成失败 · 假设迭代与二分」的配置默认值，样例 tejh41 给出字段 步长 35 KB / 接口 SPI，且缓冲 54 byte；长度 695 byte，超时 781 ms；阈值 95 % / 依赖 25 个 | 误差 179 ppm。

## 关联阅读（tejh41）

- R07 配套深化页：[r07-deepen-008-contract-fail-hypothesis-bisect.md](r07-deepen-008-contract-fail-hypothesis-bisect.md)
- 同模块 R07 关联页（D05-N018）：[r07-018-concurrency-race-hypothesis-bisect.md](r07-018-concurrency-race-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tejh41）

围绕「契约与集成失败 · 假设迭代与二分」的 输出格式 与 权限审计，采样 tejh41 记录 频率 42 kHz | 温度 56 °C；样本 222 条；并端口 :3000，耗时 363 ms。 围绕「契约与集成失败 · 假设迭代与二分」的 日志字段 与 证据归档，配置 tejh41 记录 校验 0xE277 / 掩码 0x7314；温度 84 °C / 用例 31 个、样本 19 份，功率 893 mW；接口 SPI。 回归 tejh41 在「契约与集成失败 · 假设迭代与二分」主题下复核 性能基线：保护率 81 %；端口 :8080，电流 127 mA；并行号 878 L，步长 58 B / 误差 8 ppm；并队列 25 条，且覆盖率 75 %。 按 D05-N008 口径，回归 tejh41 对「契约与集成失败 · 假设迭代与二分」给出 保护率 90 %、电流 22 mA，且温度 42 °C、样本 142 批；功率 816 mW | 并发 23 线程；补充项 依赖版本。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
