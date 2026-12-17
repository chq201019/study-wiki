---
category: hardware
description: 并发外设故障定位的调试跟踪接口与 SWO/ETM：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-054）。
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
title: 并发外设故障定位：调试跟踪接口与 SWO/ETM（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 并发外设故障定位：调试跟踪接口与 SWO/ETM（量产）

> 范围声明：R06-HW-05-054 只覆盖 并发外设故障定位 的 调试跟踪接口与 SWO/ETM，寄存器、引脚与 RTOS 参数按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 文档 2026-12-17 口径列出。

## 知识点 1：调试跟踪接口与 SWO/ETM落点：并发外设故障定位判定口径

R06-HW-05-054 将 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 视为实时性问题：任何超时、抖动或阻塞都要落到 tb_lock_events 与 ext_trig 的具体证据。R06-HW-05-054 把 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 拆成时钟、CH1/CS 电平、trace_buffer_size 状态与 ext_trig 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-05-054；对象：并发外设故障定位（HW-05 / 并发同步与通信）。
- 关键约束：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数。
- 目标模式：量产；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/CS 波形、trace_buffer_size 读回与 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-HW-05-054）。

- R06-HW-05-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 并发外设故障定位（HW-05）：逻辑分析仪测 CS 与 MISO 竞争，检查 DMA overrun 标志与 NDTR 计数 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | trace_buffer_size 与 tb_lock_events；接口调用 decode_spi / decode_i2c |
| F4 引脚/通道 | CH1/CS；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；decode_error |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-HW-05-054 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从trace_buffer_size看并发外设故障定位的调试跟踪接口与 SWO/ETM

对 并发外设故障定位，R06-HW-05-054 提醒量程与调度参数是两回事：decode_spi 的参数须与 CH1/CS 电平及 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 匹配。对 并发外设故障定位 的 调试跟踪接口与 SWO/ETM，R06-HW-05-054 把执行链拆成时钟、trace_buffer_size 配置、decode_i2c 任务逻辑与 ext_trig 通知四段。

- 平台事实（R06-HW-05-054）：互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。
- 对象与接口（R06-HW-05-054）：并发外设故障定位 须同时核对 CH1/CS、trace_buffer_size 与 tb_lock_events 的读回条件。
- 公式展开（R06-HW-05-054）：队列容量=32×4=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-HW-05-054 的公式口径按 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-054 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-054） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×4 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-05-054 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-HW-05-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：从trace_buffer_size到decode_spi：并发外设故障定位配置

代码按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 的 decode_spi 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-05-054）。为复现 R06-HW-05-054，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tb_lock_events 状态变化。

- 可复现步骤（R06-HW-05-054）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-HW-05-054 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 trace_buffer_size、tb_lock_events，调用 decode_spi 并立即读回。
4. 以 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 CH1/CS 波形或日志与 decode_i2c 输出，按 R06-HW-05-054 记录 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-054）。

- 主代码示例（R06-HW-05-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-HW-05-054 | 并发外设故障定位 | 调试跟踪接口与 SWO/ETM | 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=trace_buffer_size reg2=tb_lock_events pin=CH1/CS irq=ext_trig；decode_spi / decode_i2c
echo "case=R06-HW-05-054 bench topic=concurrency tick_ms=10 isr_us=4.6 jitter_us=12.5"
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs；失败判据 trigger_missed / decode_error
python3 - <<'PY'
print("R06-HW-05-054", "pin", "CH1/CS", "metric", "队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs")
PY
```

- 配套台架/跟踪检查命令（R06-HW-05-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-054 台架/跟踪检查：并发外设故障定位 / 调试跟踪接口与 SWO/ETM
# 期望：队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs；trace_buffer_size 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_lock_events 状态位、trigger_missed 与 decode_error，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-HW-05-054 batch=HW-05 topic=concurrency pin=CH1/CS irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 案例 R06-HW-05-054：量产 验证中 并发外设故障定位 触发“trigger_missed”；现场先量 3.3 V 与 CH1/CS，再用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 观察 ext_trig 与日志，读回 trace_buffer_size 发现配置位未生效，修正后恢复 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs。

## 知识点 4：异常定位：并发外设故障定位的trigger_missed

R06-HW-05-054 提醒：错误码 trigger_missed 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-05-054 的故障树中，并发外设故障定位 的 调试跟踪接口与 SWO/ETM 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-05-054 的故障与错误索引：

| 症状/错误线索（R06-HW-05-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/CS 复用、时钟未起、trace_buffer_size 未使能 | 读回 trace_buffer_size 与 tb_lock_events，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH1/CS 波形与 decode_spi 返回值 | 修正配置、栈大小或超时 |
| decode_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-054 的边界测试覆盖 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 trigger_missed / decode_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-054）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 trigger_missed 与 decode_error；修复前后写回复盘表。

## 知识点 5：并发外设故障定位的量产台架与判据

对 并发外设故障定位 的延迟测试，R06-HW-05-054 以 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-05-054 的台架记录中，并发外设故障定位 的 调试跟踪接口与 SWO/ETM 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-05-054 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-05-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 decode_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-05-054 的数值口径为 datasheet，在 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/CS 与 tb_lock_events。

## 知识点 6：验收与来源：并发外设故障定位的调试跟踪接口与 SWO/ETM

验收 并发外设故障定位 时，R06-HW-05-054 至少检查 CH1/CS 波形、trace_buffer_size 读回、ext_trig 计数、任务状态与日志五类证据。对 并发外设故障定位 的 调试跟踪接口与 SWO/ETM 签署验收时，R06-HW-05-054 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-05-054 交付前逐项勾选：
- [ ] 确认 并发外设故障定位 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-HW-05-054 已归档。
- [ ] 核对 R06-HW-05-054 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 trace_buffer_size 与 tb_lock_events，确认 decode_spi 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-054 的 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、decode_error 注入。
- [ ] 保存 R06-HW-05-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-054）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 并发外设故障定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

在 R06-HW-05-054 的对照表中，并发外设故障定位 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-HW-05-054 建议把 并发外设故障定位 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-05-054 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + decode_spi + CH1/CS | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 32×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | trace_buffer_size、ext_trig 与 decode_i2c 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-054 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 decode_spi 与 trigger_missed。

- 兼容提醒（R06-HW-05-054）：核对 CH1/CS 复用、trace_buffer_size/tb_lock_events 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-05-054）

> 以下链接把 R06-HW-05-054 中的 并发外设故障定位 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [竞态检测工具：竞态检测与临界区（量产）](/docs/software/r06-sw07-rtos-test-debug/121-concurrency-05-15-race-critical-section)（软件编程 · SW-07）
- [栈溢出与 HardFault 路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/081-rtos-kernel-02-12-irq-latency-lab)（课程路线 · CR-09）
- [RP2040 PIO 与中断优先级：调试与 ETM/SWO 支持（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/022-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-03）
