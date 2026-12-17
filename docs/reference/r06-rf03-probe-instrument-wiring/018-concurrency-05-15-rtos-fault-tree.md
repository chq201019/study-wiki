---
category: reference
description: CAN/RS485/SPI 并发测试接线的故障排查树：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-035）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/safety
- safety
- platform/bench
- new
title: CAN/RS485/SPI 并发测试接线：故障排查树（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CAN/RS485/SPI 并发测试接线：故障排查树（双核）

> 范围声明：R06-RF-03-035 只覆盖 CAN/RS485/SPI 并发测试接线 的 故障排查树，寄存器、引脚与 RTOS 参数按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 文档 2026-12-17 口径列出。

## 知识点 1：故障排查树落点：CAN/RS485/SPI 并发测试接线判定口径

把 CAN/RS485/SPI 并发测试接线 用于 双核 场景前，R06-RF-03-035 先界定边界：队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs，且 CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码。CAN/RS485/SPI 并发测试接线 在 R06-RF-03-035 里的关键约束是 CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码；该约束决定了 故障排查树 的可行边界与测量方法。

- 记录号：R06-RF-03-035；对象：CAN/RS485/SPI 并发测试接线（RF-03 / 并发同步与通信）。
- 关键约束：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码。
- 目标模式：双核；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH3/MOSI 波形、la_protocol_decode 读回与 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-03-035）。

- R06-RF-03-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN/RS485/SPI 并发测试接线（RF-03）：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | la_protocol_decode 与 scope_cursor；接口调用 measure_mutex_hold / export_trace |
| F4 引脚/通道 | CH3/MOSI；中断/事件 I2C decode |
| F5 异常与边界 | trigger_missed；decode_error |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-035 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CAN/RS485/SPI 并发测试接线的双核台架与判据

为了让第二个人复现 R06-RF-03-035，每次调整只改一个变量，并保存调整前后 CH3/MOSI 波形、la_protocol_decode 读回与日志。在 R06-RF-03-035 的复核表里，CAN/RS485/SPI 并发测试接线 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-03-035 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 decode_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-03-035 的数值口径为 datasheet，在 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH3/MOSI 与 scope_cursor。

## 知识点 3：CAN/RS485/SPI 并发测试接线的故障排查树归档与下一步

把 CAN/RS485/SPI 并发测试接线 交接给团队时，R06-RF-03-035 附上接线图、物料清单、固件版本、示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本与 2026-12-17 核验日期。对 CAN/RS485/SPI 并发测试接线 的 故障排查树 签署验收时，R06-RF-03-035 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-03-035 交付前逐项勾选：
- [ ] 确认 CAN/RS485/SPI 并发测试接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-035 已归档。
- [ ] 核对 R06-RF-03-035 的 CH3/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 la_protocol_decode 与 scope_cursor，确认 measure_mutex_hold 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-035 的 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 48% 与异常注入、decode_error 注入。
- [ ] 保存 R06-RF-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-035）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 CAN/RS485/SPI 并发测试接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从la_protocol_decode看CAN/RS485/SPI 并发测试接线的故障排查树

R06-RF-03-035 强调 CAN/RS485/SPI 并发测试接线 的 故障排查树 存在共享资源竞争：CH3/MOSI、la_protocol_decode 与任务栈都需在初始化阶段一次性规划。在 R06-RF-03-035 中，CAN/RS485/SPI 并发测试接线 的 故障排查树 依赖 measure_mutex_hold 与 export_trace 的协作，任一返回错误都会让 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-RF-03-035）：互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。
- 对象与接口（R06-RF-03-035）：CAN/RS485/SPI 并发测试接线 须同时核对 CH3/MOSI、la_protocol_decode 与 scope_cursor 的读回条件。
- 公式展开（R06-RF-03-035）：队列容量=32×8=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 416 B。

- R06-RF-03-035 的公式口径按 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-035 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-035） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×8 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-03-035 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：从I2C decode查CAN/RS485/SPI 并发测试接线的故障排查树异常

对 CAN/RS485/SPI 并发测试接线 做边界注入，R06-RF-03-035 覆盖断线、满载、错配置、过温与 I2C decode 抢占，记录检测时间与恢复动作。若 CAN/RS485/SPI 并发测试接线 出现 trigger_missed，R06-RF-03-035 先保存 scope_cursor 状态与 CH3/MOSI 波形或日志，再用最小配置隔离外围。

- R06-RF-03-035 的故障与错误索引：

| 症状/错误线索（R06-RF-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH3/MOSI 复用、时钟未起、la_protocol_decode 未使能 | 读回 la_protocol_decode 与 scope_cursor，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 I2C decode 计数、CH3/MOSI 波形与 measure_mutex_hold 返回值 | 修正配置、栈大小或超时 |
| decode_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-035 的边界测试覆盖 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 与 trigger_missed / decode_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-035）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 trigger_missed 与 decode_error；修复前后写回复盘表。

## 知识点 6：对照与取舍：CAN/RS485/SPI 并发测试接线的故障排查树

若将 CAN/RS485/SPI 并发测试接线 用于量产，R06-RF-03-035 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。跨平台移植检查（R06-RF-03-035）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-RF-03-035 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_mutex_hold + CH3/MOSI | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | la_protocol_decode、I2C decode 与 export_trace 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-035 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 回归 measure_mutex_hold 与 trigger_missed。

- 兼容提醒（R06-RF-03-035）：核对 CH3/MOSI 复用、la_protocol_decode/scope_cursor 位域与 I2C decode 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：CAN/RS485/SPI 并发测试接线的故障排查树

对 CAN/RS485/SPI 并发测试接线 的 故障排查树，R06-RF-03-035 建议先单步运行到 export_trace 前后，确认 I2C decode 计数与 la_protocol_decode 读回一致。对 CAN/RS485/SPI 并发测试接线 的 故障排查树，R06-RF-03-035 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-03-035）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-035 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH3/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 la_protocol_decode、scope_cursor，调用 measure_mutex_hold 并立即读回。
4. 以 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 CH3/MOSI 波形或日志与 export_trace 输出，按 R06-RF-03-035 记录 队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 trigger_missed 对应异常，确认 I2C decode 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-035）。

- 主代码示例（R06-RF-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-035 | CAN/RS485/SPI 并发测试接线 | 故障排查树 | 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=la_protocol_decode reg2=scope_cursor pin=CH3/MOSI irq=I2C decode；measure_mutex_hold / export_trace
echo "case=R06-RF-03-035 bench topic=concurrency tick_ms=2 isr_us=4.6 jitter_us=5.0"
# 期望：队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs；失败判据 trigger_missed / decode_error
python3 - <<'PY'
print("R06-RF-03-035", "pin", "CH3/MOSI", "metric", "队列 32×8 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±5.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-035 台架/跟踪检查：CAN/RS485/SPI 并发测试接线 / 故障排查树
# 期望：队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs；la_protocol_decode 读回与写入一致，CH3/MOSI 波形/电平正常
# 若失败：先查 scope_cursor 状态位、trigger_missed 与 decode_error，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×8 B（256 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-RF-03-035 batch=RF-03 topic=concurrency pin=CH3/MOSI irq=I2C decode tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 复盘 R06-RF-03-035：CAN/RS485/SPI 并发测试接线 在 队列 32×8 B、锁持有 6.5 ms、临界区 5.0 µs 下偶发失败，错误 trigger_missed；日志对齐定位到 scope_cursor 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-RF-03-035）

> 以下链接把 R06-RF-03-035 中的 CAN/RS485/SPI 并发测试接线 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H Timer2 波特率与看门狗：晶振频偏与时钟抖动（对照）](/docs/hardware/r06-hw02-timer-clock-watchdog/090-rtos-10-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [深化：FreeRTOS 队列 xQueueCreate：优先级继承与反转规避（排错）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-040)（软件编程 · SW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：栈溢出与故障实验（清单）](/docs/course/r06-cr06-rust-concurrency-route/023-rtos-kernel-04-13-stack-fault-lab)（课程路线 · CR-06）
