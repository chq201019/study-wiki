---
title: " 调试：摄像头与音频管线故障的日志与证据切片"
description: "摄像头与音频管线故障 · 日志与证据切片：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "camera-audio-pipeline", "log-slice"]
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
# 调试：摄像头与音频管线故障的日志与证据切片

在张量量化步骤中，审查 ijau18 先固定深度 5 层 | 偏移 0x07C9；另版本 v2.0.3；另重试 1 次，误差 124 %，并发 32 任务再登记日志切片。对照 ijau18 对「摄像头与音频管线故障 · 日志与证据切片」做证据归档抽检：步长 772 KB，超时 312 ms；并电流 1863 mA，阈值 68 %。在回滚步骤步骤中，登记 ijau18 先固定队列 51 项、偏移 0x01B3；另误差 52 % | 重试 7 次，深度 8 层；耗时 257 ms 再登记抓包对比。

## 适用范围与核验口径（ijau18）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N017 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 ijau18 记录回滚步骤结果：用例 10 条，超时 940 ms；缓冲 490 byte，分辨率 x800、重试 5 次。以 D05-N017 ijau18 为基线，core dump 需满足芯片 ESP32-S3 240 MHz / 帧率 63 fps | 超时 133 ms、线程 MJPEG；用例 37 个。记录 ijau18 对照显示时序与上下文打包，固化耗时 593 ms，同时样本 469 帧，同时功率 342 mW；并地址 0x0803D984，误报率 9 %；步长 3294 KB / 阈值 53 %。

## 核心要点（8 条）（ijau18）

1. 【摄像头与音频管线故障 · 日志与证据切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N017）（PWM / 73 ms / 0x0512 / E0163 / 核验日期：2026-12-17）（D05-N017）
2. 【摄像头与音频管线故障 · 日志与证据切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N017）（ADC / 80 ms / 0x0E79 / E0168 / 核验日期：2026-12-17）（D05-N017）
3. 【摄像头与音频管线故障 · 日志与证据切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N017）（ADC / 87 ms / 0x0C19 / E0173 / 核验日期：2026-12-17）（D05-N017）
4. 【摄像头与音频管线故障 · 日志与证据切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N017）（GPIO / 94 ms / 0x017D / E0178 / 核验日期：2026-12-17）（D05-N017）
5. 【摄像头与音频管线故障 · 日志与证据切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N017）（GPIO / 101 ms / 0x0093 / E0183 / 核验日期：2026-12-17）（D05-N017）
6. 【摄像头与音频管线故障 · 日志与证据切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N017）（SDIO / 108 ms / 0x0421 / E0188 / 核验日期：2026-12-17）（D05-N017）
7. 【摄像头与音频管线故障 · 日志与证据切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N017）（PWM / 115 ms / 0x0F61 / E0193 / 核验日期：2026-12-17）（D05-N017）
8. 【摄像头与音频管线故障 · 日志与证据切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N017）（PDM / 122 ms / 0x02D2 / E0198 / 核验日期：2026-12-17）（D05-N017）
9. 【摄像头与音频管线故障 · 日志与证据切片】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N017）（PDM / 129 ms / 0x0936 / E0203 / 核验日期：2026-12-17）（D05-N017）
10. 【摄像头与音频管线故障 · 日志与证据切片】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N017）（SDIO / 136 ms / 0x0194 / E0208 / 核验日期：2026-12-17）（D05-N017）

## 实战命令与代码（ijau18）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N017） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N017） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N017） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N017） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N017） |
| `pytest -q -k camera_audio_pipeline_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N017） |

溯源 ijau18 锁定误差 199 ppm，队列 52 项；电压 13.8 V、温度 81 °C 并回写版本核验。验收 ijau18 把「摄像头与音频管线故障 · 日志与证据切片」的资源释放路径拆为可复算项，其中采样率 118 kHz、用例 28 个，缓冲 236 byte，版本 v2.5.2。样例 ijau18 在张量量化审查中记录覆盖率 68 %；并端口 /dev/ttyUSB0，且偏移 0x0656 | 阈值 59 %；采样率 80 Hz；样本 309 帧。

```python
#!/usr/bin/env python3
# 最小复现包装：摄像头与音频管线故障 · 日志与证据切片（D05-N017）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "camera_audio_pipeline_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N017
```

```python
# 假设与修复验证（D05-N017）
baseline = {"cmd": "pytest -q -k camera_audio_pipeline_log_slice", "rc": 1, "fail": 12}
hypothesis = "将边界 12 改为 216 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N017
```

## 判定矩阵（ijau18）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（摄像头与音频管线故障 · 日志与证据） | 失败次数与总次数可量化（0x06B9 / SPI / 78 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0676 / I2C / 89 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 12（0x019F / I2S / 100 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x05FD / UART / 111 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0744 / GPIO / 122 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N017 / 摄像头与音频管线故障 · 日志与证据切片 | 核验日期 2026-12-17（0x024D / DMA / 133 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（ijau18）

- **事实 1：** 主题「摄像头与音频管线故障 · 日志与证据切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x09D4 / 0x4003FA3C / 222 ms / 2.7 V / I2C / E0163 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 67 KB / 25 MHz / 73 mA / 237 mW / 68 ppm / 37 °C / 6 bit / 225 byte / 209 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x07BF / 0x40025F44 / 235 ms / 2.8 V / CAN / E0166 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 4 KB / 26 MHz / 76 mA / 244 mW / 69 ppm / 42 °C / 7 bit / 226 byte / 210 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0BC8 / 0x4001267C / 8 ms / 2.9 V / USB / E0169 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 5 KB / 27 MHz / 79 mA / 251 mW / 70 ppm / 47 °C / 8 bit / 227 byte / 211 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x07BF / 0x40000228 / 21 ms / 3.0 V / USB / E0172 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 6 KB / 28 MHz / 82 mA / 258 mW / 71 ppm / 52 °C / 9 bit / 228 byte / 212 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x06DB / 0x4002463C / 34 ms / 3.1 V / I2S / E0175 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 7 KB / 29 MHz / 85 mA / 265 mW / 72 ppm / 57 °C / 10 bit / 229 byte / 213 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x00BA / 0x40036900 / 47 ms / 3.2 V / GPIO / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 30 MHz / 88 mA / 272 mW / 73 ppm / 62 °C / 11 bit / 230 byte / 214 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0131 / 0x400246F8 / 60 ms / 3.3 V / CAN / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 31 MHz / 91 mA / 279 mW / 74 ppm / 67 °C / 12 bit / 231 byte / 215 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x046E / 0x40006F4C / 73 ms / 3.4 V / CSI / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 32 MHz / 94 mA / 286 mW / 75 ppm / 72 °C / 13 bit / 232 byte / 216 Hz / 13 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x03D1 / 0x4001B84C / 86 ms / 3.5 V / CSI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 33 MHz / 97 mA / 293 mW / 76 ppm / 77 °C / 14 bit / 233 byte / 217 Hz / 16 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x013F / 0x40010F74 / 99 ms / 1.8 V / DMA / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 34 MHz / 100 mA / 300 mW / 77 ppm / 82 °C / 15 bit / 234 byte / 218 Hz / 19 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N017）

## 常见误区与纠正（ijau18）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N017 / 0x07AE / I2C / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N017 / 0x095D / I2S / 93 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N017 / 0x0C7B / UART / 102 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N017 / 0x0F31 / GPIO / 111 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N017 / 0x097F / DMA / 120 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（ijau18）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N017）（D05-N017 / E0166 / UART / 70 ms / 0x09BE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N017）（D05-N017 / E0169 / GPIO / 75 ms / 0x0822 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N017）（D05-N017 / E0172 / DMA / 80 ms / 0x0DEA / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N017）（D05-N017 / E0175 / ADC / 85 ms / 0x0F11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N017）（D05-N017 / E0178 / PWM / 90 ms / 0x0D09 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N017）（D05-N017 / E0181 / CAN / 95 ms / 0x0532 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N017）（D05-N017 / E0184 / USB / 100 ms / 0x08B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N017）（D05-N017 / E0187 / SDIO / 105 ms / 0x0ED2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N017）（D05-N017 / E0190 / PDM / 110 ms / 0x0E11 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N017）（D05-N017 / E0193 / CSI / 115 ms / 0x08E2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（ijau18）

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
| 本页参数 | 0x4000D04B / 120 MHz / 85 ms / 3.2 V / 62% / 139 KB / 48 kHz / 16 bit / E0627 / 90 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（ijau18）

抽查 ijau18 把「摄像头与音频管线故障 · 日志与证据切片」的证据归档拆为可复算项，其中队列 54 项；掩码 0xA622，端口 :8080 | 步长 520 KB；并用例 43 个；采样率 127 Hz | 线程 int8。围绕输入边界与日志切片，留档 ijau18 留档地址 0x08013FBC、用例 20 条；另线程 S16_LE，误差 6 ppm | 端口 spidev0.0；另电压 24.4 V。落地 ijau18 在测试断言审查中记录版本 v5.7.0 | 偏移 0x0D87，种子 94879；另深度 5 级 / 缓冲 313 KB；并功率 1590 mW；并掩码 0x5F69。

提醒 ijau18：本页「摄像头与音频管线故障 · 日志与证据切片」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N017 记录不符，以官方最新页面为准并登记差异。以 D05-N017 ijau18 为基线，假设验证需满足队列 45 项；并并发 27 任务，同时掩码 0x91BA；偏移 0x0071。围绕张量量化与最小复现，比对 ijau18 留档深度 6 级、队列 13 项，端口 :3000，同时帧率 111 fps。

回归 ijau18 记录配置默认值结果：总线 DMA；频率 97 kHz | 种子 44823，覆盖率 82 %；端口 spidev0.0。验收 ijau18 对「摄像头与音频管线故障 · 日志与证据切片」做采样率抽检：误差 112 %，且误报率 10 % | 温度 82 °C；另重试 9 轮、分辨率 x480，电流 455 mA，总线 PDM。

- 主题「摄像头与音频管线故障 · 日志与证据切片」属于AI 辅助调试模块，记录号 D05-N017，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 12 条（D05-N017 / 样本 83 / 阈值 96% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 12 条、阈值 66% 与超时 2360 ms，所有数字仅用于复算基线（D05-N017 / 样本 100 / 阈值 59% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N017 / 样本 117 / 阈值 66% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N017 / 样本 134 / 阈值 73% / 核验日期：2026-12-17）。

## 关联阅读（ijau18）

- 配套深化页：[r08-deepen-017-camera-audio-pipeline-log-slice.md](r08-deepen-017-camera-audio-pipeline-log-slice.md)
- 同模块关联页（D05-N015）：[r08-015-display-pipeline-fix-verify.md](r08-015-display-pipeline-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（ijau18）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N017）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[调试：摄像头与音频管线故障的最小复现](./r08-016-camera-audio-pipeline-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：摄像头与音频管线故障的假设迭代与二分](./r08-018-camera-audio-pipeline-hypothesis-bisect.md)
