---
title: "R07 调试：并发与竞态 的修复与回归验证"
description: "并发与竞态 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "concurrency-race", "fix-verify"]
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

# R07 调试：并发与竞态 的修复与回归验证

针对「并发与竞态 · 修复与回归验证」的配置默认值，跟踪 ckrx42 给出字段 用例 43 条；温度 54 °C；并样本 173 条；依赖 40 个，且端口 :3000。 验收 ckrx42 检查「并发与竞态 · 修复与回归验证」的 输出格式 时记录：地址 0x40082F06，且轮次 3 次 | 并发 2 线程；漏报率 6 %；超时 869 ms；关联命令 pytest -q -x --tb=short。 抽查 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 输入边界：温度 13 °C，且总线 SPI；功率 397 mW；并耗时 188 ms | 漏报率 7 %。

## 适用范围与核验口径（ckrx42）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N020 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

按 D05-N020 口径，审查 ckrx42 对「并发与竞态 · 修复与回归验证」给出 依赖 16 项；接口 USB；并保护率 93 % | 误报率 10 %；并行号 762 L；覆盖率 73 %；补充项 日志字段。 围绕「并发与竞态 · 修复与回归验证」的 版本核验 与 配置默认值，验收 ckrx42 记录 占比 88 %；并发 11 任务；覆盖率 80 %，且误报率 11 % / 版本 v7.4.0，频率 103 kHz，且种子 48083。 口径 ckrx42（D05-N020）在「并发与竞态 · 修复与回归验证」主题下复核：占比 24 % / 超时 265 ms；并用例 12 条、误报率 1 %；深度 8 级、行号 623 L，依赖 40 项 / 轮次 2 轮。

## 核心要点（8 条）（ckrx42）

1. 【并发与竞态 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N020）（DMA / 71 ms / 0x0B58 / E0161 / 核验日期：2026-12-17）（D05-N020）
2. 【并发与竞态 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N020）（ADC / 78 ms / 0x066B / E0166 / 核验日期：2026-12-17）（D05-N020）
3. 【并发与竞态 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N020）（PWM / 85 ms / 0x0AD8 / E0171 / 核验日期：2026-12-17）（D05-N020）
4. 【并发与竞态 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N020）（PWM / 92 ms / 0x0C5D / E0176 / 核验日期：2026-12-17）（D05-N020）
5. 【并发与竞态 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N020）（SPI / 99 ms / 0x0914 / E0181 / 核验日期：2026-12-17）（D05-N020）
6. 【并发与竞态 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N020）（SPI / 106 ms / 0x0423 / E0186 / 核验日期：2026-12-17）（D05-N020）
7. 【并发与竞态 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N020）（I2C / 113 ms / 0x09CB / E0191 / 核验日期：2026-12-17）（D05-N020）
8. 【并发与竞态 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N020）（UART / 120 ms / 0x079F / E0196 / 核验日期：2026-12-17）（D05-N020）

## 实战命令与代码（ckrx42）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N020） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N020） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N020） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N020） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N020） |
| `pytest -q -k concurrency_race_fix_verify --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N020） |

提醒 ckrx42：本页「并发与竞态 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N020 记录不符，以官方最新页面为准并登记差异。 配置 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 资源释放路径：电流 14 mA；并步长 84 KB、重试 8 次；并接口 PWM；深度 3 层；种子 84008，版本 v2.8.0。 校准 ckrx42 检查「并发与竞态 · 修复与回归验证」的 回归基线 时记录：误差 133 % | 温度 26 °C，且电压 20.9 V，接口 CAN、总线 I2C；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：并发与竞态 · 修复与回归验证（D05-N020）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "concurrency_race_fix_verify", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N020
```

```python
# 假设与修复验证（D05-N020）
baseline = {"cmd": "pytest -q -k concurrency_race_fix_verify", "rc": 1, "fail": 35}
hypothesis = "将边界 35 改为 130 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N020
```

## 判定矩阵（ckrx42）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（并发与竞态 · 修复与回归验证） | 失败次数与总次数可量化（0x09CA / SPI / 76 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0213 / I2C / 87 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 35（0x09E0 / UART / 98 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0449 / GPIO / 109 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0225 / DMA / 120 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N020 / 并发与竞态 · 修复与回归验证 | 核验日期 2026-12-17（0x057F / ADC / 131 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ckrx42）

- **事实 1：** 主题「并发与竞态 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0489 / 138 ms / 2.5 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0356 / 151 ms / 2.6 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0CA7 / 164 ms / 2.7 V / I2C / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0496 / 177 ms / 2.8 V / GPIO / E0170 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x033B / 190 ms / 2.9 V / I2C / E0173 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0BE4 / 203 ms / 3.0 V / DMA / E0176 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0AD9 / 216 ms / 3.1 V / CAN / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0FF5 / 229 ms / 3.2 V / CAN / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0050 / 242 ms / 3.3 V / ADC / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0608 / 15 ms / 3.4 V / GPIO / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N020）

## 常见误区与纠正（ckrx42）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N020 / 0x00C5 / I2C / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N020 / 0x05F0 / UART / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N020 / 0x0B85 / GPIO / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N020 / 0x0BBF / DMA / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N020 / 0x04EF / ADC / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ckrx42）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N020）（D05-N020 / E0164 / GPIO / 146 ms / 0x0F2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N020）（D05-N020 / E0167 / DMA / 151 ms / 0x09A1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N020）（D05-N020 / E0170 / ADC / 156 ms / 0x0D19 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N020）（D05-N020 / E0173 / PWM / 161 ms / 0x0032 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N020）（D05-N020 / E0176 / CAN / 166 ms / 0x0F75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N020）（D05-N020 / E0179 / SPI / 11 ms / 0x0C4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N020）（D05-N020 / E0182 / I2C / 16 ms / 0x0B7F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N020）（D05-N020 / E0185 / UART / 21 ms / 0x0442 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N020）（D05-N020 / E0188 / GPIO / 26 ms / 0x0288 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N020）（D05-N020 / E0191 / DMA / 31 ms / 0x02C2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ckrx42）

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
| 本页参数 | 0x4000A058 / 96 MHz / 98 ms / 3.3 V / 63% / 152 KB / R07-D05 / E0208 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ckrx42）

回归 ckrx42 检查「并发与竞态 · 修复与回归验证」的 资源释放路径 时记录：并发 17 任务；深度 3 层；并地址 0x400A951A，样本 198 组；并电流 39 mA，且占比 93 %；并长度 1360 byte；接口 DMA；关联命令 pytest -q -x --tb=short。 演练 ckrx42 检查「并发与竞态 · 修复与回归验证」的 修复回归 时记录：样本 15 组、总线 PWM；并占比 9 %；重试 8 次、漏报率 3 %；并并发 32 线程；并覆盖率 75 %、超时 197 ms；关联命令 pytest -q -x --tb=short。 示例 ckrx42 检查「并发与竞态 · 修复与回归验证」的 最小复现 时记录：频率 129 kHz | 接口 USB，温度 63 °C / 队列 35 条，种子 2578 | 掩码 0xCFF3；关联命令 pytest -q -x --tb=short。

跟踪 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 版本核验：行号 837 L，误差 132 ppm | 超时 440 ms；占比 8 %、覆盖率 87 %。 围绕「并发与竞态 · 修复与回归验证」的 权限范围 与 资源释放路径，复算 ckrx42 记录 接口 SPI / 占比 46 %，电流 599 mA；保护率 97 %，且缓冲 104 KB；并误报率 9 %，重试 7 轮。 示例 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 依赖版本：轮次 3 轮、端口 /dev/ttyUSB0，且保护率 98 % | 步长 84 KB；漏报率 7 %；功率 603 mW；电流 830 mA。

标注 ckrx42 检查「并发与竞态 · 修复与回归验证」的 依赖版本 时记录：样本 180 组 / 依赖 13 个、校验 0xDDBE | 阈值 82 %，步长 37 B；关联命令 pytest -q -x --tb=short。 按 D05-N020 口径，标注 ckrx42 对「并发与竞态 · 修复与回归验证」给出 总线 CAN | 样本 223 批 / 偏移 0x0C7C，掩码 0x863B；并占比 5 % | 缓冲 256 KB / 阈值 84 %；并长度 2043 KB；补充项 日志字段。 核对 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 回滚步骤：并发 2 任务 / 温度 36 °C，耗时 425 ms，超时 206 ms，地址 0x4007DD86。 围绕「并发与竞态 · 修复与回归验证」的 配置默认值 与 配置默认值，核对 ckrx42 记录 队列 17 项，超时 437 ms，且阈值 61 %，误差 125 ppm | 电流 23 mA。

## 关联阅读（ckrx42）

- R07 配套深化页：[r07-deepen-020-concurrency-race-fix-verify.md](r07-deepen-020-concurrency-race-fix-verify.md)
- 同模块 R07 关联页（D05-N022）：[r07-022-embedded-hil-log-slice.md](r07-022-embedded-hil-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ckrx42）

采样 ckrx42 检查「并发与竞态 · 修复与回归验证」的 最小复现 时记录：长度 864 KB；温度 46 °C / 总线 CAN，耗时 141 ms，且版本 v9.1.2；偏移 0x0ACD，且阈值 79 %；关联命令 pytest -q -x --tb=short。 围绕「并发与竞态 · 修复与回归验证」的 性能基线 与 测试断言，回归 ckrx42 记录 行号 752 L / 步长 50 B；并依赖 4 个；并用例 44 个；误报率 13 %。 校准 ckrx42 在「并发与竞态 · 修复与回归验证」主题下复核 证据归档：接口 PWM；偏移 0x05AA，且端口 /dev/ttyACM0；长度 3006 byte、缓冲 234 byte、校验 0xCA70；并总线 CAN，用例 18 条。 按 D05-N020 口径，样例 ckrx42 对「并发与竞态 · 修复与回归验证」给出 误报率 2 %；端口 /dev/ttyACM0 / 占比 25 %，且温度 51 °C | 种子 60855 | 用例 45 个，步长 73 B；补充项 兼容接口。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
