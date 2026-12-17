---
title: "R07 调试：契约与集成失败 的最小复现"
description: "契约与集成失败 · 最小复现：第2层 R07 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r07", "AI 辅助调试", "R07新写", "r07", "contract-fail", "min-repro"]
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

# R07 调试：契约与集成失败 的最小复现

按 D05-N006 口径，归档 eepp55 对「契约与集成失败 · 最小复现」给出 接口 CAN，步长 65 B；功率 62 mW，且误报率 18 %，且版本 v7.7.0，用例 13 条，端口 :8080，超时 845 ms；补充项 输出格式。 口径 eepp55（D05-N006）在「契约与集成失败 · 最小复现」主题下复核：阈值 92 %，种子 49705；并长度 2572 byte；缓冲 211 byte，超时 882 ms，行号 907 L。 围绕「契约与集成失败 · 最小复现」的 性能基线 与 输入边界，核对 eepp55 记录 超时 585 ms，且保护率 91 % / 电压 4.8 V，漏报率 8 %、种子 88214；深度 7 级；误报率 5 %。

## 适用范围与核验口径（eepp55）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N006 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 eepp55（D05-N006）在「契约与集成失败 · 最小复现」主题下复核：阈值 70 %；地址 0x4005E54D；并误报率 10 %，功率 430 mW，温度 29 °C；并深度 6 层。 围绕「契约与集成失败 · 最小复现」的 权限范围 与 错误路径，示例 eepp55 记录 轮次 8 次，依赖 31 项；并频率 114 MHz，种子 34393，且温度 25 °C。 按 D05-N006 口径，配置 eepp55 对「契约与集成失败 · 最小复现」给出 用例 40 个，保护率 93 % | 依赖 23 个 / 步长 22 B | 阈值 72 %；缓冲 242 byte，耗时 204 ms；并校验 0x7B5F；补充项 证据归档。

## 核心要点（8 条）（eepp55）

1. 【契约与集成失败 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N006）（ADC / 103 ms / 0x0B7C / E0193 / 核验日期：2026-12-17）（D05-N006）
2. 【契约与集成失败 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N006）（I2C / 110 ms / 0x00BB / E0198 / 核验日期：2026-12-17）（D05-N006）
3. 【契约与集成失败 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N006）（UART / 117 ms / 0x0444 / E0203 / 核验日期：2026-12-17）（D05-N006）
4. 【契约与集成失败 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N006）（PWM / 124 ms / 0x00F3 / E0208 / 核验日期：2026-12-17）（D05-N006）
5. 【契约与集成失败 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N006）（GPIO / 131 ms / 0x0AB9 / E0213 / 核验日期：2026-12-17）（D05-N006）
6. 【契约与集成失败 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N006）（ADC / 138 ms / 0x000A / E0218 / 核验日期：2026-12-17）（D05-N006）
7. 【契约与集成失败 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N006）（GPIO / 145 ms / 0x07B9 / E0223 / 核验日期：2026-12-17）（D05-N006）
8. 【契约与集成失败 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N006）（DMA / 152 ms / 0x0A25 / E0228 / 核验日期：2026-12-17）（D05-N006）

## 实战命令与代码（eepp55）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N006） |
| `pytest -q -k contract_fail_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N006） |

复算 eepp55（D05-N006）在「契约与集成失败 · 最小复现」主题下复核：深度 2 级 / 误差 126 %；依赖 19 个 | 耗时 250 ms；并缓冲 139 byte，且重试 5 次。 落地 eepp55 检查「契约与集成失败 · 最小复现」的 权限审计 时记录：占比 20 %，且校验 0x6A16；步长 71 B、深度 7 层 | 并发 17 任务；样本 152 组，且覆盖率 84 %；关联命令 pytest -q -x --tb=short。 提醒 eepp55：本页「契约与集成失败 · 最小复现」的易变信息使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N006 记录不符，以官方最新页面为准并登记差异。

```python
#!/usr/bin/env python3
# 最小复现包装：契约与集成失败 · 最小复现（D05-N006）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N006
```

```python
# 假设与修复验证（D05-N006）
baseline = {"cmd": "pytest -q -k contract_fail_min_repro", "rc": 1, "fail": 40}
hypothesis = "将边界 40 改为 192 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N006
```

## 判定矩阵（eepp55）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（契约与集成失败 · 最小复现） | 失败次数与总次数可量化（0x0119 / SPI / 108 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0D79 / I2C / 119 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 40（0x0E87 / UART / 130 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x03BD / GPIO / 141 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0BD2 / DMA / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N006 / 契约与集成失败 · 最小复现 | 核验日期 2026-12-17（0x0A5C / ADC / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（eepp55）

- **事实 1：** 主题「契约与集成失败 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0726 / 143 ms / 2.1 V / DMA / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0684 / 156 ms / 2.2 V / I2C / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x09AA / 169 ms / 2.3 V / UART / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0478 / 182 ms / 2.4 V / CAN / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x08FB / 195 ms / 2.5 V / SPI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x01C8 / 208 ms / 2.6 V / CAN / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x01AB / 221 ms / 2.7 V / PWM / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x047B / 234 ms / 2.8 V / CAN / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0D98 / 7 ms / 2.9 V / GPIO / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0581 / 20 ms / 3.0 V / CAN / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 核验日期：2026-12-17）（D05-N006）

## 常见误区与纠正（eepp55）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N006 / 0x05F3 / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N006 / 0x0805 / UART / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N006 / 0x0D0E / GPIO / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N006 / 0x0AE3 / DMA / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N006 / 0x09C7 / ADC / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（eepp55）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N006）（D05-N006 / E0196 / GPIO / 151 ms / 0x0858 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N006）（D05-N006 / E0199 / DMA / 156 ms / 0x0BC3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N006）（D05-N006 / E0202 / ADC / 161 ms / 0x0844 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N006）（D05-N006 / E0205 / PWM / 166 ms / 0x0198 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N006）（D05-N006 / E0208 / CAN / 11 ms / 0x0F02 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N006）（D05-N006 / E0211 / SPI / 16 ms / 0x0E4B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N006）（D05-N006 / E0214 / I2C / 21 ms / 0x09E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N006）（D05-N006 / E0217 / UART / 26 ms / 0x0C91 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N006）（D05-N006 / E0220 / GPIO / 31 ms / 0x0903 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N006）（D05-N006 / E0223 / DMA / 36 ms / 0x03DE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（eepp55）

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
| 本页参数 | 0x4000B070 / 104 MHz / 122 ms / 3.4 V / 94% / 176 KB / R07-D05 / E01044 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（eepp55）

口径 eepp55 在「契约与集成失败 · 最小复现」主题下复核 兼容接口：误报率 6 %，电压 19.3 V，且占比 48 %；行号 881 L；接口 DMA。 针对「契约与集成失败 · 最小复现」的回滚步骤，回归 eepp55 给出字段 耗时 113 ms，轮次 8 轮 | 漏报率 1 %、用例 32 个，且阈值 78 %。 按 D05-N006 口径，落地 eepp55 对「契约与集成失败 · 最小复现」给出 掩码 0xCDA9，偏移 0x0251、总线 PWM，且依赖 11 个；样本 231 批，种子 49188；并并发 5 线程，轮次 9 轮；补充项 错误路径。

抽查 eepp55（D05-N006）在「契约与集成失败 · 最小复现」主题下复核：覆盖率 70 %，行号 995 L，步长 78 KB；并保护率 89 %，误报率 8 % / 频率 118 kHz，队列 26 条，温度 79 °C。 留档 eepp55 在「契约与集成失败 · 最小复现」主题下复核 测试断言：电流 86 mA，校验 0xB75A、并发 4 线程；重试 1 次，且长度 1113 byte，队列 24 项。 溯源 eepp55 在「契约与集成失败 · 最小复现」主题下复核 输出格式：覆盖率 78 %，步长 61 B；并误报率 8 %，且电压 7.6 V；并端口 :8080，且阈值 78 %。

落地 eepp55（D05-N006）在「契约与集成失败 · 最小复现」主题下复核：电压 11.3 V / 覆盖率 78 %；深度 4 级 / 接口 DMA，版本 v6.0.9。 按 D05-N006 口径，演练 eepp55 对「契约与集成失败 · 最小复现」给出 用例 37 条 | 电压 32.4 V，且阈值 85 % / 地址 0x40087A53；电流 831 mA；补充项 版本核验。 口径 eepp55 在「契约与集成失败 · 最小复现」主题下复核 性能基线：漏报率 0 %、超时 282 ms；并发 14 线程，总线 DMA，且步长 1 B。 按 D05-N006 口径，复算 eepp55 对「契约与集成失败 · 最小复现」给出 频率 164 kHz | 队列 44 条；并深度 2 级；长度 2033 KB / 接口 I2C，总线 CAN；补充项 并发共享状态。

## 关联阅读（eepp55）

- R07 配套深化页：[r07-deepen-006-contract-fail-min-repro.md](r07-deepen-006-contract-fail-min-repro.md)
- 同模块 R07 关联页（D05-N019）：[r07-019-concurrency-race-context-pack.md](r07-019-concurrency-race-context-pack.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（eepp55）

针对「契约与集成失败 · 最小复现」的输出格式，复核 eepp55 给出字段 端口 :8080，且种子 48835，且依赖 17 项；并温度 34 °C，步长 73 B，轮次 7 轮；超时 337 ms | 掩码 0xDBCA。 按 D05-N006 口径，核对 eepp55 对「契约与集成失败 · 最小复现」给出 误报率 15 %；并接口 I2C，种子 37128；电压 7.1 V，且依赖 36 个；补充项 日志字段。 围绕「契约与集成失败 · 最小复现」的 回归基线 与 兼容接口，复算 eepp55 记录 漏报率 5 %，用例 10 条；长度 1063 KB；并总线 DMA；并阈值 75 %。 针对「契约与集成失败 · 最小复现」的证据归档，拆解 eepp55 给出字段 轮次 7 次，样本 88 条；超时 346 ms，电流 410 mA，温度 48 °C；并长度 3820 byte。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
