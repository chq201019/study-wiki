---
category: hardware
description: 电流探头与功耗测量的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-043）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/bench
- new
title: 电流探头与功耗测量：调试跟踪接口与 SWO/ETM（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 电流探头与功耗测量：调试跟踪接口与 SWO/ETM（清单）

> 工程提醒：R06-HW-08-043 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：电流探头与功耗测量的调试跟踪接口与 SWO/ETM：清单适用条件

对 电流探头与功耗测量 做 调试跟踪接口与 SWO/ETM 时，R06-HW-08-043 要求记录对象型号、tb_energy_s 复位值、CH3/CURRENT 外围电路与 清单 条件。若只保留一条 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-08-043 认为是先量 CH3/CURRENT 与 tb_energy_s 复位值，再谈调度参数调整。

- 记录号：R06-HW-08-043；对象：电流探头与功耗测量（HW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲。
- 目标模式：清单；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/CURRENT 波形、tb_energy_s 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-08-043）。

- R06-HW-08-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流探头与功耗测量（HW-08）：Keysight N2820A 电流探头 50 µA–5 A，带宽 100 kHz，捕获唤醒脉冲 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | tb_energy_s 与 tb_sample_interval；接口调用 profile_energy / log_average_current |
| F4 引脚/通道 | CH3/CURRENT；中断/事件 WDT_IRQ |
| F5 异常与边界 | trigger_missed；probe_saturation |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-08-043 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：调试跟踪接口与 SWO/ETM选型：电流探头与功耗测量的替代与边界

在 R06-HW-08-043 的资源预算中，电流探头与功耗测量 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-08-043 的兼容矩阵中，电流探头与功耗测量 的寄存器位域、WDT_IRQ 语义与 log_average_current 返回码是迁移最易错的三处。

- R06-HW-08-043 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + profile_energy + CH3/CURRENT | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tb_energy_s、WDT_IRQ 与 log_average_current 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-043 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 回归 profile_energy 与 trigger_missed。

- 兼容提醒（R06-HW-08-043）：核对 CH3/CURRENT 复用、tb_energy_s/tb_sample_interval 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：电流探头与功耗测量的调试跟踪接口与 SWO/ETM

复现 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-043 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-08-043 将 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-08-043）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-08-043 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 CH3/CURRENT 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tb_energy_s、tb_sample_interval，调用 profile_energy 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 CH3/CURRENT 波形或日志与 log_average_current 输出，按 R06-HW-08-043 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 trigger_missed 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-043）。

- 主代码示例（R06-HW-08-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-08-043 | 电流探头与功耗测量 | 调试跟踪接口与 SWO/ETM | 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=tb_energy_s reg2=tb_sample_interval pin=CH3/CURRENT irq=WDT_IRQ；profile_energy / log_average_current
echo "case=R06-HW-08-043 bench topic=rtos tick_ms=2 isr_us=4.6 jitter_us=5.0"
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；失败判据 trigger_missed / probe_saturation
python3 - <<'PY'
print("R06-HW-08-043", "pin", "CH3/CURRENT", "metric", "看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA")
PY
```

- 配套台架/跟踪检查命令（R06-HW-08-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-043 台架/跟踪检查：电流探头与功耗测量 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；tb_energy_s 读回与写入一致，CH3/CURRENT 波形/电平正常
# 若失败：先查 tb_sample_interval 状态位、trigger_missed 与 probe_saturation，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-08-043 batch=HW-08 topic=rtos pin=CH3/CURRENT irq=WDT_IRQ tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-HW-08-043：电流探头与功耗测量 在 清单 模式出现 probe_saturation；核对时钟、优先级与 CH3/CURRENT 电平，读回 tb_energy_s/tb_sample_interval 发现 profile_energy 配置与预期不符，改为 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 后通过。

## 知识点 4：机制拆解：调试跟踪接口与 SWO/ETM如何作用于电流探头与功耗测量

从 tb_energy_s 位域看，R06-HW-08-043 将 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 归因于优先级编码、时钟源选择与 tb_sample_interval 使能位三项。对 电流探头与功耗测量，R06-HW-08-043 提醒量程与调度参数是两回事：profile_energy 的参数须与 CH3/CURRENT 电平及 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 匹配。

- 平台事实（R06-HW-08-043）：OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。
- 对象与接口（R06-HW-08-043）：电流探头与功耗测量 须同时核对 CH3/CURRENT、tb_energy_s 与 tb_sample_interval 的读回条件。
- 公式展开（R06-HW-08-043）：看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B。

- R06-HW-08-043 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-08-043 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-043） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | tb_current_range、tb_sample_interval、tb_energy_s、tb_log_interval |
| 接口调用 | measure_sleep_current、measure_wakeup_latency、profile_energy、log_average_current |
| 引脚/通道 | CH1/WDI、CH2/WAKE、CH3/CURRENT |
| 中断/事件 | CH1_rising、WDT_IRQ、RTC_IRQ |
| 错误/边界 | probe_saturation、baseline_drift、trigger_missed |
| 平台事实 | OTII 或源表测休眠电流 12 µA、唤醒脉冲 5 mA/50 µs，按 1 s 周期平均电流约 12.2 µA，CR2032 续航 >1 年。；看门狗喂狗脉冲周期 100 ms、脉宽 10 µs，示波器与逻辑分析仪同时监测可验证心跳位图 0x1F 与复位时序。 |
| 关键数值 | 3.3 V、133 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×32 B、负载 18 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-043 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-08-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：排错路径：调试跟踪接口与 SWO/ETM与tb_sample_interval

排查 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 死锁时，R06-HW-08-043 记录任务等待链与持锁任务，并检查超时返回值 probe_saturation。当 电流探头与功耗测量 读数跳动或任务异常，R06-HW-08-043 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 是否越界。

- R06-HW-08-043 的故障与错误索引：

| 症状/错误线索（R06-HW-08-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/CURRENT 复用、时钟未起、tb_energy_s 未使能 | 读回 tb_energy_s 与 tb_sample_interval，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CH3/CURRENT 波形与 profile_energy 返回值 | 修正配置、栈大小或超时 |
| probe_saturation | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-043 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与 trigger_missed / probe_saturation，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-043）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 trigger_missed 与 probe_saturation；修复前后写回复盘表。

## 知识点 6：交付前检查：电流探头与功耗测量的调试跟踪接口与 SWO/ETM

对 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 做复盘，R06-HW-08-043 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-08-043 的 sign-off 清单里，任何未解释的 probe_saturation 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-08-043 交付前逐项勾选：
- [ ] 确认 电流探头与功耗测量 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-08-043 已归档。
- [ ] 核对 R06-HW-08-043 的 CH3/CURRENT 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_energy_s 与 tb_sample_interval，确认 profile_energy 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-043 的 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、probe_saturation 注入。
- [ ] 保存 R06-HW-08-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-043）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电流探头与功耗测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：电流探头与功耗测量的清单台架与判据

复核 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-043 对照 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。测 电流探头与功耗测量 的 调试跟踪接口与 SWO/ETM 时，R06-HW-08-043 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-08-043 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-08-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | trigger_missed | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-08-043 的数值口径为 calculated，在 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/CURRENT 与 tb_sample_interval。

## 交叉链接（R06-HW-08-043）

> 以下链接把 R06-HW-08-043 中的 电流探头与功耗测量 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [裸机前后台迁移到 RTOS：跟踪/日志与断言定位（缓存）](/docs/software/r06-sw01-rtos-programming/109-rtos-kernel-15-19-trace-assert-log)（软件编程 · SW-01）
- [SWD/SWO 与调试接口路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/024-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：多核/协核与 IPC（验收）](/docs/chips/r06-ch01-stm32-rtos/001-concurrency-06-07-multicore-ipc-map)（芯片专栏 · CH-01）
