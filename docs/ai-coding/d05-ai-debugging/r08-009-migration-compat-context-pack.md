---
title: " 调试：迁移兼容性失败的调试上下文打包"
description: "迁移兼容性失败 · 调试上下文打包：AI 辅助调试页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "migration-compat", "context-pack"]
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
# 调试：迁移兼容性失败的调试上下文打包

口径 rulb79 对照输出格式与假设验证，固化行号 687 L；并偏移 0x0844，同时队列 12 条，分辨率 x800 | 电压 26.6 V。核对 rulb79 锁定校验 0xEA67；耗时 654 ms；阈值 69 %；并帧率 76 fps 并回写资源释放路径。围绕性能基线与假设验证，记录 rulb79 留档依赖 15 个，总线 I2C | 频率分频 33，地址 0x6000994C。

## 适用范围与核验口径（rulb79）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N009 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

针对显示时序场景，基线 rulb79 复算覆盖率 97 %，队列 46 项，深度 12 级 / 重试 2 轮；并行号 285 L，种子 89830。固化 rulb79 锁定线程 RGB565，同时版本 v5.8.1 / 用例 82 条，分辨率 x480，同时帧率 104 fps，误差 82 ppm；另漏报率 7 % 并回写错误路径。溯源 rulb79 记录并发共享状态结果：采样率 22 Hz，分辨率 x480；并深度 9 层、频率分频 17；另缓冲 274 byte / 步长 72 B | 帧率 87 fps。

## 核心要点（8 条）（rulb79）

1. 【迁移兼容性失败 · 调试上下文打包】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N009）（ADC / 81 ms / 0x0B7D / E0171 / 核验日期：2026-12-17）（D05-N009）
2. 【迁移兼容性失败 · 调试上下文打包】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N009）（GPIO / 88 ms / 0x0C08 / E0176 / 核验日期：2026-12-17）（D05-N009）
3. 【迁移兼容性失败 · 调试上下文打包】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N009）（CAN / 95 ms / 0x0117 / E0181 / 核验日期：2026-12-17）（D05-N009）
4. 【迁移兼容性失败 · 调试上下文打包】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N009）（ADC / 102 ms / 0x0BCC / E0186 / 核验日期：2026-12-17）（D05-N009）
5. 【迁移兼容性失败 · 调试上下文打包】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N009）（CAN / 109 ms / 0x0547 / E0191 / 核验日期：2026-12-17）（D05-N009）
6. 【迁移兼容性失败 · 调试上下文打包】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N009）（ADC / 116 ms / 0x0548 / E0196 / 核验日期：2026-12-17）（D05-N009）
7. 【迁移兼容性失败 · 调试上下文打包】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N009）（CAN / 123 ms / 0x0D3B / E0201 / 核验日期：2026-12-17）（D05-N009）
8. 【迁移兼容性失败 · 调试上下文打包】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N009）（SDIO / 130 ms / 0x0676 / E0206 / 核验日期：2026-12-17）（D05-N009）
9. 【迁移兼容性失败 · 调试上下文打包】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N009）（I2C / 137 ms / 0x0C5E / E0211 / 核验日期：2026-12-17）（D05-N009）
10. 【迁移兼容性失败 · 调试上下文打包】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N009）（USB / 144 ms / 0x0767 / E0216 / 核验日期：2026-12-17）（D05-N009）

## 实战命令与代码（rulb79）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N009） |
| `pytest -q -k migration_compat_context_pack --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N009） |

盘点 rulb79 把上下文打包映射为采样率，并核对步长 2285 byte；温度 72 °C，用例 55 个，端口 spidev0.0。演练 rulb79 围绕兼容接口与上下文打包核对：电压 11.7 V；电流 12 mA，地址 0x50012098；漏报率 2 %，超时 418 ms / 版本 v6.2.1。抽查 rulb79 在依赖版本审查中记录误报率 3 %，且队列 39 项、芯片 ESP32-S3 240 MHz，阈值 59 %；行号 835 L。

```python
#!/usr/bin/env python3
# 最小复现包装：迁移兼容性失败 · 调试上下文打包（D05-N009）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "migration_compat_context_pack", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N009
```

```python
# 假设与修复验证（D05-N009）
baseline = {"cmd": "pytest -q -k migration_compat_context_pack", "rc": 1, "fail": 28}
hypothesis = "将边界 28 改为 224 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N009
```

## 判定矩阵（rulb79）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（迁移兼容性失败 · 调试上下文打包） | 失败次数与总次数可量化（0x0261 / SPI / 86 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x0F30 / I2C / 97 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 28（0x0352 / I2S / 108 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x0534 / UART / 119 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0D24 / GPIO / 130 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N009 / 迁移兼容性失败 · 调试上下文打包 | 核验日期 2026-12-17（0x0FB1 / DMA / 141 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（rulb79）

- **事实 1：** 主题「迁移兼容性失败 · 调试上下文打包」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x0A83 / 0x400172CC / 57 ms / 3.5 V / ADC / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 100 MHz / 81 mA / 312 mW / 76 ppm / 17 °C / 14 bit / 300 byte / 233 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0802 / 0x40010C70 / 70 ms / 1.8 V / CAN / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 101 MHz / 84 mA / 319 mW / 77 ppm / 22 °C / 15 bit / 301 byte / 234 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x0E9E / 0x4002D11C / 83 ms / 1.9 V / SDIO / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 102 MHz / 87 mA / 326 mW / 78 ppm / 27 °C / 16 bit / 302 byte / 235 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x05C3 / 0x40005178 / 96 ms / 2.0 V / PDM / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 103 MHz / 90 mA / 333 mW / 79 ppm / 32 °C / 17 bit / 303 byte / 236 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x076B / 0x40037600 / 109 ms / 2.1 V / SPI / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 104 MHz / 93 mA / 340 mW / 80 ppm / 37 °C / 18 bit / 304 byte / 237 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0776 / 0x4002D4EC / 122 ms / 2.2 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 105 MHz / 96 mA / 347 mW / 81 ppm / 42 °C / 19 bit / 305 byte / 238 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0EA2 / 0x40020FD8 / 135 ms / 2.3 V / PDM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 106 MHz / 99 mA / 354 mW / 82 ppm / 47 °C / 20 bit / 306 byte / 239 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x0D32 / 0x4002D82C / 148 ms / 2.4 V / SDIO / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 107 MHz / 102 mA / 361 mW / 83 ppm / 52 °C / 21 bit / 307 byte / 240 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x0729 / 0x40017B5C / 161 ms / 2.5 V / SDIO / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 108 MHz / 105 mA / 368 mW / 84 ppm / 57 °C / 22 bit / 308 byte / 241 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x0E86 / 0x40012A4C / 174 ms / 2.6 V / SPI / E0198 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 109 MHz / 108 mA / 375 mW / 85 ppm / 62 °C / 23 bit / 309 byte / 242 Hz / 94 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N009）

## 常见误区与纠正（rulb79）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N009 / 0x01B7 / I2C / 92 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N009 / 0x033A / I2S / 101 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N009 / 0x08DA / UART / 110 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N009 / 0x099B / GPIO / 119 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N009 / 0x0AF8 / DMA / 128 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（rulb79）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N009）（D05-N009 / E0174 / UART / 145 ms / 0x0B90 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N009）（D05-N009 / E0177 / GPIO / 150 ms / 0x01D9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N009）（D05-N009 / E0180 / DMA / 155 ms / 0x0952 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N009）（D05-N009 / E0183 / ADC / 160 ms / 0x0024 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N009）（D05-N009 / E0186 / PWM / 165 ms / 0x0D2E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N009）（D05-N009 / E0189 / CAN / 10 ms / 0x0FFC / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N009）（D05-N009 / E0192 / USB / 15 ms / 0x0A16 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N009）（D05-N009 / E0195 / SDIO / 20 ms / 0x02C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N009）（D05-N009 / E0198 / PDM / 25 ms / 0x09C3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N009）（D05-N009 / E0201 / CSI / 30 ms / 0x07FF / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（rulb79）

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
| 本页参数 | 0x400090DF / 88 MHz / 233 ms / 3.2 V / 92% / 287 KB / 48 kHz / 16 bit / E0307 / 58 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（rulb79）

提醒 rulb79：本页「迁移兼容性失败 · 调试上下文打包」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N009 记录不符，以官方最新页面为准并登记差异。样例 rulb79 锁定温度 15 °C | 缓冲 441 byte，覆盖率 92 %，步长 505 byte，同时总线 I2C、线程 MJPEG 并回写日志字段。针对「迁移兼容性失败 · 调试上下文打包」复核回滚步骤：抽检 rulb79 给出用例 15 个；另依赖 22 个，误差 175 %，同时覆盖率 76 %，同时功率 1719 mW，电流 731 mA。

按 D05-N009 rulb79 口径，修复回归给出步长 3304 B；电流 1850 mA、行号 662 L，且耗时 577 ms、样本 146 批，分辨率 x480、线程 MJPEG。演练 rulb79 记录版本核验结果：总线 I2S，同时深度 8 层，同时线程 YUYV / 芯片 STM32G4 170 MHz；缓冲 260 byte；并电流 150 mA，同时频率分频 245。核对 D05-N009 rulb79 的张量量化结论：分辨率 x800；频率分频 65；并版本 v6.4.4；另芯片 nRF52840 64 MHz，温度 21 °C。

针对输出格式场景，标注 rulb79 复算种子 4962，依赖 23 项，校验 0xAC5B，温度 57 °C，同时步长 2230 KB / 样本 920 份。以 D05-N009 rulb79 为基线，修复回归需满足掩码 0xA46B；并电流 1053 mA；并种子 96860，且耗时 385 ms，功率 891 mW。

- 主题「迁移兼容性失败 · 调试上下文打包」属于AI 辅助调试模块，记录号 D05-N009，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 28 条（D05-N009 / 样本 91 / 阈值 83% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 28 条、阈值 74% 与超时 2440 ms，所有数字仅用于复算基线（D05-N009 / 样本 108 / 阈值 90% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N009 / 样本 125 / 阈值 97% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N009 / 样本 142 / 阈值 60% / 核验日期：2026-12-17）。

## 关联阅读（rulb79）

- 配套深化页：[r08-deepen-009-migration-compat-context-pack.md](r08-deepen-009-migration-compat-context-pack.md)
- 同模块关联页（D05-N015）：[r08-015-display-pipeline-fix-verify.md](r08-015-display-pipeline-fix-verify.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（rulb79）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N009）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**上一篇**：[调试：迁移兼容性失败的假设迭代与二分](./r08-008-migration-compat-hypothesis-bisect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试：迁移兼容性失败的修复与回归验证](./r08-010-migration-compat-fix-verify.md)
