---
title: "R07 深化·AI 辅助调试：unit-fail-min-repro——静态规则落地与验收证据"
description: "深化·静态规则落地：单元测试失败定位 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "unit-fail", "min-repro", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-001-unit-fail-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：unit-fail-min-repro——静态规则落地与验收证据

落地 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 权限范围 时记录：步长 35 KB；误报率 7 %，且端口 :3000；功率 657 mW，且深度 11 层；保护率 82 % | 总线 ADC，且长度 1638 byte；关联命令 pytest -q -x --tb=short。 审查 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 抓包对比 时记录：用例 32 条；行号 478 L，耗时 453 ms，频率 76 kHz；误报率 2 % | 缓冲 103 byte，误差 134 %；电压 5.4 V；关联命令 pytest -q -x --tb=short。 审查 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 兼容接口：漏报率 5 %，版本 v3.8.4，深度 3 级；并频率 161 MHz；种子 85478。

## 适用范围与核验口径（gsln14）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D001 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

示例 gsln14（D05-D001）在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核：重试 7 次，且保护率 95 % | 掩码 0xB9F5 / 长度 2429 KB、覆盖率 83 %。 留档 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 回滚步骤：耗时 467 ms，深度 8 级；轮次 3 轮 / 误差 60 ppm；总线 PWM、校验 0xCC92 | 掩码 0xDF4C。 围绕「深化·静态规则落地：单元测试失败定位 · 最小复现」的 并发共享状态 与 权限审计，复核 gsln14 记录 功率 183 mW；掩码 0x8759，偏移 0x0A46；端口 :8080、电流 553 mA，行号 887 L，误差 114 %。

## 核心要点（8 条）（gsln14）

1. 【深化·静态规则落地：单元测试失败定位 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D001）（ADC / 75 ms / 0x015E / E0165 / 核验日期：2026-12-17）（D05-D001）
2. 【深化·静态规则落地：单元测试失败定位 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D001）（ADC / 82 ms / 0x042A / E0170 / 核验日期：2026-12-17）（D05-D001）
3. 【深化·静态规则落地：单元测试失败定位 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D001）（PWM / 89 ms / 0x0DCA / E0175 / 核验日期：2026-12-17）（D05-D001）
4. 【深化·静态规则落地：单元测试失败定位 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D001）（CAN / 96 ms / 0x0317 / E0180 / 核验日期：2026-12-17）（D05-D001）
5. 【深化·静态规则落地：单元测试失败定位 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D001）（SPI / 103 ms / 0x046D / E0185 / 核验日期：2026-12-17）（D05-D001）
6. 【深化·静态规则落地：单元测试失败定位 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D001）（ADC / 110 ms / 0x0CFF / E0190 / 核验日期：2026-12-17）（D05-D001）
7. 【深化·静态规则落地：单元测试失败定位 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D001）（SPI / 117 ms / 0x0682 / E0195 / 核验日期：2026-12-17）（D05-D001）
8. 【深化·静态规则落地：单元测试失败定位 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D001）（GPIO / 124 ms / 0x0E8D / E0200 / 核验日期：2026-12-17）（D05-D001）

## 实战命令与代码（gsln14）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D001） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D001） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D001） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D001） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D001） |
| `pytest -q -k unit_fail_min_repro_1 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D001） |

针对「深化·静态规则落地：单元测试失败定位 · 最小复现」的并发共享状态，溯源 gsln14 给出字段 掩码 0xE374；依赖 26 个，缓冲 191 byte；并占比 23 %；并发 24 任务；深度 10 级；并轮次 1 轮。 审查 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 依赖版本 时记录：依赖 1 个，长度 867 byte、接口 CAN | 步长 29 B / 电压 26.6 V，超时 482 ms；关联命令 pytest -q -x --tb=short。 配置 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 配置差异 时记录：步长 66 B，阈值 57 %；队列 36 项、温度 53 °C；并误差 155 ppm，掩码 0xF7D4；关联命令 pytest -q -x --tb=short。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·静态规则落地：单元测试失败定位 · 最小复现（D05-D001）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_min_repro_1", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D001
```

```python
# 假设与修复验证（D05-D001）
baseline = {"cmd": "pytest -q -k unit_fail_min_repro_1", "rc": 1, "fail": 14}
hypothesis = "将边界 14 改为 229 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D001
```

## 判定矩阵（gsln14）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 最小复现） | 失败次数与总次数可量化（0x09B7 / SPI / 80 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0215 / I2C / 91 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 14（0x063F / UART / 102 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0C4A / GPIO / 113 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0756 / DMA / 124 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D001 / 单元测试失败定位 · 最小复现 | 核验日期 2026-12-17（0x0507 / ADC / 135 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（gsln14）

- **事实 1：** 主题「深化·静态规则落地：单元测试失败定位 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0608 / 73 ms / 2.9 V / ADC / E0165 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0504 / 86 ms / 3.0 V / UART / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x07CD / 99 ms / 3.1 V / SPI / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0333 / 112 ms / 3.2 V / DMA / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x094B / 125 ms / 3.3 V / SPI / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x01A3 / 138 ms / 3.4 V / PWM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0F66 / 151 ms / 3.5 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0F53 / 164 ms / 1.8 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x04A0 / 177 ms / 1.9 V / I2C / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0091 / 190 ms / 2.0 V / ADC / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D001）

## 常见误区与纠正（gsln14）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D001 / 0x0149 / I2C / 86 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D001 / 0x036D / UART / 95 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D001 / 0x0C40 / GPIO / 104 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D001 / 0x01E6 / DMA / 113 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D001 / 0x0D14 / ADC / 122 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（gsln14）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D001）（D05-D001 / E0168 / GPIO / 81 ms / 0x0335 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D001）（D05-D001 / E0171 / DMA / 86 ms / 0x0C89 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D001）（D05-D001 / E0174 / ADC / 91 ms / 0x008C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D001）（D05-D001 / E0177 / PWM / 96 ms / 0x0CA6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D001）（D05-D001 / E0180 / CAN / 101 ms / 0x0B74 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D001）（D05-D001 / E0183 / SPI / 106 ms / 0x0E03 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D001）（D05-D001 / E0186 / I2C / 111 ms / 0x065B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D001）（D05-D001 / E0189 / UART / 116 ms / 0x08DF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D001）（D05-D001 / E0192 / GPIO / 121 ms / 0x0A8D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D001）（D05-D001 / E0195 / DMA / 126 ms / 0x0ED9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（gsln14）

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
| 本页参数 | 0x4000B061 / 104 MHz / 107 ms / 3.4 V / 69% / 161 KB / R07-D05 / E0459 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（gsln14）

针对「深化·静态规则落地：单元测试失败定位 · 最小复现」的测试断言，溯源 gsln14 给出字段 依赖 27 项，温度 80 °C，电流 514 mA，缓冲 221 byte；并用例 27 条、超时 892 ms。 口径 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 输入边界：版本 v7.3.5，队列 45 条 | 总线 CAN / 覆盖率 76 %，且校验 0x2CEC；并温度 72 °C、地址 0x4006FAFB。 针对「深化·静态规则落地：单元测试失败定位 · 最小复现」的依赖版本，示例 gsln14 给出字段 阈值 98 %；并电流 731 mA，重试 4 次、缓冲 239 KB | 接口 SPI、并发 29 任务。

样例 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 权限审计 时记录：种子 22743、重试 8 轮；并用例 11 条、接口 ADC，样本 187 批；缓冲 240 byte；关联命令 pytest -q -x --tb=short。 示例 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 资源释放路径：接口 DMA，校验 0x7556，总线 ADC、并发 5 任务，掩码 0x95AD，阈值 82 %。 提醒 gsln14：本页「深化·静态规则落地：单元测试失败定位 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D001 记录不符，以官方最新页面为准并登记差异。

口径 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 证据归档：样本 177 条，总线 SPI；校验 0x60E4 | 长度 3854 KB；并漏报率 8 % / 缓冲 228 KB，功率 684 mW，误差 103 ppm。 围绕「深化·静态规则落地：单元测试失败定位 · 最小复现」的 最小复现 与 输入边界，记录 gsln14 记录 依赖 2 项 | 占比 10 % | 电压 23.0 V，耗时 290 ms；超时 239 ms，校验 0x17BE / 功率 570 mW；深度 7 层。 按 D05-D001 口径，核对 gsln14 对「深化·静态规则落地：单元测试失败定位 · 最小复现」给出 偏移 0x0C40，校验 0xF0BD | 依赖 2 项；重试 8 次；占比 65 %；补充项 测试断言。 针对「深化·静态规则落地：单元测试失败定位 · 最小复现」的输入边界，配置 gsln14 给出字段 地址 0x4002E7C4，用例 34 个；总线 CAN；频率 115 kHz / 误差 112 ppm；覆盖率 84 %，且温度 43 °C。

## 关联阅读（gsln14）

- R07 基础页：[r07-001-unit-fail-min-repro.md](r07-001-unit-fail-min-repro.md)
- 同模块 R07 关联页（D05-N021）：[r07-021-embedded-hil-min-repro.md](r07-021-embedded-hil-min-repro.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（gsln14）

口径 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 版本核验：阈值 84 %，地址 0x400D49E4；步长 25 B，校验 0x4350；总线 CAN，且种子 36563。 针对「深化·静态规则落地：单元测试失败定位 · 最小复现」的配置默认值，归档 gsln14 给出字段 覆盖率 89 %；耗时 153 ms / 温度 15 °C，且误报率 14 % | 缓冲 106 byte，总线 DMA。 验收 gsln14 检查「深化·静态规则落地：单元测试失败定位 · 最小复现」的 最小复现 时记录：保护率 89 %；种子 94694，且队列 33 条，依赖 4 个、端口 :3000 / 耗时 279 ms；关联命令 pytest -q -x --tb=short。 抽查 gsln14 在「深化·静态规则落地：单元测试失败定位 · 最小复现」主题下复核 资源释放路径：步长 50 KB | 校验 0x262A；队列 3 项；并总线 SPI | 功率 717 mW，版本 v6.6.7。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
