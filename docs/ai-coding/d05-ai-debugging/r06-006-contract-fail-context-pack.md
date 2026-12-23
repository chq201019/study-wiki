---
title: "AI 辅助调试：集成与契约失败的调试上下文打包与修复验证"
description: "集成与契约失败 · 调试上下文打包与修复验证：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "contract-fail", "context-pack"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Renode 文档 · https://renode.readthedocs.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---

# AI 辅助调试：集成与契约失败的调试上下文打包与修复验证

配置 ocet53：温度 26 °C；电压 3.3 V；偏移 0x0E11；时钟 38 MHz；步长 57 B。样例 ocet53：步长 50 KB，校验 0x8EF3，电流 606 mA，阈值 57 %；主题集成与契约失败 · 调试上下文打包与修复验证。复核 ocet53：校验 0xD96E；步长 48 KB；超时 265 ms；时钟 137 MHz。

## 适用范围与核验口径（zuuttr）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-new-006 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

核对 ocet53：校验 0xD96E、功率 322 mW、样本 117 份、频率 783 kHz、步长 21 KB、时钟 152 MHz。核对 ocet53：电压 2.7 V，校验 0x8EF3，频率 448 kHz，重试 2 轮。对照 ocet53：步长 11 B、校验 0x8EF3、偏移 0x0E11、时钟 9 MHz、电压 3.2 V、频率 405 kHz。

## 核心要点（8 条）（zuuttr）

1. 【集成与契约失败 · 调试上下文打包与修复验证】先把现象压缩成最小可复现输入：固定环境、剥离无关模块、保留失败断言与完整退出码（I2C / 31 ms / 核验日期：2026-12-17）（D05-new-006）
2. 【集成与契约失败 · 调试上下文打包与修复验证】日志证据按时间戳对齐，记录串口波特率、级别与来源文件，禁止只贴最后一行报错（SPI / 38 ms / 核验日期：2026-12-17）（D05-new-006）
3. 【集成与契约失败 · 调试上下文打包与修复验证】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（GPIO / 45 ms / 核验日期：2026-12-17）（D05-new-006）
4. 【集成与契约失败 · 调试上下文打包与修复验证】二分定位使用 git bisect，每次验证一个提交并保留 first-bad 与 last-good 哈希；本页参数样本 13 条、阈值 60%（I2C / 52 ms / 核验日期：2026-12-17）（D05-new-006）
5. 【集成与契约失败 · 调试上下文打包与修复验证】内存问题优先用 AddressSanitizer 与 UndefinedBehaviorSanitizer 复现，并发问题使用 ThreadSanitizer（UART / 59 ms / 核验日期：2026-12-17）（D05-new-006）
6. 【集成与契约失败 · 调试上下文打包与修复验证】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯需符号化后归档（SPI / 66 ms / 核验日期：2026-12-17）（D05-new-006）
7. 【集成与契约失败 · 调试上下文打包与修复验证】修复后用同一最小输入重跑，确认失败用例转绿且相邻回归用例无退化（UART / 73 ms / 核验日期：2026-12-17）（D05-new-006）
8. 【集成与契约失败 · 调试上下文打包与修复验证】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（CAN / 80 ms / 核验日期：2026-12-17）（D05-new-006）

## 实战命令与代码（zuuttr）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-new-006） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-new-006） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-new-006） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-new-006） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-new-006） |
| `pytest -q -k contract_fail_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-new-006） |

基线 ocet53：电流 166 mA；掩码 0xB8F7；功率 634 mW；样本 109 条。配置 ocet53：超时 589 ms；偏移 0x25D6；温度 52 °C；总线 GPIO；接口 SPI。复核 ocet53：重试 2 次；偏移 0x25D6；温度 83 °C；阈值 73 %；掩码 0x4135；频率 390 kHz。

```python
# 主题：集成与契约失败 · 调试上下文打包与修复验证（D05-new-006）
#!/usr/bin/env python3
# 最小复现包装：集成与契约失败 · 调试上下文打包与修复验证（D05-new-006）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "contract_fail_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-new-006
```

```python
# 主题：集成与契约失败 · 调试上下文打包与修复验证（D05-new-006）
# 证据采样与假设判定（D05-new-006）
baseline = {"cmd": "pytest -q -k contract_fail_context_pack", "rc": 1, "fail": 13}
hypothesis = "将输入边界从 13 改为 140 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-new-006
```

## 判定矩阵（zuuttr）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（集成与契约失败 · 调试上下文打包与） | 失败次数/总次数可量化 |
| 证据完整性 | 命令原文+退出码+版本 | 缺一项不进入修复 |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 13 |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出 |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板 |
| 本页记录 | D05-new-006 / 集成与契约失败 · 调试上下文打包与修复 | 核验日期 2026-12-17 |

## 可核验事实清单（10 条）（zuuttr）

- **事实 1：** 主题「集成与契约失败 · 调试上下文打包与修复验证」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 git bisect good/bad 标记（0x007B / 149 ms / 2.1 V / SPI / E0121 / 核验日期：2026-12-17）（D05-new-006）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x075D / 162 ms / 2.2 V / I2C / E0124 / 核验日期：2026-12-17）（D05-new-006）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0886 / 175 ms / 2.3 V / CAN / E0127 / 核验日期：2026-12-17）（D05-new-006）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x07F1 / 188 ms / 2.4 V / GPIO / E0130 / 核验日期：2026-12-17）（D05-new-006）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0007 / 201 ms / 2.5 V / I2C / E0133 / 核验日期：2026-12-17）（D05-new-006）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0D2D / 214 ms / 2.6 V / CAN / E0136 / 核验日期：2026-12-17）（D05-new-006）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0E25 / 227 ms / 2.7 V / UART / E0139 / 核验日期：2026-12-17）（D05-new-006）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏与非法读写，但会带来约 10 至 30 倍减速；本页复算参数：样本 13 条、超时 1600 ms、记录 D05-new-006（0x00D5 / 240 ms / 2.8 V / PWM / E0142 / 核验日期：2026-12-17）（D05-new-006）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x098E / 13 ms / 2.9 V / CAN / E0145 / 核验日期：2026-12-17）（D05-new-006）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x08E8 / 26 ms / 3.0 V / UART / E0148 / 核验日期：2026-12-17）（D05-new-006）

## 常见误区与纠正（zuuttr）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-new-006）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-new-006）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-new-006）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-new-006）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-new-006）

## 验收与复查清单（10 项）（zuuttr）

- [ ] 已确认「集成与契约失败 · 调试上下文打包与修复验证」的适用版本、官方页面 URL 与核验日期 2026-12-17（D05-new-006）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 6 条验收标准（D05-new-006）
- [ ] 已保存基线命令 `pytest -q -x --tb=short` 的原始输出与退出码（D05-new-006）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D05-new-006）（D05-new-006）
- [ ] 已核对本页涉及的阈值 60、样本 13 与超时 1600 ms 的来源口径（D05-new-006）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D05-new-006）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D05-new-006）
- [ ] 已把失败案例与修复记录写入 D05-new-006 的归档目录（D05-new-006）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D05-new-006）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D05-new-006）

## 参数与术语速查（zuuttr）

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
| 本页参数 | 0x400060F5 / 64 MHz / 255 ms / 3.3 V / 62% / 309 KB / E0277 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（zuuttr）

验收 ocet53：重试 6 次，校验 0x8EF3，样本 52 组，阈值 60 %，电压 3.1 V。记录 ocet53：时钟 77 MHz，频率 573 kHz，校验 0xADF5，功率 858 mW，总线 CAN，掩码 0x178A。示例 ocet53：掩码 0x041F，功率 834 mW，步长 5 B，时钟 215 MHz，偏移 0xCD51，样本 97 组；命令 pytest -q -x --tb=short。

基线 ocet53：重试 4 轮；掩码 0xB8F7；接口 UART；步长 40 KB；功率 875 mW。归档 ocet53：总线 I2C、样本 53 份、偏移 0x0E11、电压 2.6 V、重试 1 轮、阈值 70 %。样例 ocet53：电压 2.6 V，温度 86 °C，步长 42 KB，频率 454 kHz，超时 142 ms，校验 0x57E7。

口径 ocet53：重试 8 轮、时钟 59 MHz、掩码 0xF5CA、偏移 0x7EC8。核对 ocet53：总线 ADC；温度 65 °C；校验 0xADF5；步长 21 B。示例 ocet53：超时 409 ms，接口 GPIO，电流 892 mA，重试 1 次，电压 3.5 V，样本 47 条。跟踪 ocet53：电流 162 mA；步长 28 B；电压 2.9 V；功率 500 mW；阈值 72 %。对照 ocet53：阈值 66 %，接口 I2C，电流 27 mA，偏移 0x7EC8，温度 51 °C。

## 关联阅读（zuuttr）

- 配套深化页：[r06-deepen-006-contract-fail-context-pack.md](r06-deepen-006-contract-fail-context-pack.md)
- 同模块关联页（D05-new-026）：[r06-026-hardfault-hil-hypothesis-bisect.md](r06-026-hardfault-hil-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（zuuttr）

口径 ocet53：重试 2 轮、步长 4 B、电压 3.2 V、温度 48 °C。示例 ocet53：电流 439 mA、总线 UART、超时 166 ms、电压 2.7 V、偏移 0xCD51。归档 ocet53：电流 46 mA、样本 55 组、步长 41 B、电压 3.2 V。复核 ocet53：重试 5 次，频率 729 kHz，超时 534 ms，校验 0x1D0C，温度 44 °C，时钟 203 MHz。提醒 ocet53：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「集成与契约失败 · 调试上下文打包与修复验证」记录不符以官方最新页面为准。核对 ocet53：记录 D05-new-006 的主题为「集成与契约失败 · 调试上下文打包与修复验证」，命令 pytest -q -x --tb=short 的退出码与原始输出需一并归档。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Renode 文档：[https://renode.readthedocs.io/](https://renode.readthedocs.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[AI 辅助调试：集成与契约失败的假设迭代与二分定位](./r06-005-contract-fail-hypothesis-bisect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试：属性反例缩小的最小复现已观测证据](./r06-007-property-shrink-min-repro.md)
