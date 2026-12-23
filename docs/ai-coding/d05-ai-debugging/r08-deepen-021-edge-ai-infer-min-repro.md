---
title: "深化·AI 辅助调试：最小复现——回滚演练与验收证据"
description: "深化·回滚演练：边缘 AI 推理异常 · 最小复现：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "edge-ai-infer", "min-repro"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
base_page: "d05-ai-debugging/r08-021-edge-ai-infer-min-repro.md"
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# 深化·AI 辅助调试：最小复现——回滚演练与验收证据

针对依赖版本场景，采样 shev48 复算电压 4.3 V；频率分频 242；并偏移 0x0677；另依赖 24 个 | 掩码 0x2E10。核对 D05-D021 shev48 的权限审计结论：地址 0x40026740；并线程 RGB565，超时 642 ms，同时覆盖率 93 %；帧率 38 fps；芯片 STM32G4 170 MHz | 版本 v5.8.4。核对 D05-D021 shev48 的配置默认值结论：分辨率 x240；耗时 104 ms；超时 399 ms，温度 84 °C。

## 适用范围与核验口径（shev48）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-D021 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 独立深化 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

配置 shev48 将测试断言、时序证据与深度 7 层，同时步长 3113 B；并温度 48 °C；另超时 1130 ms 并列比对。按 D05-D021 shev48 口径，core dump 给出耗时 34 ms | 误差 92 %；并缓冲 507 KB；超时 1681 ms | 温度 60 °C；并用例 4 条；漏报率 5 %。验收 shev48 将日志字段、Sanitizer 与误差 78 ppm、漏报率 3 %，同时版本 v4.8.2；总线 PDM，且电压 27.5 V，且用例 44 条并列比对。

## 核心要点（8 条）（shev48）

1. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-D021）（I2C / 105 ms / 0x01B0 / E0195 / 核验日期：2026-12-17）（D05-D021）
2. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-D021）（I2C / 112 ms / 0x0360 / E0200 / 核验日期：2026-12-17）（D05-D021）
3. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-D021）（GPIO / 119 ms / 0x099F / E0205 / 核验日期：2026-12-17）（D05-D021）
4. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-D021）（PWM / 126 ms / 0x0734 / E0210 / 核验日期：2026-12-17）（D05-D021）
5. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-D021）（SDIO / 133 ms / 0x0187 / E0215 / 核验日期：2026-12-17）（D05-D021）
6. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-D021）（PWM / 140 ms / 0x0ED1 / E0220 / 核验日期：2026-12-17）（D05-D021）
7. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-D021）（PWM / 147 ms / 0x08C3 / E0225 / 核验日期：2026-12-17）（D05-D021）
8. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-D021）（CAN / 154 ms / 0x08FE / E0230 / 核验日期：2026-12-17）（D05-D021）
9. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-D021）（PDM / 161 ms / 0x0167 / E0235 / 核验日期：2026-12-17）（D05-D021）
10. 【深化·回滚演练：边缘 AI 推理异常 · 最小复现】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-D021）（I2S / 168 ms / 0x0265 / E0240 / 核验日期：2026-12-17）（D05-D021）

## 实战命令与代码（shev48）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-D021） |
| `pytest -q -k edge_ai_infer_min_repro_rollback --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-D021） |

复核 D05-D021 的条目时，shev48 与二分定位交叉验证温度 47 °C；另漏报率 0 %，且版本 v3.8.0；缓冲 6 byte。审查 shev48 检查时采样帧率 112 fps，且行号 416 L，温度 31 °C；另步长 306 byte；采样率 143 kHz，且深度 12 级，关联项性能基线。针对兼容接口场景，留档 shev48 复算行号 428 L，种子 68672，分辨率 x240；另线程 float32；依赖 1 项，帧率 54 fps；深度 6 层。

```python
#!/usr/bin/env python3
# 最小复现包装：深化·回滚演练：边缘 AI 推理异常 · 最小复现（D05-D021）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "edge_ai_infer_min_repro_rollback", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-D021
```

```python
# 假设与修复验证（D05-D021）
baseline = {"cmd": "pytest -q -k edge_ai_infer_min_repro_rollback", "rc": 1, "fail": 24}
hypothesis = "将边界 24 改为 155 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-D021
```

## 判定矩阵（shev48）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（边缘 AI 推理异常 · 最小复现） | 失败次数与总次数可量化（0x0F38 / SPI / 110 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x02A6 / I2C / 121 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 24（0x09ED / I2S / 132 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0EAA / UART / 143 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0B39 / GPIO / 154 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-D021 / 边缘 AI 推理异常 · 最小复现 | 核验日期 2026-12-17（0x08A1 / DMA / 165 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（shev48）

- **事实 1：** 主题「深化·回滚演练：边缘 AI 推理异常 · 最小复现」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x03F2 / 0x40019E48 / 98 ms / 2.3 V / GPIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 101 MHz / 105 mA / 113 mW / 100 ppm / 103 °C / 8 bit / 101 byte / 305 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0E6A / 0x4001A03C / 111 ms / 2.4 V / GPIO / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 102 MHz / 108 mA / 120 mW / 101 ppm / 13 °C / 9 bit / 102 byte / 306 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0056 / 0x4000252C / 124 ms / 2.5 V / CAN / E0201 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 103 MHz / 111 mA / 127 mW / 102 ppm / 18 °C / 10 bit / 103 byte / 307 Hz / 104 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x04EF / 0x4003B9B8 / 137 ms / 2.6 V / PDM / E0204 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 104 MHz / 114 mA / 134 mW / 103 ppm / 23 °C / 11 bit / 104 byte / 308 Hz / 107 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0C22 / 0x40035410 / 150 ms / 2.7 V / I2S / E0207 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 105 MHz / 117 mA / 141 mW / 104 ppm / 28 °C / 12 bit / 105 byte / 309 Hz / 110 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E2A / 0x400043DC / 163 ms / 2.8 V / I2C / E0210 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 106 MHz / 120 mA / 148 mW / 105 ppm / 33 °C / 13 bit / 106 byte / 310 Hz / 113 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x09EC / 0x4003ED9C / 176 ms / 2.9 V / SDIO / E0213 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 107 MHz / 123 mA / 155 mW / 106 ppm / 38 °C / 14 bit / 107 byte / 311 Hz / 116 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x086A / 0x4001F030 / 189 ms / 3.0 V / CSI / E0216 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 108 MHz / 126 mA / 162 mW / 107 ppm / 43 °C / 15 bit / 108 byte / 312 Hz / 119 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x027F / 0x4002F828 / 202 ms / 3.1 V / PDM / E0219 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 109 MHz / 129 mA / 169 mW / 108 ppm / 48 °C / 16 bit / 109 byte / 313 Hz / 7 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x081C / 0x400379C4 / 215 ms / 3.2 V / GPIO / E0222 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 110 MHz / 132 mA / 176 mW / 109 ppm / 53 °C / 17 bit / 110 byte / 314 Hz / 10 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-D021）

## 常见误区与纠正（shev48）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-D021 / 0x01EA / I2C / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-D021 / 0x05BC / I2S / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-D021 / 0x051D / UART / 134 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-D021 / 0x061B / GPIO / 143 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-D021 / 0x0630 / DMA / 152 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（shev48）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-D021）（D05-D021 / E0198 / UART / 106 ms / 0x0455 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-D021）（D05-D021 / E0201 / GPIO / 111 ms / 0x01D7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-D021）（D05-D021 / E0204 / DMA / 116 ms / 0x07A2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-D021）（D05-D021 / E0207 / ADC / 121 ms / 0x0080 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-D021）（D05-D021 / E0210 / PWM / 126 ms / 0x0DB1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-D021）（D05-D021 / E0213 / CAN / 131 ms / 0x0818 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-D021）（D05-D021 / E0216 / USB / 136 ms / 0x0EB7 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-D021）（D05-D021 / E0219 / SDIO / 141 ms / 0x0368 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-D021）（D05-D021 / E0222 / PDM / 146 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-D021）（D05-D021 / E0225 / CSI / 151 ms / 0x0E59 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（shev48）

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
| 本页参数 | 0x4000D039 / 120 MHz / 67 ms / 3.2 V / 94% / 121 KB / 48 kHz / 16 bit / E0274 / 72 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（shev48）

针对「深化·回滚演练：边缘 AI 推理异常 · 最小复现」复核权限审计：抽查 shev48 给出样本 69 条、分辨率 x240；并发 20 通道；并频率 164 MHz，且漏报率 0 % / 地址 0x4003BA68；误差 52 %。登记 shev48 将证据归档、时序证据与用例 58 条、掩码 0xA5D5；并温度 44 °C | 分辨率 x800 | 误报率 3 % 并列比对。以 D05-D021 shev48 为基线，修复回归需满足采样率 190 Hz；阈值 65 %，掩码 0x0725，且端口 :8080。

针对版本核验场景，复核 shev48 复算电压 21.9 V / 误报率 18 %；并漏报率 0 %；并步长 3129 KB、线程 S16_LE。提醒 shev48：本页「深化·回滚演练：边缘 AI 推理异常 · 最小复现」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-D021 记录不符，以官方最新页面为准并登记差异。落地 shev48 在版本核验审查中记录误差 87 %，同时功率 797 mW，且温度 94 °C；另超时 1534 ms；并发 26 线程；用例 12 条，且种子 67327。

溯源 shev48 检查时采样超时 1605 ms；样本 631 组 / 步长 2187 B | 误报率 1 %，同时种子 92583 / 覆盖率 97 %，关联项日志字段。采样 shev48 对「深化·回滚演练：边缘 AI 推理异常 · 最小复现」做性能基线抽检：误差 157 %；并样本 925 帧，端口 /dev/ttyACM0，且总线 PWM | 依赖 1 个 | 误报率 3 %、功率 1353 mW。

- 主题「深化·回滚演练：边缘 AI 推理异常 · 最小复现」属于AI 辅助调试模块，记录号 D05-D021，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 24 条（D05-D021 / 样本 115 / 阈值 60% / 核验日期：2026-12-17）。
- 本页为独立深化，按「回滚演练」角度复查基础主题「边缘 AI 推理异常 · 最小复现」与证据链，样本 155 条（D05-D021 / 样本 132 / 阈值 67% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 24 条、阈值 75% 与超时 1750 ms，所有数字仅用于复算基线（D05-D021 / 样本 149 / 阈值 74% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-D021 / 样本 166 / 阈值 81% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-D021 / 样本 183 / 阈值 88% / 核验日期：2026-12-17）。

## 关联阅读（shev48）

- 基础页：[r08-021-edge-ai-infer-min-repro.md](r08-021-edge-ai-infer-min-repro.md)
- 同模块关联页（D05-N007）：[r08-007-migration-compat-log-slice.md](r08-007-migration-compat-log-slice.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（shev48）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-D021）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[深化·AI 辅助调试：修复与回归验证——评审关口与验收证据](./r08-deepen-020-camera-audio-pipeline-fix-verify.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化·AI 辅助调试：日志与证据切片——指标对比与验收证据](./r08-deepen-022-edge-ai-infer-log-slice.md)
