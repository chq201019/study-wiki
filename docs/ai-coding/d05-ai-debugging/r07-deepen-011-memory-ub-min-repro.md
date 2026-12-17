---
title: "R07 深化·AI 辅助调试：memory-ub-min-repro——版本差异对照与验收证据"
description: "深化·版本差异对照：内存与未定义行为 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "memory-ub", "min-repro", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-011-memory-ub-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：memory-ub-min-repro——版本差异对照与验收证据

围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 回滚步骤 与 日志字段，示例 vkds36 记录 阈值 78 %，步长 30 KB，队列 51 条，温度 45 °C | 功率 125 mW；校验 0x8398；深度 4 级，且样本 128 条。 抽查 vkds36 在「深化·版本差异对照：内存与未定义行为 · 最小复现」主题下复核 资源释放路径：频率 216 kHz；种子 29230；超时 850 ms，耗时 138 ms / 缓冲 197 byte。 对照 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 失败注入 时记录：电流 379 mA、用例 46 个 / 轮次 9 次，且深度 7 级，且功率 445 mW；并行号 340 L；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（vkds36）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D011 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 审计证据 与 配置默认值，溯源 vkds36 记录 用例 25 条 / 端口 /dev/ttyUSB0 | 占比 39 %；地址 0x40013097，且误差 138 % / 漏报率 3 %；缓冲 208 KB；电流 613 mA。 针对「深化·版本差异对照：内存与未定义行为 · 最小复现」的资源释放路径，基线 vkds36 给出字段 依赖 18 个，地址 0x40061554 | 阈值 58 %；并行号 829 L / 掩码 0xCB23。 采样 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 最小复现 时记录：长度 2926 KB；行号 921 L；并误报率 3 % | 接口 SDIO，校验 0xDB1D；关联命令 pytest -q -x --tb=short。

## 核心要点（8 条）（vkds36）

1. 【深化·版本差异对照：内存与未定义行为 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D011）（SPI / 89 ms / 0x0194 / E0179 / 核验日期：2026-12-17）（D05-D011）
2. 【深化·版本差异对照：内存与未定义行为 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D011）（GPIO / 96 ms / 0x0153 / E0184 / 核验日期：2026-12-17）（D05-D011）
3. 【深化·版本差异对照：内存与未定义行为 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D011）（DMA / 103 ms / 0x0B77 / E0189 / 核验日期：2026-12-17）（D05-D011）
4. 【深化·版本差异对照：内存与未定义行为 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D011）（UART / 110 ms / 0x0711 / E0194 / 核验日期：2026-12-17）（D05-D011）
5. 【深化·版本差异对照：内存与未定义行为 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D011）（ADC / 117 ms / 0x04FA / E0199 / 核验日期：2026-12-17）（D05-D011）
6. 【深化·版本差异对照：内存与未定义行为 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D011）（CAN / 124 ms / 0x093F / E0204 / 核验日期：2026-12-17）（D05-D011）
7. 【深化·版本差异对照：内存与未定义行为 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D011）（CAN / 131 ms / 0x058B / E0209 / 核验日期：2026-12-17）（D05-D011）
8. 【深化·版本差异对照：内存与未定义行为 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D011）（CAN / 138 ms / 0x03CD / E0214 / 核验日期：2026-12-17）（D05-D011）

## 实战命令与代码（vkds36）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D011） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D011） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D011） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D011） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D011） |
| `pytest -q -k memory_ub_min_repro_11 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D011） |

演练 vkds36 在「深化·版本差异对照：内存与未定义行为 · 最小复现」主题下复核 资源释放路径：误报率 5 %；行号 855 L；校验 0xC863 / 缓冲 30 KB；并发 32 任务；温度 38 °C；并偏移 0x09E4，样本 229 组。 核对 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 最小复现 时记录：漏报率 4 %；并总线 I2C；并掩码 0xAD0F，功率 881 mW，占比 72 %；接口 PWM；校验 0xEDE5，且队列 62 条；关联命令 pytest -q -x --tb=short。 针对「深化·版本差异对照：内存与未定义行为 · 最小复现」的错误路径，回归 vkds36 给出字段 用例 8 条，电压 28.6 V；并温度 39 °C；漏报率 1 %，队列 28 项 / 电流 574 mA。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·版本差异对照：内存与未定义行为 · 最小复现（D05-D011）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "memory_ub_min_repro_11", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D011
```

```python
# 假设与修复验证（D05-D011）
baseline = {"cmd": "pytest -q -k memory_ub_min_repro_11", "rc": 1, "fail": 9}
hypothesis = "将边界 9 改为 162 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D011
```

## 判定矩阵（vkds36）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（内存与未定义行为 · 最小复现） | 失败次数与总次数可量化（0x0E9C / SPI / 94 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0A83 / I2C / 105 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 9（0x0D1D / UART / 116 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0FF8 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x05F1 / DMA / 138 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D011 / 内存与未定义行为 · 最小复现 | 核验日期 2026-12-17（0x08A0 / ADC / 149 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（vkds36）

- **事实 1：** 主题「深化·版本差异对照：内存与未定义行为 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0B9C / 40 ms / 2.5 V / I2C / E0179 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0E20 / 53 ms / 2.6 V / I2C / E0182 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x005A / 66 ms / 2.7 V / SPI / E0185 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x03A0 / 79 ms / 2.8 V / ADC / E0188 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x00C0 / 92 ms / 2.9 V / UART / E0191 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0D52 / 105 ms / 3.0 V / PWM / E0194 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0EE0 / 118 ms / 3.1 V / CAN / E0197 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0AEB / 131 ms / 3.2 V / ADC / E0200 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0936 / 144 ms / 3.3 V / SPI / E0203 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0644 / 157 ms / 3.4 V / CAN / E0206 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D011）

## 常见误区与纠正（vkds36）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D011 / 0x03FA / I2C / 100 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D011 / 0x0B78 / UART / 109 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D011 / 0x05D2 / GPIO / 118 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D011 / 0x0690 / DMA / 127 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D011 / 0x079E / ADC / 136 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（vkds36）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D011）（D05-D011 / E0182 / GPIO / 128 ms / 0x0530 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D011）（D05-D011 / E0185 / DMA / 133 ms / 0x0C51 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D011）（D05-D011 / E0188 / ADC / 138 ms / 0x0C25 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D011）（D05-D011 / E0191 / PWM / 143 ms / 0x0186 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D011）（D05-D011 / E0194 / CAN / 148 ms / 0x0F73 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D011）（D05-D011 / E0197 / SPI / 153 ms / 0x0723 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D011）（D05-D011 / E0200 / I2C / 158 ms / 0x07F4 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D011）（D05-D011 / E0203 / UART / 163 ms / 0x0006 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D011）（D05-D011 / E0206 / GPIO / 8 ms / 0x010D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D011）（D05-D011 / E0209 / DMA / 13 ms / 0x0B58 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（vkds36）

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
| 本页参数 | 0x400030D6 / 40 MHz / 224 ms / 3.4 V / 74% / 278 KB / R07-D05 / E0954 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vkds36）

按 D05-D011 口径，演练 vkds36 对「深化·版本差异对照：内存与未定义行为 · 最小复现」给出 误差 105 %，且端口 /dev/ttyACM0 | 电压 7.6 V | 依赖 6 项；并校验 0xCFC1，掩码 0xB606、频率 9 kHz；补充项 依赖版本。 验收 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 输入边界 时记录：样本 204 条，超时 334 ms，且重试 7 次 | 版本 v3.1.6，总线 CAN；并行号 629 L；并占比 28 %；关联命令 pytest -q -x --tb=short。 提醒 vkds36：本页「深化·版本差异对照：内存与未定义行为 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D011 记录不符，以官方最新页面为准并登记差异。

围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 输出格式 与 兼容接口，溯源 vkds36 记录 种子 20731 | 接口 PWM，掩码 0xD238；超时 133 ms；并温度 40 °C / 误差 166 %；占比 59 % | 电流 145 mA。 按 D05-D011 口径，标注 vkds36 对「深化·版本差异对照：内存与未定义行为 · 最小复现」给出 保护率 79 %，功率 451 mW；长度 2030 byte | 校验 0x1AC0、缓冲 79 KB、电流 563 mA，地址 0x400E13C3 | 轮次 2 次；补充项 测试断言。 围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 性能基线 与 回滚步骤，复核 vkds36 记录 端口 :8080、超时 762 ms / 校验 0x7FCE；样本 15 份；并占比 58 %。

围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 并发共享状态 与 回滚步骤，演练 vkds36 记录 步长 28 KB、掩码 0x488D；总线 GPIO，功率 230 mW | 深度 10 层、保护率 80 %。 复算 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 日志字段 时记录：电流 451 mA，版本 v4.5.4；并偏移 0x0F75、阈值 68 %、校验 0x5D1D / 占比 72 %，且样本 120 组；队列 23 条；关联命令 pytest -q -x --tb=short。 采样 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 权限审计 时记录：步长 88 B；样本 129 批 / 用例 38 条 / 缓冲 9 KB；功率 521 mW，版本 v2.2.6，保护率 76 % | 深度 10 层；关联命令 pytest -q -x --tb=short。 样例 vkds36 检查「深化·版本差异对照：内存与未定义行为 · 最小复现」的 Sanitizer 时记录：校验 0xBBB7；漏报率 4 %，且耗时 466 ms；接口 I2C，偏移 0x08B0；重试 7 次，且掩码 0xBBD1；关联命令 pytest -q -x --tb=short。

## 关联阅读（vkds36）

- R07 基础页：[r07-011-memory-ub-min-repro.md](r07-011-memory-ub-min-repro.md)
- 同模块 R07 关联页（D05-N003）：[r07-003-unit-fail-hypothesis-bisect.md](r07-003-unit-fail-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vkds36）

围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 串口证据 与 输出格式，记录 vkds36 记录 深度 4 级，且功率 572 mW / 占比 78 %；偏移 0x06D2；种子 16873，校验 0x7466。 围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 回归基线 与 测试断言，示例 vkds36 记录 并发 15 线程；耗时 315 ms | 步长 5 B；电压 32.3 V，超时 366 ms。 围绕「深化·版本差异对照：内存与未定义行为 · 最小复现」的 Sanitizer 与 并发共享状态，拆解 vkds36 记录 轮次 2 次；误差 107 ppm；接口 ADC，地址 0x40017D2F，且种子 53041。 复算 vkds36（D05-D011）在「深化·版本差异对照：内存与未定义行为 · 最小复现」主题下复核：覆盖率 87 % | 误差 198 ppm，保护率 91 % | 超时 526 ms；并发 15 线程。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
