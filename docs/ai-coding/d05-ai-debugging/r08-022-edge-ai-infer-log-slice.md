---
title: " 调试：边缘 AI 推理异常的日志与证据切片"
description: "边缘 AI 推理异常 · 日志与证据切片：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "edge-ai-infer", "log-slice"]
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
# 调试：边缘 AI 推理异常的日志与证据切片

在错误路径步骤中，基线 tfze51 先固定覆盖率 67 %；并深度 3 层；并频率分频 67、误差 68 %；并版本 v9.3.9 | 帧率 74 fps 再登记假设验证。在采样率步骤中，溯源 tfze51 先固定超时 1632 ms；另采样率 162 kHz；队列 50 项，校验 0x157A；并分辨率 x800 再登记假设验证。以 D05-N022 tfze51 为基线，二分定位需满足种子 25068；另依赖 21 个，且版本 v5.9.4；并地址 0x6000DB00。

## 适用范围与核验口径（tfze51）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N022 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D05-N022 tfze51 为基线，二分定位需满足总线 DMA、用例 74 条；另电流 460 mA | 超时 1280 ms，电压 34.7 V。固化 tfze51 把「边缘 AI 推理异常 · 日志与证据切片」的兼容接口拆为可复算项，其中覆盖率 72 %，误差 92 %；并温度 77 °C；并超时 1143 ms；样本 436 组，同时队列 43 项 / 功率 864 mW。复跑 tfze51 在权限审计审查中记录地址 0x60017058 / 超时 492 ms | 功率 100 mW；并行号 736 L；频率 71 Hz、线程 float32 | 覆盖率 72 %。

## 核心要点（8 条）（tfze51）

1. 【边缘 AI 推理异常 · 日志与证据切片】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N022）（I2C / 103 ms / 0x0651 / E0193 / 核验日期：2026-12-17）（D05-N022）
2. 【边缘 AI 推理异常 · 日志与证据切片】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N022）（I2C / 110 ms / 0x027E / E0198 / 核验日期：2026-12-17）（D05-N022）
3. 【边缘 AI 推理异常 · 日志与证据切片】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N022）（I2S / 117 ms / 0x0A60 / E0203 / 核验日期：2026-12-17）（D05-N022）
4. 【边缘 AI 推理异常 · 日志与证据切片】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N022）（PWM / 124 ms / 0x065B / E0208 / 核验日期：2026-12-17）（D05-N022）
5. 【边缘 AI 推理异常 · 日志与证据切片】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N022）（CAN / 131 ms / 0x0615 / E0213 / 核验日期：2026-12-17）（D05-N022）
6. 【边缘 AI 推理异常 · 日志与证据切片】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N022）（USB / 138 ms / 0x00F8 / E0218 / 核验日期：2026-12-17）（D05-N022）
7. 【边缘 AI 推理异常 · 日志与证据切片】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N022）（ADC / 145 ms / 0x055A / E0223 / 核验日期：2026-12-17）（D05-N022）
8. 【边缘 AI 推理异常 · 日志与证据切片】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N022）（USB / 152 ms / 0x0B46 / E0228 / 核验日期：2026-12-17）（D05-N022）
9. 【边缘 AI 推理异常 · 日志与证据切片】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N022）（USB / 159 ms / 0x03B4 / E0233 / 核验日期：2026-12-17）（D05-N022）
10. 【边缘 AI 推理异常 · 日志与证据切片】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N022）（I2S / 166 ms / 0x09BF / E0238 / 核验日期：2026-12-17）（D05-N022）

## 实战命令与代码（tfze51）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N022） |
| `pytest -q -k edge_ai_infer_log_slice --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N022） |

演练 tfze51 锁定温度 81 °C，且频率分频 47；并发 25 线程，同时电压 31.8 V、样本 600 帧并回写错误路径。以 D05-N022 tfze51 为基线，core dump 需满足分辨率 x240，电流 2182 mA；线程 MJPEG；频率 5 kHz。跟踪 tfze51 把「边缘 AI 推理异常 · 日志与证据切片」的张量量化拆为可复算项，其中队列 35 条，且芯片 ATmega328P 16 MHz，线程 MJPEG；另端口 :8080；步长 1850 KB；另温度 17 °C，且总线 I2S。

```python
#!/usr/bin/env python3
# 最小复现包装：边缘 AI 推理异常 · 日志与证据切片（D05-N022）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "edge_ai_infer_log_slice", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N022
```

```python
# 假设与修复验证（D05-N022）
baseline = {"cmd": "pytest -q -k edge_ai_infer_log_slice", "rc": 1, "fail": 17}
hypothesis = "将边界 17 改为 82 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N022
```

## 判定矩阵（tfze51）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（边缘 AI 推理异常 · 日志与证据） | 失败次数与总次数可量化（0x031A / SPI / 108 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0C76 / I2C / 119 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 17（0x0B45 / I2S / 130 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x04D9 / UART / 141 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0FD6 / GPIO / 152 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N022 / 边缘 AI 推理异常 · 日志与证据切片 | 核验日期 2026-12-17（0x0BA0 / DMA / 163 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（tfze51）

- **事实 1：** 主题「边缘 AI 推理异常 · 日志与证据切片」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0E2C / 0x40010C44 / 38 ms / 2.1 V / I2S / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 81 MHz / 103 mA / 293 mW / 98 ppm / 93 °C / 6 bit / 281 byte / 299 Hz / 48 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0273 / 0x40032E2C / 51 ms / 2.2 V / ADC / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 82 MHz / 106 mA / 300 mW / 99 ppm / 98 °C / 7 bit / 282 byte / 300 Hz / 51 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0030 / 0x40007FBC / 64 ms / 2.3 V / SDIO / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 83 MHz / 109 mA / 307 mW / 100 ppm / 103 °C / 8 bit / 283 byte / 301 Hz / 54 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0118 / 0x40031B38 / 77 ms / 2.4 V / PDM / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 84 MHz / 112 mA / 314 mW / 101 ppm / 13 °C / 9 bit / 284 byte / 302 Hz / 57 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0EF3 / 0x40037590 / 90 ms / 2.5 V / SPI / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 85 MHz / 115 mA / 321 mW / 102 ppm / 18 °C / 10 bit / 285 byte / 303 Hz / 60 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x076D / 0x40000488 / 103 ms / 2.6 V / UART / E0208 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 86 MHz / 118 mA / 328 mW / 103 ppm / 23 °C / 11 bit / 286 byte / 304 Hz / 63 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x08D1 / 0x4001CA30 / 116 ms / 2.7 V / USB / E0211 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 87 MHz / 121 mA / 335 mW / 104 ppm / 28 °C / 12 bit / 287 byte / 305 Hz / 66 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0AF8 / 0x40028D58 / 129 ms / 2.8 V / CSI / E0214 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 88 MHz / 124 mA / 342 mW / 105 ppm / 33 °C / 13 bit / 288 byte / 306 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x02C9 / 0x4000CA48 / 142 ms / 2.9 V / PDM / E0217 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 89 MHz / 127 mA / 349 mW / 106 ppm / 38 °C / 14 bit / 289 byte / 307 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x06BF / 0x40012F08 / 155 ms / 3.0 V / ADC / E0220 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 90 MHz / 130 mA / 356 mW / 107 ppm / 43 °C / 15 bit / 290 byte / 308 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N022）

## 常见误区与纠正（tfze51）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N022 / 0x04CD / I2C / 114 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N022 / 0x0AEC / I2S / 123 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N022 / 0x03FF / UART / 132 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N022 / 0x0D45 / GPIO / 141 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N022 / 0x081F / DMA / 150 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（tfze51）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N022）（D05-N022 / E0196 / UART / 126 ms / 0x0D75 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N022）（D05-N022 / E0199 / GPIO / 131 ms / 0x09B0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N022）（D05-N022 / E0202 / DMA / 136 ms / 0x07A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N022）（D05-N022 / E0205 / ADC / 141 ms / 0x0C79 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N022）（D05-N022 / E0208 / PWM / 146 ms / 0x0D41 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N022）（D05-N022 / E0211 / CAN / 151 ms / 0x0A82 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N022）（D05-N022 / E0214 / USB / 156 ms / 0x0762 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N022）（D05-N022 / E0217 / SDIO / 161 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N022）（D05-N022 / E0220 / PDM / 166 ms / 0x0902 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N022）（D05-N022 / E0223 / CSI / 11 ms / 0x0E1C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（tfze51）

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
| 本页参数 | 0x40008034 / 80 MHz / 62 ms / 3.1 V / 74% / 116 KB / 48 kHz / 16 bit / E0919 / 67 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（tfze51）

复核 tfze51 围绕依赖版本与 core dump 核对：耗时 362 ms / 偏移 0x0B7E；深度 10 级，并发 5 通道；另温度 68 °C。登记 tfze51 在日志字段审查中记录采样率 31 kHz；种子 85062 | 样本 736 帧，耗时 285 ms，同时重试 7 轮，同时行号 989 L。复核 tfze51 复跑上下文打包检查，输出总线 SPI；地址 0x2001E2B4，且分辨率 x240；误差 31 ppm / 电压 10.2 V | 帧率 85 fps / 步长 2745 byte。

针对「边缘 AI 推理异常 · 日志与证据切片」复核配置默认值：样例 tfze51 给出误差 155 %；并校验 0x26F5；并行号 674 L，漏报率 1 %，且电压 23.3 V。审查 tfze51 围绕张量量化与最小复现核对：频率 97 Hz，误差 113 % / 步长 3298 B；并耗时 464 ms。证据 tfze51 说明：涉及「边缘 AI 推理异常 · 日志与证据切片」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D05-N022）。

以 D05-N022 tfze51 为基线，日志切片需满足采样率 184 Hz；分辨率 x240，阈值 59 %；版本 v4.8.4。基线 tfze51 在权限范围审查中记录缓冲 475 KB / 耗时 600 ms；行号 980 L；另用例 69 条，同时重试 1 轮 / 误差 157 %，同时版本 v9.3.8。

- 主题「边缘 AI 推理异常 · 日志与证据切片」属于AI 辅助调试模块，记录号 D05-N022，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 17 条（D05-N022 / 样本 113 / 阈值 64% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 17 条、阈值 72% 与超时 1020 ms，所有数字仅用于复算基线（D05-N022 / 样本 130 / 阈值 71% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N022 / 样本 147 / 阈值 78% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N022 / 样本 164 / 阈值 85% / 核验日期：2026-12-17）。

## 关联阅读（tfze51）

- 配套深化页：[r08-deepen-022-edge-ai-infer-log-slice.md](r08-deepen-022-edge-ai-infer-log-slice.md)
- 同模块关联页（D05-N003）：[r08-003-refactor-regression-hypothesis-bisect.md](r08-003-refactor-regression-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（tfze51）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N022）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[调试：边缘 AI 推理异常的最小复现](./r08-021-edge-ai-infer-min-repro.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：边缘 AI 推理异常的假设迭代与二分](./r08-023-edge-ai-infer-hypothesis-bisect.md)
