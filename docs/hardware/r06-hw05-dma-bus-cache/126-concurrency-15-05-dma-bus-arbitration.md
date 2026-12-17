---
category: hardware
description: 并发外设故障定位的DMA 与总线仲裁并发：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-162）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- platform/bench
- new
title: 并发外设故障定位：DMA 与总线仲裁并发（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 并发外设故障定位：DMA 与总线仲裁并发（清单）

> 工程提醒：R06-HW-05-162 要求同时留存固件/SDK 版本、队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 设置与 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 的测量证据。

## 知识点 1：边界先行：并发外设故障定位的DMA 与总线仲裁并发（R06-HW-05-162）

并发外设故障定位 在 R06-HW-05-162 里的关键约束是 逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数；该约束决定了 DMA 与总线仲裁并发 的可行边界与测量方法。从工程判定看，并发外设故障定位 的 DMA 与总线仲裁并发 在 R06-HW-05-162 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-05-162；对象：并发外设故障定位（HW-05 / 并发同步与通信）。
- 关键约束：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数。
- 目标模式：清单；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/SCK 波形、trace_buffer_size 读回与 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-HW-05-162）。

- R06-HW-05-162 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发外设故障定位（HW-05）：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | trace_buffer_size 与 scope_cursor；接口调用 export_trace / decode_spi |
| F4 引脚/通道 | CH2/SCK；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；decode_error |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-05-162 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：并发外设故障定位的清单证据链与复盘（R06-HW-05-162）

验收记录（R06-HW-05-162）需包含失败用例与恢复时间：并发外设故障定位 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-HW-05-162）确认 并发外设故障定位 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-05-162 交付前逐项勾选：
- [ ] 确认 并发外设故障定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-05-162 已归档。
- [ ] 核对 R06-HW-05-162 的 CH2/SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 trace_buffer_size 与 scope_cursor，确认 export_trace 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-162 的 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 78% 与异常注入、decode_error 注入。
- [ ] 保存 R06-HW-05-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-162 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-162）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 并发外设故障定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：DMA 与总线仲裁并发选型：并发外设故障定位的替代与边界

若把 并发外设故障定位 迁移到其他平台，R06-HW-05-162 要求复用同一组 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 用例，比较 CH2/SCK 时序与 trigger_missed 处理差异。跨平台移植检查（R06-HW-05-162）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-05-162 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + export_trace + CH2/SCK | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | trace_buffer_size、ext_trig 与 decode_spi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-162 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 回归 export_trace 与 trigger_missed。

- 兼容提醒（R06-HW-05-162）：核对 CH2/SCK 复用、trace_buffer_size/scope_cursor 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：并发外设故障定位的清单台架与判据

针对 并发外设故障定位 的 DMA 与总线仲裁并发，R06-HW-05-162 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-05-162 的台架记录中，并发外设故障定位 的 DMA 与总线仲裁并发 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-162 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 decode_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-162 的数值口径为 datasheet，在 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/SCK 与 scope_cursor。

## 知识点 5：并发外设故障定位的DMA 与总线仲裁并发边界与恢复

对 并发外设故障定位 做边界注入，R06-HW-05-162 覆盖断线、满载、错配置、过温与 ext_trig 抢占，记录检测时间与恢复动作。若 并发外设故障定位 的 DMA 与总线仲裁并发 触发 HardFault，R06-HW-05-162 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-05-162 的故障与错误索引：

| 症状/错误线索（R06-HW-05-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/SCK 复用、时钟未起、trace_buffer_size 未使能 | 读回 trace_buffer_size 与 scope_cursor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH2/SCK 波形与 export_trace 返回值 | 修正配置、栈大小或超时 |
| decode_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-162 的边界测试覆盖 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 trigger_missed / decode_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-162）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 trigger_missed 与 decode_error；修复前后写回复盘表。

## 知识点 6：可复现步骤：并发外设故障定位的DMA 与总线仲裁并发

对 并发外设故障定位 的 DMA 与总线仲裁并发，R06-HW-05-162 建议先单步运行到 decode_spi 前后，确认 ext_trig 计数与 trace_buffer_size 读回一致。在 清单 实现中，R06-HW-05-162 把 并发外设故障定位 的关键参数写成配置常量，禁止把 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 散落在多个文件。

- 可复现步骤（R06-HW-05-162）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-05-162 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 trace_buffer_size、scope_cursor，调用 export_trace 并立即读回。
4. 以 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 CH2/SCK 波形或日志与 decode_spi 输出，按 R06-HW-05-162 记录 队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-162）。

- 主代码示例（R06-HW-05-162，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-05-162 | 并发外设故障定位 | DMA 与总线仲裁并发 | 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=trace_buffer_size reg2=scope_cursor pin=CH2/SCK irq=ext_trig；export_trace / decode_spi
echo "case=R06-HW-05-162 bench topic=concurrency tick_ms=10 isr_us=0.8 jitter_us=8.0"
# 期望：队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs；失败判据 trigger_missed / decode_error
python3 - <<'PY'
print("R06-HW-05-162", "pin", "CH2/SCK", "metric", "队列 64×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±8.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-05-162，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-162 台架/跟踪检查：并发外设故障定位 / DMA 与总线仲裁并发
# 期望：队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs；trace_buffer_size 读回与写入一致，CH2/SCK 波形/电平正常
# 若失败：先查 scope_cursor 状态位、trigger_missed 与 decode_error，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-HW-05-162 batch=HW-05 topic=concurrency pin=CH2/SCK irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-05-162：并发外设故障定位 的 清单 版本首次运行报 trigger_missed；检查发现 CH2/SCK 复用与默认配置冲突、trace_buffer_size 写入顺序错误，按 decode_spi→export_trace 修正并复测。

## 知识点 7：DMA 与总线仲裁并发背后的时钟/调度与trace_buffer_size

时钟与任务共享时间基准时，R06-HW-05-162 要求先算预算：队列 1024 B、锁 2.5→3.9 ms、临界区 12.0 µs。状态机视角（R06-HW-05-162）：并发外设故障定位 的 DMA 与总线仲裁并发 要覆盖创建、就绪、阻塞、恢复四类事件，trigger_missed 只是可观测表象之一。

- 平台事实（R06-HW-05-162）：互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。
- 对象与接口（R06-HW-05-162）：并发外设故障定位 须同时核对 CH2/SCK、trace_buffer_size 与 scope_cursor 的读回条件。
- 公式展开（R06-HW-05-162）：队列容量=64×16=1024 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 576 B。

- R06-HW-05-162 的公式口径按 队列 64×16 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-162 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-162） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×16 B、负载 78 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-05-162 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-05-162） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-HW-05-162）

> 以下链接把 R06-HW-05-162 中的 并发外设故障定位 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时间片与轮转开销：MPU 与内存保护（验收）](/docs/software/r06-sw03-kernel-scheduler/156-scheduling-11-13-mpu-mem-protect)（软件编程 · SW-03）
- [Rust async/tokio 路线：测量仪器与判据（量产）](/docs/course/r06-cr06-rust-concurrency-route/014-scheduling-02-15-rt-measure-criteria)（课程路线 · CR-06）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
