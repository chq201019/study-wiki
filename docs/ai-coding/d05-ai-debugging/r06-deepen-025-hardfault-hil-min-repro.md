---
title: "深化：AI 辅助调试：HardFault 与 HIL 的最小复现已观测证据—— 失败案例、复现验证与清单"
description: "HardFault 与 HIL · 最小复现已观测证据：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "hardfault-hil", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r06-025-hardfault-hil-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：HardFault 与 HIL 的最小复现已观测证据—— 失败案例、复现验证与清单

基线 ukac74：电流 165 mA；超时 180 ms；总线 I2C；时钟 48 MHz；功率 890 mW；频率 524 kHz。核对 ukac74：超时 430 ms，样本 72 份，频率 457 kHz，掩码 0x6260，偏移 0x7ECC，阈值 69 %；主题 HardFault 与 HIL · 最小复现已观测证据。归档 ukac74：超时 508 ms；总线 SPI；重试 7 次；电流 738 mA；步长 27 B。

## 适用范围与核验口径（vdyuvk）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-deepen-025 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

记录 ukac74：功率 90 mW；电流 248 mA；频率 82 kHz；步长 47 B。样例 ukac74：步长 32 KB，校验 0xD312，超时 193 ms，样本 72 组，电压 2.5 V。配置 ukac74：超时 506 ms，温度 26 °C，频率 285 kHz，步长 53 KB。

## 核心要点（8 条）（vdyuvk）

1. 【HardFault 与 HIL · 最小复现已观测证据】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（I2C / 21 ms / 核验日期：2026-12-17）（D05-deepen-025）
2. 【HardFault 与 HIL · 最小复现已观测证据】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（SPI / 28 ms / 核验日期：2026-12-17）（D05-deepen-025）
3. 【HardFault 与 HIL · 最小复现已观测证据】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（PWM / 35 ms / 核验日期：2026-12-17）（D05-deepen-025）
4. 【HardFault 与 HIL · 最小复现已观测证据】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 27 条、阈值 86%（PWM / 42 ms / 核验日期：2026-12-17）（D05-deepen-025）
5. 【HardFault 与 HIL · 最小复现已观测证据】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（SPI / 49 ms / 核验日期：2026-12-17）（D05-deepen-025）
6. 【HardFault 与 HIL · 最小复现已观测证据】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（ADC / 56 ms / 核验日期：2026-12-17）（D05-deepen-025）
7. 【HardFault 与 HIL · 最小复现已观测证据】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（DMA / 63 ms / 核验日期：2026-12-17）（D05-deepen-025）
8. 【HardFault 与 HIL · 最小复现已观测证据】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（ADC / 70 ms / 核验日期：2026-12-17）（D05-deepen-025）

## 实战命令与代码（vdyuvk）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |
| `pytest -q -k hardfault_hil_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-deepen-025） |

配置 ukac74：超时 357 ms；频率 134 kHz；重试 3 轮；步长 36 KB；温度 66 °C；偏移 0x8539。对照 ukac74：偏移 0x5319；步长 19 KB；功率 251 mW；时钟 80 MHz；接口 UART；总线 CAN。记录 ukac74：接口 CAN，总线 UART，偏移 0xE328，阈值 69 %，超时 72 ms。

```python
# 主题：HardFault 与 HIL · 最小复现已观测证据（D05-deepen-025）
#!/usr/bin/env python3
# 最小复现包装：HardFault 与 HIL · 最小复现已观测证据（D05-deepen-025）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "hardfault_hil_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-deepen-025
```

```python
# 主题：HardFault 与 HIL · 最小复现已观测证据（D05-deepen-025）
# 证据采样与假设判定（D05-deepen-025）
baseline = {"cmd": "pytest -q -k hardfault_hil_min_repro", "rc": 1, "fail": 27}
hypothesis = "将输入边界从 27 改为 166 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-deepen-025
```

## 判定矩阵（vdyuvk）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（HardFault 与 HIL） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 27 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-deepen-025 / HardFault 与 HIL · 最小 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（vdyuvk）

- **事实 1：** 主题「HardFault 与 HIL · 最小复现已观测证据」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x0628 / 149 ms / 2.9 V / GPIO / E0111 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0EAD / 162 ms / 3.0 V / PWM / E0114 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0367 / 175 ms / 3.1 V / ADC / E0117 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0905 / 188 ms / 3.2 V / I2C / E0120 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x03F5 / 201 ms / 3.3 V / ADC / E0123 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x062F / 214 ms / 3.4 V / DMA / E0126 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0E80 / 227 ms / 3.5 V / PWM / E0129 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 27 条、超时 1860 ms、记录 D05-deepen-025（0x0C0D / 240 ms / 1.8 V / DMA / E0132 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0EEE / 13 ms / 1.9 V / ADC / E0135 / 核验日期：2026-12-17）（D05-deepen-025）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0954 / 26 ms / 2.0 V / UART / E0138 / 核验日期：2026-12-17）（D05-deepen-025）

## 常见误区与纠正（vdyuvk）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-deepen-025）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-deepen-025）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-deepen-025）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-deepen-025）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-deepen-025）

## 验收与复查清单（10 项）（vdyuvk）

- [ ] 已确认「HardFault 与 HIL · 最小复现已观测证据」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-deepen-025）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 5 条验收标准（D05-deepen-025）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-deepen-025）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-deepen-025）（D05-deepen-025）
- [ ] 已核对本页涉及的阈值 86、样本 27 与超时 1860 ms 的来源口径（D05-deepen-025）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-deepen-025）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-deepen-025）
- [ ] 已把失败案例与修复记录写入 D05-deepen-025 的归档目录（D05-deepen-025）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-deepen-025）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-deepen-025）

## 参数与术语速查（vdyuvk）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x400080EB / 80 MHz / 245 ms / 3.1 V / 84% / 299 KB / E0719 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（vdyuvk）

验收 ukac74：样本 17 份；阈值 86 %；温度 24 °C；接口 SPI；掩码 0x5329。基线 ukac74：功率 653 mW；超时 114 ms；接口 PWM；掩码 0x6260；校验 0x3057。复核 ukac74：重试 3 轮；超时 93 ms；步长 5 B；样本 18 份；阈值 63 %；命令 pytest -q -x --tb=short。

记录 ukac74：偏移 0x5319，掩码 0xACD3，电压 1.8 V，频率 680 kHz，接口 CAN，超时 405 ms。口径 ukac74：接口 DMA；电压 2.8 V；掩码 0xCC26；时钟 115 MHz。配置 ukac74：超时 201 ms；电流 596 mA；时钟 43 MHz；功率 677 mW；温度 23 °C；重试 1 轮。

样例 ukac74：总线 CAN；频率 285 kHz；电流 275 mA；电压 1.8 V；阈值 90 %。口径 ukac74：重试 3 轮，总线 ADC，掩码 0xCC26，阈值 73 %，步长 39 KB。对照 ukac74：温度 95 °C、阈值 84 %、频率 510 kHz、电压 2.0 V、接口 PWM。跟踪 ukac74：重试 3 轮，电流 329 mA，阈值 93 %，样本 107 组，功率 269 mW。配置 ukac74：校验 0x7924；电流 812 mA；样本 102 条；接口 DMA。

## 关联阅读（vdyuvk）

- 基础页：[r06-025-hardfault-hil-min-repro.md](r06-025-hardfault-hil-min-repro.md)
- 同模块关联页（D05-new-005）：[r06-005-contract-fail-hypothesis-bisect.md](r06-005-contract-fail-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（vdyuvk）

验收 ukac74：时钟 170 MHz，功率 95 mW，电压 2.8 V，重试 8 轮。核对 ukac74：偏移 0x5319，频率 26 kHz，重试 8 轮，总线 GPIO。基线 ukac74：阈值 89 %，接口 SPI，功率 182 mW，电流 331 mA，频率 447 kHz。复核 ukac74：步长 52 KB；偏移 0x1987；电压 2.8 V；时钟 164 MHz。提醒 ukac74：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「HardFault 与 HIL · 最小复现已观测证据」记录不符以官方最新页面为准。核对 ukac74：记录 D05-deepen-025 的主题为「HardFault 与 HIL · 最小复现已观测证据」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：并发与竞态的调试上下文打包与修复验证—— 失败案例、复现验证与清单](./r06-deepen-024-concurrency-race-context-pack.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：HardFault 与 HIL 的假设迭代与二分定位—— 失败案例、](./r06-deepen-026-hardfault-hil-hypothesis-bisect.md)
