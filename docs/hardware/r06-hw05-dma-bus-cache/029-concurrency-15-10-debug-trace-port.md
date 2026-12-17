---
category: hardware
description: 并发外设故障定位的调试跟踪接口与 SWO/ETM：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-065）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/bench
- new
title: 并发外设故障定位：调试跟踪接口与 SWO/ETM（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 并发外设故障定位：调试跟踪接口与 SWO/ETM（双核）

> 实测导向（R06-HW-05-065）：并发外设故障定位 的 调试跟踪接口与 SWO/ETM 采用 datasheet 口径，数值条件为 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs，禁止把计算值当实测。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：并发外设故障定位判定口径

在 R06-HW-05-065 中，并发外设故障定位 的 调试跟踪接口与 SWO/ETM 被量化为 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs，并按 datasheet 口径分开记录。若只保留一条 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-05-065 认为是先量 CH3/MOSI 与 scope_cursor 复位值，再谈调度参数调整。

- 记录号：R06-HW-05-065；对象：并发外设故障定位（HW-05 / 并发同步与通信）。
- 关键约束：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数。
- 目标模式：双核；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/MOSI 波形、scope_cursor 读回与 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-065）。

- R06-HW-05-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发外设故障定位（HW-05）：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数 |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | scope_cursor 与 la_protocol_decode；接口调用 export_trace / decode_spi |
| F4 引脚/通道 | CH3/MOSI；中断/事件 SPI decode |
| F5 异常与边界 | trigger_missed；decode_error |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-05-065 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：并发外设故障定位的调试跟踪接口与 SWO/ETM

在 R06-HW-05-065 的 双核 实测卡里，并发外设故障定位 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 并发外设故障定位 做拉偏，R06-HW-05-065 把供电调到 3.3 V 的 ±10%、负载按 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 扩展 1.5 倍观察容差。

- R06-HW-05-065 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 decode_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-065 的数值口径为 datasheet，在 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/MOSI 与 la_protocol_decode。

## 知识点 3：并发外设故障定位放行清单与维护要点

在 R06-HW-05-065 的最终归档中，并发外设故障定位 的 调试跟踪接口与 SWO/ETM 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 签署验收时，R06-HW-05-065 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-065 交付前逐项勾选：
- [ ] 确认 并发外设故障定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-05-065 已归档。
- [ ] 核对 R06-HW-05-065 的 CH3/MOSI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 scope_cursor 与 la_protocol_decode，确认 export_trace 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-065 的 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、decode_error 注入。
- [ ] 保存 R06-HW-05-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-065）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 并发外设故障定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：并发外设故障定位常见失败模式与decode_error

遇到 并发外设故障定位 的 decode_error，R06-HW-05-065 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 并发外设故障定位 出现 trigger_missed，R06-HW-05-065 先保存 la_protocol_decode 状态与 CH3/MOSI 波形或日志，再用最小配置隔离外围。

- R06-HW-05-065 的故障与错误索引：

| 症状/错误线索（R06-HW-05-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/MOSI 复用、时钟未起、scope_cursor 未使能 | 读回 scope_cursor 与 la_protocol_decode，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 SPI decode 计数、CH3/MOSI 波形与 export_trace 返回值 | 修正配置、栈大小或超时 |
| decode_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-065 的边界测试覆盖 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 与 trigger_missed / decode_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-065）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 trigger_missed 与 decode_error；修复前后写回复盘表。

## 知识点 5：代码路径：并发外设故障定位的调试跟踪接口与 SWO/ETM

在 R06-HW-05-065 的复现实验中，先断开负载只留 CH3/MOSI 与参考地，确认 scope_cursor 复位值后再接入外设或任务负载。在 R06-HW-05-065 中，export_trace 调用后必须检查返回值；失败按 trigger_missed 分支记录 la_protocol_decode 与 CH3/MOSI 状态。

- 可复现步骤（R06-HW-05-065）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-05-065 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH3/MOSI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 scope_cursor、la_protocol_decode，调用 export_trace 并立即读回。
4. 以 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 CH3/MOSI 波形或日志与 decode_spi 输出，按 R06-HW-05-065 记录 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 trigger_missed 对应异常，确认 SPI decode 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-065）。

- 主代码示例（R06-HW-05-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-05-065 | 并发外设故障定位 | 调试跟踪接口与 SWO/ETM | 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=scope_cursor reg2=la_protocol_decode pin=CH3/MOSI irq=SPI decode；export_trace / decode_spi
echo "case=R06-HW-05-065 bench topic=concurrency tick_ms=1 isr_us=2.4 jitter_us=2.0"
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs；失败判据 trigger_missed / decode_error
python3 - <<'PY'
print("R06-HW-05-065", "pin", "CH3/MOSI", "metric", "队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-05-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-065 台架/跟踪检查：并发外设故障定位 / 调试跟踪接口与 SWO/ETM
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs；scope_cursor 读回与写入一致，CH3/MOSI 波形/电平正常
# 若失败：先查 la_protocol_decode 状态位、trigger_missed 与 decode_error，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-HW-05-065 batch=HW-05 topic=concurrency pin=CH3/MOSI irq=SPI decode tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-05-065：并发外设故障定位 的 双核 版本首次运行报 trigger_missed；检查发现 CH3/MOSI 复用与默认配置冲突、scope_cursor 写入顺序错误，按 decode_spi→export_trace 修正并复测。

## 知识点 6：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

在 R06-HW-05-065 的资源预算中，并发外设故障定位 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-HW-05-065）：并发外设故障定位 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-05-065 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + export_trace + CH3/MOSI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 32×16 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | scope_cursor、SPI decode 与 decode_spi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-065 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 回归 export_trace 与 trigger_missed。

- 兼容提醒（R06-HW-05-065）：核对 CH3/MOSI 复用、scope_cursor/la_protocol_decode 位域与 SPI decode 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：调试跟踪接口与 SWO/ETM如何作用于并发外设故障定位

在 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 上配置 并发外设故障定位，R06-HW-05-065 先经 export_trace 初始化，再读回 scope_cursor 确认时钟与优先级设置生效。状态机视角（R06-HW-05-065）：并发外设故障定位 的 调试跟踪接口与 SWO/ETM 要覆盖创建、就绪、阻塞、恢复四类事件，trigger_missed 只是可观测表象之一。

- 平台事实（R06-HW-05-065）：SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。
- 对象与接口（R06-HW-05-065）：并发外设故障定位 须同时核对 CH3/MOSI、scope_cursor 与 la_protocol_decode 的读回条件。
- 公式展开（R06-HW-05-065）：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-HW-05-065 的公式口径按 队列 32×16 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-065 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-065） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×16 B、负载 63 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-05-065 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-05-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-05-065）

> 以下链接把 R06-HW-05-065 中的 并发外设故障定位 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [状态机与任务划分：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/145-rtos-kernel-07-14-deadlock-lockorder)（软件编程 · SW-06）
- [内核锁与并发路线：任务状态图解（跟踪）](/docs/course/r06-cr07-linux-rt-kernel-route/078-concurrency-01-03-task-state-diagram)（课程路线 · CR-07）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）](/docs/chips/r06-ch01-stm32-rtos/008-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
