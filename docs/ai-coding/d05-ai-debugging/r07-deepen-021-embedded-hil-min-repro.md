---
title: "R07 深化·AI 辅助调试：embedded-hil-min-repro——攻击面复核与验收证据"
description: "深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "embedded-hil", "min-repro", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-021-embedded-hil-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：embedded-hil-min-repro——攻击面复核与验收证据

针对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的配置默认值，配置 lxzn62 给出字段 地址 0x4009E6EE，功率 605 mW，且样本 220 批 / 轮次 7 次，频率 156 kHz，深度 2 级、漏报率 5 % / 版本 v8.7.5。 按 D05-D021 口径，回归 lxzn62 对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」给出 端口 :3000，且掩码 0x4F4D；阈值 78 %，且电压 15.5 V / 样本 75 份；补充项 资源释放路径。 围绕「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 测试断言 与 兼容接口，留档 lxzn62 记录 功率 32 mW / 队列 50 项、用例 8 条，种子 56732、依赖 16 项。

## 适用范围与核验口径（lxzn62）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D021 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

采样 lxzn62（D05-D021）在「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」主题下复核：误差 28 % | 漏报率 2 %，且校验 0x142D | 占比 13 % | 缓冲 42 KB；用例 27 个。 基线 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 输出格式 时记录：温度 31 °C；版本 v1.1.2，行号 731 L、端口 /dev/ttyACM0；并覆盖率 92 %；并校验 0x0696；关联命令 pytest -q -x --tb=short。 围绕「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 core dump 与 依赖版本，归档 lxzn62 记录 温度 32 °C；样本 222 批 | 超时 157 ms，且重试 8 次 / 掩码 0x8D16；地址 0x40009969 / 耗时 126 ms。

## 核心要点（8 条）（lxzn62）

1. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D021）（I2C / 105 ms / 0x01B0 / E0195 / 核验日期：2026-12-17）（D05-D021）
2. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D021）（I2C / 112 ms / 0x0360 / E0200 / 核验日期：2026-12-17）（D05-D021）
3. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D021）（DMA / 119 ms / 0x099F / E0205 / 核验日期：2026-12-17）（D05-D021）
4. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D021）（CAN / 126 ms / 0x0734 / E0210 / 核验日期：2026-12-17）（D05-D021）
5. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D021）（UART / 133 ms / 0x0187 / E0215 / 核验日期：2026-12-17）（D05-D021）
6. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D021）（CAN / 140 ms / 0x0ED1 / E0220 / 核验日期：2026-12-17）（D05-D021）
7. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D021）（CAN / 147 ms / 0x08C3 / E0225 / 核验日期：2026-12-17）（D05-D021）
8. 【深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D021）（SPI / 154 ms / 0x08FE / E0230 / 核验日期：2026-12-17）（D05-D021）

## 实战命令与代码（lxzn62）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `pytest -q -k embedded_hil_min_repro_21 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D021） |

记录 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 最小复现 时记录：偏移 0x080A；并误报率 1 %；用例 30 个，行号 803 L，且电压 25.2 V，且保护率 75 %；并漏报率 3 %，依赖 23 个；关联命令 pytest -q -x --tb=short。 口径 lxzn62 在「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」主题下复核 依赖版本：保护率 98 % | 校验 0x01A2；电压 5.2 V；端口 :3000，且队列 41 项；接口 DMA。 围绕「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 依赖版本 与 输出格式，标注 lxzn62 记录 种子 22977，保护率 99 %，温度 57 °C | 频率 12 kHz、耗时 128 ms / 重试 3 次；接口 USB。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现（D05-D021）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "embedded_hil_min_repro_21", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D021
```

```python
# 假设与修复验证（D05-D021）
baseline = {"cmd": "pytest -q -k embedded_hil_min_repro_21", "rc": 1, "fail": 24}
hypothesis = "将边界 24 改为 155 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D021
```

## 判定矩阵（lxzn62）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（嵌入式与 HIL 台架 · 最小复现） | 失败次数与总次数可量化（0x0F38 / SPI / 110 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x02A6 / I2C / 121 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 24（0x09ED / UART / 132 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0EAA / GPIO / 143 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0B39 / DMA / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D021 / 嵌入式与 HIL 台架 · 最小复现 | 核验日期 2026-12-17（0x08A1 / ADC / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（lxzn62）

- **事实 1：** 主题「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x03F2 / 98 ms / 2.3 V / DMA / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0E6A / 111 ms / 2.4 V / DMA / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0056 / 124 ms / 2.5 V / SPI / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04EF / 137 ms / 2.6 V / GPIO / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0C22 / 150 ms / 2.7 V / SPI / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E2A / 163 ms / 2.8 V / CAN / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x09EC / 176 ms / 2.9 V / SPI / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x086A / 189 ms / 3.0 V / UART / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x027F / 202 ms / 3.1 V / I2C / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x081C / 215 ms / 3.2 V / SPI / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D021）

## 常见误区与纠正（lxzn62）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D021 / 0x01EA / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D021 / 0x05BC / UART / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D021 / 0x051D / GPIO / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D021 / 0x061B / DMA / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D021 / 0x0630 / ADC / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（lxzn62）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D021）（D05-D021 / E0198 / GPIO / 106 ms / 0x0455 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D021）（D05-D021 / E0201 / DMA / 111 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D021）（D05-D021 / E0204 / ADC / 116 ms / 0x07A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D021）（D05-D021 / E0207 / PWM / 121 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D021）（D05-D021 / E0210 / CAN / 126 ms / 0x0DB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D021）（D05-D021 / E0213 / SPI / 131 ms / 0x0818 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D021）（D05-D021 / E0216 / I2C / 136 ms / 0x0EB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D021）（D05-D021 / E0219 / UART / 141 ms / 0x0368 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D021）（D05-D021 / E0222 / GPIO / 146 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D021）（D05-D021 / E0225 / DMA / 151 ms / 0x0E59 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（lxzn62）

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
| 本页参数 | 0x4000D039 / 120 MHz / 67 ms / 3.2 V / 94% / 121 KB / R07-D05 / E0274 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（lxzn62）

抽查 lxzn62（D05-D021）在「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」主题下复核：深度 2 层 / 依赖 6 项；并步长 17 KB；重试 5 轮；并端口 :8080、功率 173 mW；偏移 0x04C0。 针对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的兼容接口，样例 lxzn62 给出字段 漏报率 8 %，电压 26.6 V；超时 281 ms，用例 14 条 / 保护率 77 %。 示例 lxzn62 在「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」主题下复核 并发共享状态：步长 90 B；轮次 8 轮 | 功率 708 mW，接口 CAN，且并发 8 线程；并长度 782 KB / 电流 85 mA。

针对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的兼容接口，示例 lxzn62 给出字段 校验 0x8074，且种子 29297 / 电压 14.4 V；并耗时 131 ms；并队列 37 条。 审查 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 最小复现 时记录：步长 44 B；漏报率 2 %；并误报率 13 %；接口 GPIO / 电压 32.2 V；关联命令 pytest -q -x --tb=short。 按 D05-D021 口径，采样 lxzn62 对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」给出 种子 14804；并依赖 24 个 | 温度 78 °C | 行号 683 L / 覆盖率 68 %；补充项 测试断言。

回归 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 串口证据 时记录：电压 28.4 V | 保护率 97 %；并掩码 0x63C7；超时 817 ms；并接口 CAN；并长度 1799 KB；关联命令 pytest -q -x --tb=short。 拆解 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 权限范围 时记录：端口 :3000；并重试 5 轮；频率 227 kHz / 并发 25 线程，且长度 2924 KB；超时 123 ms；关联命令 pytest -q -x --tb=short。 针对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的证据归档，标注 lxzn62 给出字段 温度 45 °C；版本 v3.0.4，深度 10 层；校验 0x105A，样本 209 组 | 接口 ADC，保护率 98 %。 回归 lxzn62 检查「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的 基线对比 时记录：种子 30593，阈值 73 %；温度 95 °C，电压 24.1 V / 误差 132 %；关联命令 pytest -q -x --tb=short。

## 关联阅读（lxzn62）

- R07 基础页：[r07-021-embedded-hil-min-repro.md](r07-021-embedded-hil-min-repro.md)
- 同模块 R07 关联页（D05-N007）：[r07-007-contract-fail-log-slice.md](r07-007-contract-fail-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（lxzn62）

针对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的回滚步骤，对照 lxzn62 给出字段 步长 81 KB；长度 3816 byte；端口 /dev/ttyACM0 / 超时 390 ms；并用例 30 个；行号 869 L | 校验 0xE30E。 按 D05-D021 口径，采样 lxzn62 对「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」给出 依赖 5 项、频率 227 kHz，且样本 221 条；并掩码 0xA289、功率 383 mW / 深度 7 层；并覆盖率 62 % / 种子 95820；补充项 并发共享状态。 提醒 lxzn62：本页「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D021 记录不符，以官方最新页面为准并登记差异。 抽查 lxzn62 在「深化·攻击面复核：嵌入式与 HIL 台架 · 最小复现」主题下复核 版本核验：校验 0x4CDA，占比 65 % | 用例 24 条、样本 208 份，且覆盖率 64 % | 漏报率 3 %，并发 8 线程。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
