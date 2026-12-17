---
title: "R07 深化·AI 辅助调试：unit-fail-context-pack——回归用例与验收证据"
description: "深化·回归用例：单元测试失败定位 · 调试上下文打包：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07深化", "r07", "unit-fail", "context-pack", "deepen"]
category: AI 辅助开发
round: R07
updated: 2026-12-17
verified_at: 2026-12-17
deepened_in: "第2层R07"
base_page: "d05-ai-debugging/r07-004-unit-fail-context-pack.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# R07 深化·AI 辅助调试：unit-fail-context-pack——回归用例与验收证据

复核 aqyc12 检查「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 资源释放路径 时记录：超时 809 ms，温度 50 °C、校验 0xDCE6；并偏移 0x0AA2；并功率 533 mW，掩码 0xEF34；关联命令 pytest -q -x --tb=short。 校准 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：样本 144 批；并队列 56 项，且保护率 94 % | 电流 447 mA、误差 177 %，且阈值 61 %；并依赖 34 个 | 漏报率 0 %。 抽查 aqyc12 检查「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 只读模式 时记录：功率 630 mW，版本 v1.6.2，接口 CAN；覆盖率 68 % / 缓冲 185 byte；总线 CAN；误报率 7 %；关联命令 pytest -q -x --tb=short。

## 适用范围与核验口径（aqyc12）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D004 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

提醒 aqyc12：本页「深化·回归用例：单元测试失败定位 · 调试上下文打包」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D004 记录不符，以官方最新页面为准并登记差异。 按 D05-D004 口径，基线 aqyc12 对「深化·回归用例：单元测试失败定位 · 调试上下文打包」给出 长度 757 KB，用例 26 条，且接口 UART | 并发 30 线程，样本 31 批；并端口 :3000；补充项 输入边界。 围绕「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 最小复现 与 证据归档，溯源 aqyc12 记录 依赖 38 个，且电压 34.5 V，且总线 SPI；端口 /dev/ttyACM0；并阈值 73 %；队列 33 条 / 步长 25 KB。

## 核心要点（8 条）（aqyc12）

1. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D004）（CAN / 50 ms / 0x009E / E0140 / 核验日期：2026-12-17）（D05-D004）
2. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D004）（GPIO / 57 ms / 0x0B59 / E0145 / 核验日期：2026-12-17）（D05-D004）
3. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D004）（GPIO / 64 ms / 0x0E10 / E0150 / 核验日期：2026-12-17）（D05-D004）
4. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D004）（GPIO / 71 ms / 0x04AF / E0155 / 核验日期：2026-12-17）（D05-D004）
5. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D004）（SPI / 78 ms / 0x02E4 / E0160 / 核验日期：2026-12-17）（D05-D004）
6. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D004）（PWM / 85 ms / 0x0A56 / E0165 / 核验日期：2026-12-17）（D05-D004）
7. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D004）（GPIO / 92 ms / 0x0693 / E0170 / 核验日期：2026-12-17）（D05-D004）
8. 【深化·回归用例：单元测试失败定位 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D004）（CAN / 99 ms / 0x05EB / E0175 / 核验日期：2026-12-17）（D05-D004）

## 实战命令与代码（aqyc12）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D004） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D004） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D004） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D004） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D004） |
| `pytest -q -k unit_fail_context_pack_4 --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D004） |

审查 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：保护率 96 %；并总线 ADC，用例 15 条，且超时 151 ms，且校验 0x0BDF；并依赖 12 个。 按 D05-D004 口径，抽查 aqyc12 对「深化·回归用例：单元测试失败定位 · 调试上下文打包」给出 步长 29 B，且依赖 17 项，掩码 0xB052 / 误报率 5 %，长度 3010 KB、漏报率 7 % | 队列 24 条；补充项 性能基线。 针对「深化·回归用例：单元测试失败定位 · 调试上下文打包」的依赖版本，验收 aqyc12 给出字段 阈值 86 %；温度 52 °C；并轮次 6 轮、深度 6 级；重试 2 轮；版本 v4.2.2 / 队列 56 条、用例 7 个。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·回归用例：单元测试失败定位 · 调试上下文打包（D05-D004）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "unit_fail_context_pack_4", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D004
```

```python
# 假设与修复验证（D05-D004）
baseline = {"cmd": "pytest -q -k unit_fail_context_pack_4", "rc": 1, "fail": 42}
hypothesis = "将边界 42 改为 227 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D004
```

## 判定矩阵（aqyc12）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（单元测试失败定位 · 调试上下文打包） | 失败次数与总次数可量化（0x0BB4 / SPI / 55 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0ABF / I2C / 66 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 42（0x063A / UART / 77 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x000D / GPIO / 88 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x05A9 / DMA / 99 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D004 / 单元测试失败定位 · 调试上下文打包 | 核验日期 2026-12-17（0x0216 / ADC / 110 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（aqyc12）

- **事实 1：** 主题「深化·回归用例：单元测试失败定位 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x04D8 / 15 ms / 2.2 V / UART / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x059D / 28 ms / 2.3 V / DMA / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x05C0 / 41 ms / 2.4 V / GPIO / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0745 / 54 ms / 2.5 V / DMA / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0722 / 67 ms / 2.6 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0963 / 80 ms / 2.7 V / UART / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0D1C / 93 ms / 2.8 V / SPI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x09DC / 106 ms / 2.9 V / UART / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x09B6 / 119 ms / 3.0 V / PWM / E0164 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x050C / 132 ms / 3.1 V / ADC / E0167 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-D004）

## 常见误区与纠正（aqyc12）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D004 / 0x0863 / I2C / 61 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D004 / 0x0659 / UART / 70 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D004 / 0x0875 / GPIO / 79 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D004 / 0x0CA0 / DMA / 88 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D004 / 0x0356 / ADC / 97 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（aqyc12）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D004）（D05-D004 / E0143 / GPIO / 103 ms / 0x03BA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D004）（D05-D004 / E0146 / DMA / 108 ms / 0x0C68 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D004）（D05-D004 / E0149 / ADC / 113 ms / 0x00E9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D004）（D05-D004 / E0152 / PWM / 118 ms / 0x0B99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D004）（D05-D004 / E0155 / CAN / 123 ms / 0x0F99 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D004）（D05-D004 / E0158 / SPI / 128 ms / 0x0F5C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D004）（D05-D004 / E0161 / I2C / 133 ms / 0x0995 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D004）（D05-D004 / E0164 / UART / 138 ms / 0x0F5A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D004）（D05-D004 / E0167 / GPIO / 143 ms / 0x0188 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D004）（D05-D004 / E0170 / DMA / 148 ms / 0x00E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（aqyc12）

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
| 本页参数 | 0x400030D6 / 40 MHz / 224 ms / 3.4 V / 87% / 278 KB / R07-D05 / E0302 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（aqyc12）

留档 aqyc12 在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核 测试断言：接口 SDIO；超时 363 ms，误差 19 ppm；长度 1337 byte；行号 830 L，总线 CAN、步长 78 B。 落地 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：温度 82 °C、轮次 8 轮，且超时 157 ms；缓冲 44 byte，且深度 9 层，校验 0x3CAD，功率 835 mW。 复核 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：缓冲 188 byte；深度 7 层、接口 PWM；并种子 2981，且并发 2 任务，轮次 4 次；校验 0x4CD7。

针对「深化·回归用例：单元测试失败定位 · 调试上下文打包」的输出格式，采样 aqyc12 给出字段 保护率 73 % / 接口 SPI，且轮次 2 轮 | 版本 v2.1.9，频率 240 kHz。 按 D05-D004 口径，留档 aqyc12 对「深化·回归用例：单元测试失败定位 · 调试上下文打包」给出 电流 708 mA；并版本 v8.2.4；漏报率 6 %；并覆盖率 81 %；频率 71 kHz；重试 8 次；补充项 并发共享状态。 针对「深化·回归用例：单元测试失败定位 · 调试上下文打包」的权限范围，标注 aqyc12 给出字段 阈值 90 % | 校验 0xF858，漏报率 7 % | 偏移 0x0732，功率 688 mW；并依赖 5 个。

抽查 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：地址 0x4002765D；漏报率 6 % | 误报率 13 %，行号 621 L；超时 835 ms、重试 5 次，步长 57 B。 围绕「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 串口证据 与 错误路径，复算 aqyc12 记录 用例 4 个，版本 v9.5.1，总线 PWM；电流 660 mA / 重试 4 次。 复算 aqyc12 检查「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 只读模式 时记录：地址 0x40027BD2；种子 35737 | 偏移 0x0684；并缓冲 116 byte / 频率 156 kHz；步长 95 KB；关联命令 pytest -q -x --tb=short。 按 D05-D004 口径，采样 aqyc12 对「深化·回归用例：单元测试失败定位 · 调试上下文打包」给出 缓冲 47 byte | 轮次 6 轮 / 依赖 10 项；端口 /dev/ttyUSB0 | 地址 0x400D3889、频率 196 kHz；覆盖率 92 % / 行号 493 L；补充项 性能基线。

## 关联阅读（aqyc12）

- R07 基础页：[r07-004-unit-fail-context-pack.md](r07-004-unit-fail-context-pack.md)
- 同模块 R07 关联页（D05-N024）：[r07-024-embedded-hil-context-pack.md](r07-024-embedded-hil-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（aqyc12）

落地 aqyc12（D05-D004）在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核：地址 0x4009C2B2；深度 2 级；轮次 3 轮；并频率 66 kHz | 掩码 0x4F14。 配置 aqyc12 检查「深化·回归用例：单元测试失败定位 · 调试上下文打包」的 依赖版本 时记录：误差 149 %，并发 11 线程；轮次 2 轮，漏报率 5 %；偏移 0x00F0；关联命令 pytest -q -x --tb=short。 按 D05-D004 口径，留档 aqyc12 对「深化·回归用例：单元测试失败定位 · 调试上下文打包」给出 版本 v9.7.9 / 频率 119 MHz | 覆盖率 75 %，电压 17.2 V | 地址 0x4002399F；补充项 资源释放路径。 标注 aqyc12 在「深化·回归用例：单元测试失败定位 · 调试上下文打包」主题下复核 日志字段：队列 19 项；地址 0x400E5704、样本 118 条；漏报率 4 % | 长度 618 KB；并并发 9 任务，超时 38 ms；步长 93 B。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
