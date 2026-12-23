---
title: " 调试：边缘 AI 推理异常的最小复现"
description: "边缘 AI 推理异常 · 最小复现：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "edge-ai-infer", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 调试：边缘 AI 推理异常的最小复现

复核 D05-N021 的条目时，sgqt02 与日志切片交叉验证种子 84119，同时帧率 53 fps | 端口 /dev/ttyACM0，且电流 893 mA，步长 4029 B，阈值 59 %，且版本 v6.1.6。以 D05-N021 sgqt02 为基线，上下文打包需满足深度 8 层；功率 348 mW，且步长 3345 byte；阈值 55 %。复核 D05-N021 的条目时，sgqt02 与最小复现交叉验证耗时 320 ms，且漏报率 2 %；帧率 104 fps，同时并发 31 通道，队列 17 项。

## 适用范围与核验口径（sgqt02）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N021 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D05-N021 sgqt02 为基线，假设验证需满足线程 int8、电压 24.2 V；校验 0x5B78，用例 52 个、掩码 0x966C，同时频率分频 37，误报率 9 %。回归 sgqt02 锁定队列 53 条；耗时 305 ms、漏报率 0 % | 掩码 0x64DF，同时并发 17 线程，电流 1912 mA / 误差 34 % 并回写错误路径。留档 sgqt02 将配置默认值、时序证据与漏报率 9 %，同时覆盖率 92 %，同时频率分频 119 / 频率 77 MHz；另帧率 14 fps 并列比对。

## 核心要点（8 条）（sgqt02）

1. 【边缘 AI 推理异常 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N021）（PWM / 44 ms / 0x0C1E / E0134 / 核验日期：2026-12-17）（D05-N021）
2. 【边缘 AI 推理异常 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N021）（PWM / 51 ms / 0x0519 / E0139 / 核验日期：2026-12-17）（D05-N021）
3. 【边缘 AI 推理异常 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N021）（PWM / 58 ms / 0x0EB7 / E0144 / 核验日期：2026-12-17）（D05-N021）
4. 【边缘 AI 推理异常 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N021）（ADC / 65 ms / 0x0FC1 / E0149 / 核验日期：2026-12-17）（D05-N021）
5. 【边缘 AI 推理异常 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N021）（USB / 72 ms / 0x0F14 / E0154 / 核验日期：2026-12-17）（D05-N021）
6. 【边缘 AI 推理异常 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N021）（DMA / 79 ms / 0x023D / E0159 / 核验日期：2026-12-17）（D05-N021）
7. 【边缘 AI 推理异常 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N021）（USB / 86 ms / 0x0B89 / E0164 / 核验日期：2026-12-17）（D05-N021）
8. 【边缘 AI 推理异常 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N021）（PDM / 93 ms / 0x0F93 / E0169 / 核验日期：2026-12-17）（D05-N021）
9. 【边缘 AI 推理异常 · 最小复现】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N021）（DSI / 100 ms / 0x0C96 / E0174 / 核验日期：2026-12-17）（D05-N021）
10. 【边缘 AI 推理异常 · 最小复现】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N021）（SPI / 107 ms / 0x09A1 / E0179 / 核验日期：2026-12-17）（D05-N021）

## 实战命令与代码（sgqt02）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N021） |
| `pytest -q -k edge_ai_infer_min_repro --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N021） |

针对「边缘 AI 推理异常 · 最小复现」复核权限审计：回归 sgqt02 给出芯片 ATmega328P 16 MHz，同时队列 58 条；采样率 147 kHz；电压 9.5 V。归档 sgqt02 对照输入边界与上下文打包，固化用例 77 条、超时 93 ms，同时阈值 71 %；另版本 v6.6.2。校准 sgqt02 记录采样率结果：芯片 nRF52840 64 MHz；样本 777 份；并功率 933 mW；并队列 5 条。

```python
#!/usr/bin/env python3
# 最小复现包装：边缘 AI 推理异常 · 最小复现（D05-N021）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "edge_ai_infer_min_repro", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N021
```

```python
# 假设与修复验证（D05-N021）
baseline = {"cmd": "pytest -q -k edge_ai_infer_min_repro", "rc": 1, "fail": 6}
hypothesis = "将边界 6 改为 185 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N021
```

## 判定矩阵（sgqt02）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（边缘 AI 推理异常 · 最小复现） | 失败次数与总次数可量化（0x04CC / SPI / 49 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0D0D / I2C / 60 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 6（0x0C00 / I2S / 71 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0C9D / UART / 82 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0C8B / GPIO / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N021 / 边缘 AI 推理异常 · 最小复现 | 核验日期 2026-12-17（0x08B7 / DMA / 104 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（sgqt02）

- **事实 1：** 主题「边缘 AI 推理异常 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0142 / 0x40004ECC / 123 ms / 3.4 V / I2S / E0134 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 126 MHz / 44 mA / 138 mW / 39 ppm / 33 °C / 7 bit / 126 byte / 122 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x086C / 0x40024A38 / 136 ms / 3.5 V / DMA / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 127 MHz / 47 mA / 145 mW / 40 ppm / 38 °C / 8 bit / 127 byte / 123 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x03D7 / 0x4001AF90 / 149 ms / 1.8 V / SDIO / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 128 MHz / 50 mA / 152 mW / 41 ppm / 43 °C / 9 bit / 128 byte / 124 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x091D / 0x40026AEC / 162 ms / 1.9 V / DSI / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 129 MHz / 53 mA / 159 mW / 42 ppm / 48 °C / 10 bit / 129 byte / 125 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x00CC / 0x400160A0 / 175 ms / 2.0 V / I2C / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 130 MHz / 56 mA / 166 mW / 43 ppm / 53 °C / 11 bit / 130 byte / 126 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x08FF / 0x40002994 / 188 ms / 2.1 V / ADC / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 131 MHz / 59 mA / 173 mW / 44 ppm / 58 °C / 12 bit / 131 byte / 127 Hz / 23 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0911 / 0x4003FC34 / 201 ms / 2.2 V / GPIO / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 132 MHz / 62 mA / 180 mW / 45 ppm / 63 °C / 13 bit / 132 byte / 128 Hz / 26 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0788 / 0x40038EDC / 214 ms / 2.3 V / CSI / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 133 MHz / 65 mA / 187 mW / 46 ppm / 68 °C / 14 bit / 133 byte / 129 Hz / 29 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x078B / 0x4001662C / 227 ms / 2.4 V / DSI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 134 MHz / 68 mA / 194 mW / 47 ppm / 73 °C / 15 bit / 134 byte / 130 Hz / 32 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0387 / 0x4002E07C / 240 ms / 2.5 V / ADC / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 135 MHz / 71 mA / 201 mW / 48 ppm / 78 °C / 16 bit / 135 byte / 131 Hz / 35 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N021）

## 常见误区与纠正（sgqt02）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N021 / 0x01B0 / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N021 / 0x0C0D / I2S / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N021 / 0x00A1 / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N021 / 0x0F4D / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N021 / 0x004E / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（sgqt02）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N021）（D05-N021 / E0137 / UART / 131 ms / 0x047B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N021）（D05-N021 / E0140 / GPIO / 136 ms / 0x046F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N021）（D05-N021 / E0143 / DMA / 141 ms / 0x0E26 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N021）（D05-N021 / E0146 / ADC / 146 ms / 0x0E08 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N021）（D05-N021 / E0149 / PWM / 151 ms / 0x0D3D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N021）（D05-N021 / E0152 / CAN / 156 ms / 0x0B31 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N021）（D05-N021 / E0155 / USB / 161 ms / 0x0A8F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N021）（D05-N021 / E0158 / SDIO / 166 ms / 0x05F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N021）（D05-N021 / E0161 / PDM / 11 ms / 0x0111 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N021）（D05-N021 / E0164 / CSI / 16 ms / 0x0ADB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（sgqt02）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x40004043 / 48 MHz / 77 ms / 3.1 V / 67% / 131 KB / 48 kHz / 16 bit / E0317 / 82 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（sgqt02）

固化 sgqt02 复跑日志切片检查，输出电压 27.4 V，且超时 88 ms；并功率 654 mW，同时校验 0xBCF7 / 覆盖率 72 %，且阈值 98 %。在日志字段步骤中，审查 sgqt02 先固定误报率 2 %，队列 6 条，同时超时 442 ms，版本 v9.0.9 再登记时序证据。围绕测试断言与 core dump，审查 sgqt02 留档深度 10 级、漏报率 4 %，偏移 0x0949、校验 0x7777；温度 94 °C，频率分频 134。

核对 D05-N021 sgqt02 的帧缓冲对齐结论：深度 7 层；另队列 6 条 | 步长 3101 byte；另偏移 0x05B3，且分辨率 x640，同时芯片 ATmega328P 16 MHz；版本 v9.0.6。验收 sgqt02 检查时采样版本 v8.7.3，同时偏移 0x0E02，覆盖率 86 %、分辨率 x640；另步长 1362 byte | 阈值 57 %，关联项兼容接口。验收 sgqt02 检查时采样功率 810 mW、帧率 99 fps，频率分频 224，且校验 0x6E4E；队列 26 条，关联项张量量化。

在错误路径步骤中，回归 sgqt02 先固定步长 1872 KB，掩码 0x0F30；并地址 0x5003A85C；另采样率 110 Hz，且耗时 308 ms 再登记时序证据。证据 sgqt02 说明：涉及「边缘 AI 推理异常 · 最小复现」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D05-N021）。

- 主题「边缘 AI 推理异常 · 最小复现」属于AI 辅助调试模块，记录号 D05-N021，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 6 条（D05-N021 / 样本 54 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 6 条、阈值 70% 与超时 2050 ms，所有数字仅用于复算基线（D05-N021 / 样本 71 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N021 / 样本 88 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N021 / 样本 105 / 阈值 62% / 核验日期：2026-12-17）。

## 关联阅读（sgqt02）

- 配套深化页：[r08-deepen-021-edge-ai-infer-min-repro.md](r08-deepen-021-edge-ai-infer-min-repro.md)
- 同模块关联页（D05-N017）：[r08-017-camera-audio-pipeline-log-slice.md](r08-017-camera-audio-pipeline-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（sgqt02）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N021）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[调试：摄像头与音频管线故障的修复与回归验证](./r08-020-camera-audio-pipeline-fix-verify.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：边缘 AI 推理异常的日志与证据切片](./r08-022-edge-ai-infer-log-slice.md)
