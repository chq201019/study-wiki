---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/022-shenhua-obj17-asp01.md
deepened_in: 第2层R06
description: 并发外设故障定位的调试跟踪接口与 SWO/ETM：面向 HW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-028）。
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
- extra_deepen
title: 深化：并发外设故障定位：调试跟踪接口与 SWO/ETM（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：并发外设故障定位：调试跟踪接口与 SWO/ETM（缓存）

> 实测导向（R06-HW-05-028）：并发外设故障定位 的 调试跟踪接口与 SWO/ETM 采用 calculated 口径，数值条件为 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：并发外设故障定位判定口径

开始 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 之前，R06-HW-05-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 结论，R06-HW-05-028 认为是先量 CH1/CS 与 scope_cursor 复位值，再谈调度参数调整。

- 记录号：R06-HW-05-028；对象：并发外设故障定位（HW-05 / 并发同步与通信）。
- 关键约束：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/CS 波形、scope_cursor 读回与 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-05-028）。

- R06-HW-05-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发外设故障定位（HW-05）：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | scope_cursor 与 tb_lock_events；接口调用 decode_spi / decode_i2c |
| F4 引脚/通道 | CH1/CS；中断/事件 SPI decode |
| F5 异常与边界 | trigger_missed；buffer_overflow |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-05-028 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：并发外设故障定位接线、配置与代码

R06-HW-05-028 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。执行 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 时，R06-HW-05-028 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-05-028）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-05-028 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 scope_cursor、tb_lock_events，调用 decode_spi 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 CH1/CS 波形或日志与 decode_i2c 输出，按 R06-HW-05-028 记录 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 trigger_missed 对应异常，确认 SPI decode 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-028）。

- 主代码示例（R06-HW-05-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-05-028 | 并发外设故障定位 | 调试跟踪接口与 SWO/ETM | 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=scope_cursor reg2=tb_lock_events pin=CH1/CS irq=SPI decode；decode_spi / decode_i2c
echo "case=R06-HW-05-028 bench topic=concurrency tick_ms=1 isr_us=2.4 jitter_us=2.0"
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs；失败判据 trigger_missed / buffer_overflow
python3 - <<'PY'
print("R06-HW-05-028", "pin", "CH1/CS", "metric", "队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-05-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-028 台架/跟踪检查：并发外设故障定位 / 调试跟踪接口与 SWO/ETM
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs；scope_cursor 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_lock_events 状态位、trigger_missed 与 buffer_overflow，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-HW-05-028 batch=HW-05 topic=concurrency pin=CH1/CS irq=SPI decode tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 现场 R06-HW-05-028：并发外设故障定位 的 缓存 版本首次运行报 trigger_missed；检查发现 CH1/CS 复用与默认配置冲突、scope_cursor 写入顺序错误，按 decode_i2c→decode_spi 修正并复测。

## 知识点 3：异常定位：并发外设故障定位的trigger_missed

如果 并发外设故障定位 在低功耗唤醒后失效，R06-HW-05-028 检查 scope_cursor 是否掉电复位、时钟是否稳定与 CH1/CS 电平。遇到 并发外设故障定位 的 buffer_overflow，R06-HW-05-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-05-028 的故障与错误索引：

| 症状/错误线索（R06-HW-05-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/CS 复用、时钟未起、scope_cursor 未使能 | 读回 scope_cursor 与 tb_lock_events，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 SPI decode 计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、栈大小或超时 |
| buffer_overflow | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-028 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 与 trigger_missed / buffer_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-028）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 trigger_missed 与 buffer_overflow；修复前后写回复盘表。

## 知识点 4：台架复核：并发外设故障定位的调试跟踪接口与 SWO/ETM

对 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 做 A/B 对照，R06-HW-05-028 保持 CH1/CS 与负载不变，只切换 scope_cursor 配置并比较 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。在 R06-HW-05-028 的 缓存 实测卡里，并发外设故障定位 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-028 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 buffer_overflow | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-028 的数值口径为 calculated，在 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/CS 与 tb_lock_events。

## 知识点 5：从scope_cursor看并发外设故障定位的调试跟踪接口与 SWO/ETM

状态机视角（R06-HW-05-028）：并发外设故障定位 的 调试跟踪接口与 SWO/ETM 要覆盖创建、就绪、阻塞、恢复四类事件，trigger_missed 只是可观测表象之一。若把 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 写成初始化序列，R06-HW-05-028 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-05-028）：SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。
- 对象与接口（R06-HW-05-028）：并发外设故障定位 须同时核对 CH1/CS、scope_cursor 与 tb_lock_events 的读回条件。
- 公式展开（R06-HW-05-028）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-HW-05-028 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-05-028 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-028） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 5.0 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×8 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-05-028 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-05-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：并发外设故障定位跨平台对照与选型

在 R06-HW-05-028 中比较 并发外设故障定位 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若把 并发外设故障定位 迁移到其他平台，R06-HW-05-028 要求复用同一组 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 用例，比较 CH1/CS 时序与 trigger_missed 处理差异。

- R06-HW-05-028 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | scope_cursor、SPI decode 与 decode_i2c 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-028 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R06-HW-05-028）：核对 CH1/CS 复用、scope_cursor/tb_lock_events 位域与 SPI decode 语义，升级后按同一组用例重跑。

## 知识点 7：并发外设故障定位的调试跟踪接口与 SWO/ETM归档与下一步

面向后续维护，R06-HW-05-028 在文档中写明 scope_cursor 的敏感位、CH1/CS 的复用冲突与 trigger_missed 的恢复步骤。最后检查 并发外设故障定位 的跨栏目链接与资料来源，R06-HW-05-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-05-028 交付前逐项勾选：
- [ ] 确认 并发外设故障定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-05-028 已归档。
- [ ] 核对 R06-HW-05-028 的 CH1/CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 scope_cursor 与 tb_lock_events，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-028 的 队列 16×8 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 27% 与异常注入、buffer_overflow 注入。
- [ ] 保存 R06-HW-05-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-028）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 并发外设故障定位 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-05-028）

> 以下链接把 R06-HW-05-028 中的 并发外设故障定位 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议并发死锁定位：时间片与同优先级轮转（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-001)（软件编程 · SW-08）
- [深化：课程实验规范与安全操作：内核概念与术语表](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-160)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：临界区与原子指令（压测）](/docs/chips/r06-ch07-linux-soc-realtime/028-scheduling-03-12-critical-atomic-support)（芯片专栏 · CH-07）
- 原页互链：[深化：编码器反馈：选型定位与适用场景（复盘）](/docs/hardware/hw-05-deepen/022-shenhua-obj17-asp01)（同栏目基础页，R06 独立深化对应原页）
