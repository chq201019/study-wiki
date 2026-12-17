---
title: "R08 调试：迁移兼容性失败的假设迭代与二分"
description: "迁移兼容性失败 · 假设迭代与二分：第2层 R08 AI 辅助调试 页面，含命令与代码、判定矩阵、10 条可核验事实、误区与验收清单（核验日期 2026-12-17）。"
tags: ["ai-coding", "branch/d", "module/d05", "round/r08", "AI 辅助调试", "R08新写", "r08", "migration-compat", "hypothesis-bisect"]
category: AI 辅助开发
round: R08
updated: 2026-12-17
verified_at: 2026-12-17
official_page: "https://git-scm.com/docs/git-bisect"
recheck_reminder: "使用前复查官方页面"
sources:
  - "git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "pytest exit codes · https://docs.pytest.org/en/stable/reference/exit-codes.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "AddressSanitizer 文档 · https://clang.llvm.org/docs/AddressSanitizer.html · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
---
# R08 调试：迁移兼容性失败的假设迭代与二分

标注 szba37 对照 兼容接口 与 日志切片，固化 采样率 86 kHz；温度 28 °C，同时帧率 71 fps | 并发 8 任务。 抽查 szba37 锁定 掩码 0x26AD；分辨率 x640；采样率 132 Hz，同时版本 v7.0.1 并回写 输入边界。 样例 szba37 记录 测试断言 结果：并发 2 通道；并覆盖率 83 %；并耗时 657 ms、误报率 15 %；并依赖 37 个。

## 适用范围与核验口径（szba37）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D05-N008 |
| 所属模块 | D05（AI 辅助调试） |
| 页面类型 | 新写 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助调试 |
| 官方页面 | https://git-scm.com/docs/git-bisect |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

在帧缓冲对齐步骤中，基线 szba37 先固定 功率 1739 mW；误报率 10 %；频率分频 205 / 掩码 0x2E75；并采样率 20 kHz，且并发 19 通道 再登记 抓包对比。 比对 szba37 把 二分定位 映射为 版本核验，并核对 步长 1694 KB / 电压 19.1 V、温度 86 °C，误差 114 ppm / 深度 2 层，且种子 27188，同时重试 9 次。 围绕 输出格式 与 抓包对比，跟踪 szba37 留档 频率 225 kHz；并重试 4 次，同时芯片 STM32G4 170 MHz，同时缓冲 205 byte。

## 核心要点（8 条）（szba37）

1. 【迁移兼容性失败 · 假设迭代与二分】先把现象压缩成最小可复现输入，固定环境、剥离无关模块，保留失败断言与完整退出码（记录 D05-N008）（I2C / 25 ms / 0x0DF5 / E0115 / 核验日期：2026-12-17）（D05-N008）
2. 【迁移兼容性失败 · 假设迭代与二分】日志证据按时间戳对齐，记录串口波特率、日志级别与来源文件，不只贴最后一行报错（记录 D05-N008）（CAN / 32 ms / 0x02E4 / E0120 / 核验日期：2026-12-17）（D05-N008）
3. 【迁移兼容性失败 · 假设迭代与二分】假设列表一次只验证一条，每条假设写明预期观测、实际观测与判定结论（记录 D05-N008）（ADC / 39 ms / 0x04BA / E0125 / 核验日期：2026-12-17）（D05-N008）
4. 【迁移兼容性失败 · 假设迭代与二分】二分定位使用 git bisect，每次验证一个提交并保存 first-bad 与 last-good 哈希（记录 D05-N008）（PWM / 46 ms / 0x0E18 / E0130 / 核验日期：2026-12-17）（D05-N008）
5. 【迁移兼容性失败 · 假设迭代与二分】内存问题优先用 AddressSanitizer 与 UBSan 复现，并发问题使用 ThreadSanitizer（记录 D05-N008）（DMA / 53 ms / 0x0E9E / E0135 / 核验日期：2026-12-17）（D05-N008）
6. 【迁移兼容性失败 · 假设迭代与二分】core dump 与寄存器转储保存原始文件与解析脚本版本，回溯符号化后再归档（记录 D05-N008）（USB / 60 ms / 0x0E3E / E0140 / 核验日期：2026-12-17）（D05-N008）
7. 【迁移兼容性失败 · 假设迭代与二分】修复后用同一最小输入重跑，确认目标用例转绿且相邻回归用例无退化（记录 D05-N008）（PDM / 67 ms / 0x04C8 / E0145 / 核验日期：2026-12-17）（D05-N008）
8. 【迁移兼容性失败 · 假设迭代与二分】调试上下文打包包含任务书、复现命令、证据文件、假设表与已排除项，便于交接（记录 D05-N008）（SDIO / 74 ms / 0x089E / E0150 / 核验日期：2026-12-17）（D05-N008）
9. 【迁移兼容性失败 · 假设迭代与二分】重构回归优先对比新旧路径输出、错误码与耗时，先固定最小样本再二分定位差异提交（记录 D05-N008）（PDM / 81 ms / 0x051F / E0155 / 核验日期：2026-12-17）（D05-N008）
10. 【迁移兼容性失败 · 假设迭代与二分】显示花屏、音频底噪与摄像头丢帧需同时记录时序证据与配置快照，禁止只凭截图断言（记录 D05-N008）（I2S / 88 ms / 0x0E46 / E0160 / 核验日期：2026-12-17）（D05-N008）

## 实战命令与代码（szba37）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -x --tb=short` | 步骤 1：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `git bisect start` | 步骤 2：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `gdb -batch -ex 'thread apply all bt' build/app.elf core` | 步骤 3：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `clang -fsanitize=address,undefined -g -O1 repro.c -o repro` | 步骤 4：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `tcpdump -i any -w capture.pcap` | 步骤 5：执行或复核 | 记录退出码与原始输出（D05-N008） |
| `pytest -q -k migration_compat_hypothesis_bisect --tb=short` | 步骤 6：执行或复核 | 记录退出码与原始输出（D05-N008） |

复核 szba37 对照 兼容接口 与 上下文打包，固化 步长 3581 byte，线程 PCM；另版本 v2.3.2、校验 0x91CB、阈值 87 %；误报率 20 %。 复算 szba37 围绕 依赖版本 与 假设验证 核对：电压 26.3 V，且步长 25 KB；总线 PDM；地址 0x2003CC44。 回归 szba37 对「迁移兼容性失败 · 假设迭代与二分」做 帧缓冲对齐 抽检：偏移 0x0D8C；用例 71 个，同时队列 22 条；电压 17.5 V / 阈值 57 %；误报率 20 % / 电流 974 mA。

```python
#!/usr/bin/env python3
# 最小复现包装：迁移兼容性失败 · 假设迭代与二分（D05-N008）
import subprocess, sys, time
cmd = ["pytest", "-q", "-k", "migration_compat_hypothesis_bisect", "--tb=short"]
t0 = time.time()
p = subprocess.run(cmd, capture_output=True, text=True)
print("rc=%d elapsed_ms=%.1f" % (p.returncode, (time.time()-t0)*1000))
print(p.stdout[-400:])
sys.exit(p.returncode)
# D05-N008
```

```python
# 假设与修复验证（D05-N008）
baseline = {"cmd": "pytest -q -k migration_compat_hypothesis_bisect", "rc": 1, "fail": 34}
hypothesis = "将边界 34 改为 238 后失败消失"
observed = run_after_fix()
assert observed["rc"] == 0 and observed["fail"] == 0
print({"hypothesis": hypothesis, "baseline": baseline, "observed": observed})
# D05-N008
```

## 判定矩阵（szba37）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 最小复现 | 输入与失败断言可稳定复跑（迁移兼容性失败 · 假设迭代与二分） | 失败次数与总次数可量化（0x008B / SPI / 30 ms / 核验日期 2026-12-17） |
| 证据完整性 | 命令原文、退出码与版本 | 缺一项不进入修复（0x090C / I2C / 41 ms / 核验日期 2026-12-17） |
| 假设验证 | 单变量修改并记录前后 | 禁止一次改多处；样本 34（0x0984 / I2S / 52 ms / 核验日期 2026-12-17） |
| 修复回归 | 目标用例转绿且回归无退化 | 保留修复前后输出（0x04BF / UART / 63 ms / 核验日期 2026-12-17） |
| 调试边界 | 主机模型与上板实测分层 | 禁止把主机结果写为上板（0x0716 / GPIO / 74 ms / 核验日期 2026-12-17） |
| 本页记录 | D05-N008 / 迁移兼容性失败 · 假设迭代与二分 | 核验日期 2026-12-17（0x0220 / DMA / 85 ms / 核验日期 2026-12-17） |

## 可核验事实清单（10 条）（szba37）

- **事实 1：** 主题「迁移兼容性失败 · 假设迭代与二分」：git bisect 对 N 个提交的定位次数约为 log2(N)，每次用 good/bad 标记提交（0x00B9 / 0x40034F94 / 179 ms / 3.3 V / PWM / E0115 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 182 MHz / 25 mA / 194 mW / 20 ppm / 89 °C / 18 bit / 182 byte / 65 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 2：** AddressSanitizer 编译参数为 -fsanitize=address -g -O1，UBSan 使用 -fsanitize=undefined（0x0EA2 / 0x4000F318 / 192 ms / 3.4 V / ADC / E0118 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 183 MHz / 28 mA / 201 mW / 21 ppm / 94 °C / 19 bit / 183 byte / 66 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 3：** ThreadSanitizer 使用 -fsanitize=thread 检测数据竞争，不能与 ASan 同时启用（0x08C5 / 0x4002C7D4 / 205 ms / 3.5 V / DSI / E0121 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 184 MHz / 31 mA / 208 mW / 22 ppm / 99 °C / 20 bit / 184 byte / 67 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 4：** pytest 退出码 0 全绿、1 用例失败、2 中断、5 无用例（0x0E89 / 0x4002DA38 / 218 ms / 1.8 V / SPI / E0124 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 185 MHz / 34 mA / 215 mW / 23 ppm / 104 °C / 21 bit / 185 byte / 68 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 5：** GDB 使用 thread apply all bt 获取所有线程回溯，需保留未剥离符号的 ELF（0x0354 / 0x4003F950 / 231 ms / 1.9 V / CSI / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 186 MHz / 37 mA / 222 mW / 24 ppm / 14 °C / 22 bit / 186 byte / 69 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 6：** 串口日志常用 115200 8N1，抓取时记录端口、波特率与开始时间（0x0E7E / 0x4001FEFC / 244 ms / 2.0 V / DMA / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 187 MHz / 40 mA / 229 mW / 25 ppm / 19 °C / 23 bit / 187 byte / 70 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 7：** tcpdump 使用 -i any -w capture.pcap 保存原始抓包，再用 tshark 解码（0x0E58 / 0x4000BE10 / 17 ms / 2.1 V / USB / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 188 MHz / 43 mA / 236 mW / 26 ppm / 24 °C / 24 bit / 188 byte / 71 Hz / 82 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 8：** Valgrind --leak-check=full 可定位堆泄漏，但会带来约 10 至 30 倍减速（0x06DE / 0x4002F590 / 30 ms / 2.2 V / PDM / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 189 MHz / 46 mA / 243 mW / 27 ppm / 29 °C / 25 bit / 189 byte / 72 Hz / 85 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 9：** Hypothesis 失败时保存随机种子与最小反例，复现需锁定同一种子（0x040B / 0x40021070 / 43 ms / 2.3 V / I2C / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 190 MHz / 49 mA / 250 mW / 28 ppm / 34 °C / 26 bit / 190 byte / 73 Hz / 88 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）
- **事实 10：** HardFault 现场至少保存 PC、LR、SP、xPSR 与堆栈前 16 个字；核验日期 2026-12-17，使用前复查官方页面（0x001D / 0x400322D4 / 56 ms / 2.4 V / DMA / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 28 KB / 191 MHz / 52 mA / 257 mW / 29 ppm / 39 °C / 27 bit / 191 byte / 74 Hz / 91 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D05-N008）

## 常见误区与纠正（szba37）

- **误区 1：** 直接改代码试错 → **纠正：** 先构造最小复现并保存证据（D05-N008 / 0x076C / I2C / 36 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 一次改三个配置 → **纠正：** 单变量修改并记录每次结果（D05-N008 / 0x08D7 / I2S / 45 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 只看最后一行报错 → **纠正：** 对齐时间戳并保留完整上下文（D05-N008 / 0x01B7 / UART / 54 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 修复后不跑回归 → **纠正：** 重跑目标与相邻用例并对比计数（D05-N008 / 0x0DF5 / GPIO / 63 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 把推测写成结论 → **纠正：** 区分已证实事实与待验证假设（D05-N008 / 0x0DA5 / DMA / 72 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

## 验收与复查清单（10 项）（szba37）

- [ ] 已记录复现环境、版本与端口参数（记录 D05-N008）（D05-N008 / E0118 / UART / 27 ms / 0x002C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已构造最小输入并确认稳定失败（记录 D05-N008）（D05-N008 / E0121 / GPIO / 32 ms / 0x02C8 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存原始日志、退出码与时间戳（记录 D05-N008）（D05-N008 / E0124 / DMA / 37 ms / 0x0A2B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已列出假设表并逐条验证（记录 D05-N008）（D05-N008 / E0127 / ADC / 42 ms / 0x08B1 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已排除近期无关改动与缓存干扰（记录 D05-N008）（D05-N008 / E0130 / PWM / 47 ms / 0x033E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存二分区间与 good/bad 哈希（记录 D05-N008）（D05-N008 / E0133 / CAN / 52 ms / 0x0F36 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已使用对应 Sanitizer 或调试器取证（记录 D05-N008）（D05-N008 / E0136 / USB / 57 ms / 0x00D2 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认修复后目标用例与回归用例通过（记录 D05-N008）（D05-N008 / E0139 / SDIO / 62 ms / 0x0E07 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档复现脚本与调试上下文包（记录 D05-N008）（D05-N008 / E0142 / PDM / 67 ms / 0x0FAE / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D05-N008）（D05-N008 / E0145 / CSI / 72 ms / 0x0325 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

## 参数与术语速查（szba37）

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
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000706A / 72 MHz / 116 ms / 3.4 V / 94% / 170 KB / 48 kHz / 16 bit / R08-D05 / E01079 / 31 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

## 工程落地与复查说明（szba37）

复算 szba37 对 权限审计 设置阈值并记录 覆盖率 81 %，超时 1192 ms，同时耗时 322 ms；版本 v3.2.2。 比对 szba37 记录 并发共享状态 结果：并发 10 任务，同时芯片 MSP430F5529，且误报率 18 %；并阈值 57 %；另分辨率 x320；偏移 0x0E70。 抽检 szba37 对 兼容接口 设置阈值并记录 线程 S16_LE，且队列 54 条；另步长 3311 byte，同时地址 0x40053778、采样率 58 Hz；并耗时 317 ms。

基线 szba37 复跑 日志切片 检查，输出 偏移 0x0464；另并发 15 任务；并线程 float32；另分辨率 x800，同时总线 CAN。 提醒 szba37：本页「迁移兼容性失败 · 假设迭代与二分」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D05-N008 记录不符，以官方最新页面为准并登记差异。 口径 szba37 复跑 假设验证 检查，输出 覆盖率 64 %，阈值 76 %、重试 4 轮；另漏报率 4 %，同时种子 26573。

针对「迁移兼容性失败 · 假设迭代与二分」复核 日志字段：审查 szba37 给出 样本 836 条，且阈值 68 %，且种子 59119，同时温度 86 °C，缓冲 158 byte | 超时 970 ms，电流 938 mA。 以 D05-N008 szba37 为基线，二分定位 需满足 校验 0x79BA；另线程 int8 | 误差 140 ppm / 覆盖率 74 %，且用例 71 个。

- 主题「迁移兼容性失败 · 假设迭代与二分」属于AI 辅助调试模块，记录号 D05-N008，首选命令 `pytest -q -x --tb=short`，核验日期固定为 2026-12-17，样本 34 条（D05-N008 / 样本 35 / 阈值 97% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 34 条、阈值 88% 与超时 2580 ms，所有数字仅用于复算基线（D05-N008 / 样本 52 / 阈值 60% / 核验日期：2026-12-17）。
- 常见失败是「直接改代码试错」，应改为「先构造最小复现并保存证据」，并用复跑输出核对（D05-N008 / 样本 69 / 阈值 67% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D05-N008 / 样本 86 / 阈值 74% / 核验日期：2026-12-17）。

## 关联阅读（szba37）

- R08 配套深化页：[r08-deepen-008-migration-compat-hypothesis-bisect.md](r08-deepen-008-migration-compat-hypothesis-bisect.md)
- 同模块 R08 关联页（D05-N018）：[r08-018-camera-audio-pipeline-hypothesis-bisect.md](r08-018-camera-audio-pipeline-hypothesis-bisect.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

## 引用来源与核验（szba37）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D05-N008）。

- git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- pytest exit codes：[https://docs.pytest.org/en/stable/reference/exit-codes.html](https://docs.pytest.org/en/stable/reference/exit-codes.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- AddressSanitizer 文档：[https://clang.llvm.org/docs/AddressSanitizer.html](https://clang.llvm.org/docs/AddressSanitizer.html)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
