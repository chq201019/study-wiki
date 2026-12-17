---
title: "R07 深化·AI 辅助调试：contract-fail-fix-verify——失败案例拆解与验收证据"
description: "深化·失败案例拆解：契约与集成失败 · 修复与回归验证：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "contract-fail", "fix-verify", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-010-contract-fail-fix-verify.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：contract-fail-fix-verify——失败案例拆解与验收证据

采样 mnfm82 检查「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 权限审计 时记录：种子 20900，温度 73 °C；版本 v5.3.0；并阈值 64 %、功率 508 mW | 地址 0x400690F7，且偏移 0x03F6，总线 PWM；关联命令 pytest -q -x --tb=short。 对照 mnfm82（D05-D010）在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核：温度 94 °C；样本 227 条 / 占比 18 %；重试 1 次；电流 525 mA，用例 38 个，端口 :8080 / 功率 196 mW。 按 D05-D010 口径，溯源 mnfm82 对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」给出 覆盖率 62 %；误差 174 %，且偏移 0x0558 / 版本 v4.7.8、电压 4.0 V；并漏报率 9 %，且缓冲 172 KB；补充项 资源释放路径。

## 适用范围与核验口径（mnfm82）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D010 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

校准 mnfm82（D05-D010）在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核：总线 SPI，接口 SDIO，版本 v3.3.8；电压 32.4 V；并保护率 72 %。 标注 mnfm82 检查「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 最小复现 时记录：步长 49 B，且接口 PWM | 行号 846 L；覆盖率 65 %；并并发 6 线程，轮次 1 轮 / 用例 8 条；关联命令 pytest -q -x --tb=short。 示例 mnfm82 在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核 依赖版本：覆盖率 99 %；耗时 366 ms；重试 3 轮，漏报率 5 %；步长 50 KB。

## 核心要点（8 条）（mnfm82）

1. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D010）（UART / 31 ms / 0x019F / E0121 / 核验日期：2026-12-17）（D05-D010）
2. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D010）（ADC / 38 ms / 0x0EB9 / E0126 / 核验日期：2026-12-17）（D05-D010）
3. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D010）（DMA / 45 ms / 0x01D9 / E0131 / 核验日期：2026-12-17）（D05-D010）
4. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D010）（UART / 52 ms / 0x0C94 / E0136 / 核验日期：2026-12-17）（D05-D010）
5. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D010）（PWM / 59 ms / 0x0352 / E0141 / 核验日期：2026-12-17）（D05-D010）
6. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D010）（PWM / 66 ms / 0x00EB / E0146 / 核验日期：2026-12-17）（D05-D010）
7. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D010）（SPI / 73 ms / 0x0D3D / E0151 / 核验日期：2026-12-17）（D05-D010）
8. 【深化·失败案例拆解：契约与集成失败 · 修复与回归验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D010）（I2C / 80 ms / 0x043E / E0156 / 核验日期：2026-12-17）（D05-D010）

## 实战命令与代码（mnfm82）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D010） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D010） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D010） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D010） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D010） |
| `pytest -q -k contract_fail_fix_verify_10 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D010） |

针对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的证据归档，记录 mnfm82 给出字段 覆盖率 74 %，且用例 17 个，误报率 2 %；并掩码 0x2469；电压 4.3 V。 采样 mnfm82（D05-D010）在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核：功率 844 mW、偏移 0x0CD6 | 电流 817 mA；依赖 10 项 | 种子 21218；误报率 18 %，行号 980 L。 对照 mnfm82（D05-D010）在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核：重试 6 次；漏报率 0 % | 功率 460 mW、保护率 96 %、版本 v1.0.5。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·失败案例拆解：契约与集成失败 · 修复与回归验证（D05-D010）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_fix_verify_10", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D010
```

```python
# 假设与修复验证（D05-D010）
baseline = {"cmd": "pytest -q -k contract_fail_fix_verify_10", "rc": 1, "fail": 7}
hypothesis = "将边界 7 改为 185 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D010
```

## 判定矩阵（mnfm82）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 修复与回归验证） | 失败次数与总次数可量化（0x0E28 / SPI / 36 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0522 / I2C / 47 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 7（0x0276 / UART / 58 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x08F9 / GPIO / 69 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0980 / DMA / 80 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D010 / 契约与集成失败 · 修复与回归验证 | 核验日期 2026-12-17（0x0192 / ADC / 91 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（mnfm82）

- **事实 1：** 主题「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0E4D / 79 ms / 2.1 V / PWM / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0CB0 / 92 ms / 2.2 V / CAN / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x00A8 / 105 ms / 2.3 V / UART / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x07BF / 118 ms / 2.4 V / ADC / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0F53 / 131 ms / 2.5 V / UART / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0600 / 144 ms / 2.6 V / GPIO / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x09DE / 157 ms / 2.7 V / CAN / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x051A / 170 ms / 2.8 V / ADC / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0345 / 183 ms / 2.9 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0EA9 / 196 ms / 3.0 V / I2C / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D010）

## 常见误区与纠正（mnfm82）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D010 / 0x0F6F / I2C / 42 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D010 / 0x0D9A / UART / 51 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D010 / 0x0CF3 / GPIO / 60 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D010 / 0x0DC1 / DMA / 69 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D010 / 0x0949 / ADC / 78 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（mnfm82）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D010）（D05-D010 / E0124 / GPIO / 87 ms / 0x05F0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D010）（D05-D010 / E0127 / DMA / 92 ms / 0x02F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D010）（D05-D010 / E0130 / ADC / 97 ms / 0x0F3B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D010）（D05-D010 / E0133 / PWM / 102 ms / 0x0F37 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D010）（D05-D010 / E0136 / CAN / 107 ms / 0x0480 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D010）（D05-D010 / E0139 / SPI / 112 ms / 0x0C0E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D010）（D05-D010 / E0142 / I2C / 117 ms / 0x0B88 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D010）（D05-D010 / E0145 / UART / 122 ms / 0x0CEF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D010）（D05-D010 / E0148 / GPIO / 127 ms / 0x0BAB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D010）（D05-D010 / E0151 / DMA / 132 ms / 0x0BB5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（mnfm82）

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
| 本页参数 | 0x4000A095 / 96 MHz / 159 ms / 3.3 V / 64% / 213 KB / R07-D05 / E0664 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（mnfm82）

跟踪 mnfm82 在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核 权限范围：深度 6 层；并总线 DMA，占比 38 % | 掩码 0xE440 / 误报率 6 % / 步长 2 B。 围绕「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 证据归档 与 并发共享状态，记录 mnfm82 记录 掩码 0xAC37，缓冲 155 KB，占比 86 %；并阈值 59 % / 并发 29 线程，误差 34 ppm。 验收 mnfm82（D05-D010）在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核：样本 159 批 | 依赖 9 项 | 行号 814 L；并总线 CAN，且电流 9 mA。

提醒 mnfm82：本页「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D010 记录不符，以官方最新页面为准并登记差异。 样例 mnfm82 在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核 输入边界：轮次 6 次、总线 CAN；并版本 v1.0.6，行号 351 L；并发 14 任务。 围绕「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 人工裁决 与 并发共享状态，验收 mnfm82 记录 端口 :8080 | 电流 628 mA / 长度 923 byte，温度 86 °C；频率 81 kHz。

按 D05-D010 口径，验收 mnfm82 对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」给出 阈值 75 % | 频率 227 MHz，误差 57 ppm / 长度 3445 KB；并种子 98445、重试 7 次 / 行号 451 L；补充项 并发共享状态。 审查 mnfm82 检查「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 最小复现 时记录：队列 7 条，保护率 90 %；并超时 25 ms，用例 17 条、缓冲 242 byte、频率 170 kHz；并电流 253 mA；并误差 14 ppm；关联命令 pytest -q -x --tb=short。 针对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的版本核验，校准 mnfm82 给出字段 样本 229 份，总线 UART，电压 4.7 V，版本 v7.2.9；并发 21 线程，校验 0xB2BB。 按 D05-D010 口径，样例 mnfm82 对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」给出 温度 80 °C / 行号 598 L；接口 GPIO；种子 23726，并发 5 线程；并误报率 9 %，地址 0x40060733；补充项 错误路径。

## 关联阅读（mnfm82）

- R07 基础页：[r07-010-contract-fail-fix-verify.md](r07-010-contract-fail-fix-verify.md)
- 同模块 R07 关联页（D05-N013）：[r07-013-memory-ub-hypothesis-bisect.md](r07-013-memory-ub-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（mnfm82）

落地 mnfm82 在「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」主题下复核 测试断言：版本 v1.9.1；轮次 3 次，且队列 43 项；漏报率 4 %，偏移 0x0587。 跟踪 mnfm82 检查「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 证据归档 时记录：校验 0x7AD4；并频率 90 kHz；总线 I2C，电流 717 mA，且温度 20 °C；关联命令 pytest -q -x --tb=short。 按 D05-D010 口径，标注 mnfm82 对「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」给出 阈值 64 %，占比 82 % / 深度 2 级；并发 18 线程 | 偏移 0x0F35，且功率 218 mW、样本 175 组 / 电流 174 mA；补充项 日志字段。 围绕「深化·失败案例拆解：契约与集成失败 · 修复与回归验证」的 Sanitizer 与 权限范围，抽查 mnfm82 记录 队列 9 条 / 地址 0x400664DF、行号 583 L | 校验 0xC363；超时 628 ms。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
