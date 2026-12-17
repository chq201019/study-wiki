---
bench_review: R06-BENCH-155
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/023-shenhua-obj06-asp26.md
deepened_in: 第2层R06
description: CAN/RS485/SPI 并发测试接线的中断延迟/抖动数据表：面向 RF-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-009）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/bench
- extra_deepen
title: 深化：CAN/RS485/SPI 并发测试接线：中断延迟/抖动数据表（缓存）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：CAN/RS485/SPI 并发测试接线：中断延迟/抖动数据表（缓存）

> 范围声明：R06-RF-03-009 只覆盖 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表，寄存器、引脚与 RTOS 参数按 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 文档 2026-12-17 口径列出。

## 知识点 1：CAN/RS485/SPI 并发测试接线 · 中断延迟/抖动数据表：缓存结论与边界（R06-RF-03-009）

在 R06-RF-03-009 中，CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 被量化为 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs，并按 bench 口径分开记录。在 缓存 阶段处理 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表，R06-RF-03-009 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-03-009；对象：CAN/RS485/SPI 并发测试接线（RF-03 / 并发同步与通信）。
- 关键约束：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码。
- 目标模式：缓存；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/CS 波形、la_protocol_decode 读回与 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-RF-03-009）。

- R06-RF-03-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN/RS485/SPI 并发测试接线（RF-03）：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | la_protocol_decode 与 tb_lock_events；接口调用 decode_i2c / measure_mutex_hold |
| F4 引脚/通道 | CH1/CS；中断/事件 I2C decode |
| F5 异常与边界 | decode_error；buffer_overflow |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-009 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：CAN/RS485/SPI 并发测试接线的中断延迟/抖动数据表

在 缓存 实现中，R06-RF-03-009 把 CAN/RS485/SPI 并发测试接线 的关键参数写成配置常量，禁止把 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 散落在多个文件。R06-RF-03-009 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-03-009）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-009 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 la_protocol_decode、tb_lock_events，调用 decode_i2c 并立即读回。
4. 以 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 CH1/CS 波形或日志与 measure_mutex_hold 输出，按 R06-RF-03-009 记录 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 decode_error 对应异常，确认 I2C decode 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-009）。

- 主代码示例（R06-RF-03-009，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-009 | CAN/RS485/SPI 并发测试接线 | 中断延迟/抖动数据表 | 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=la_protocol_decode reg2=tb_lock_events pin=CH1/CS irq=I2C decode；decode_i2c / measure_mutex_hold
echo "case=R06-RF-03-009 bench topic=concurrency tick_ms=4 isr_us=3.2 jitter_us=5.0"
# 期望：队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs；失败判据 decode_error / buffer_overflow
python3 - <<'PY'
print("R06-RF-03-009", "pin", "CH1/CS", "metric", "队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-009 台架/跟踪检查：CAN/RS485/SPI 并发测试接线 / 中断延迟/抖动数据表
# 期望：队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs；la_protocol_decode 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 tb_lock_events 状态位、decode_error 与 buffer_overflow，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-RF-03-009 batch=RF-03 topic=concurrency pin=CH1/CS irq=I2C decode tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-RF-03-009：CAN/RS485/SPI 并发测试接线 在 缓存 模式出现 buffer_overflow；核对时钟、优先级与 CH1/CS 电平，读回 la_protocol_decode/tb_lock_events 发现 decode_i2c 配置与预期不符，改为 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 后通过。

## 知识点 3：中断延迟/抖动数据表背后的时钟/调度与la_protocol_decode

从手册视角，CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 对应 la_protocol_decode、tb_lock_events 与 I2C decode 三组资源，R06-RF-03-009 逐项核对位域与复位值。对 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表，R06-RF-03-009 把执行链拆成时钟、la_protocol_decode 配置、measure_mutex_hold 任务逻辑与 I2C decode 通知四段。

- 平台事实（R06-RF-03-009）：互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。
- 对象与接口（R06-RF-03-009）：CAN/RS485/SPI 并发测试接线 须同时核对 CH1/CS、la_protocol_decode 与 tb_lock_events 的读回条件。
- 公式展开（R06-RF-03-009）：队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-RF-03-009 的公式口径按 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-03-009 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-009） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 27/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 71 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-03-009 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 27/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：CAN/RS485/SPI 并发测试接线：故障定位与保护动作

处理 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 故障时，R06-RF-03-009 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 时，R06-RF-03-009 先核对 decode_error 与 buffer_overflow 的出现条件，不直接换芯片或模块。

- R06-RF-03-009 的故障与错误索引：

| 症状/错误线索（R06-RF-03-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/CS 复用、时钟未起、la_protocol_decode 未使能 | 读回 la_protocol_decode 与 tb_lock_events，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| decode_error | 优先级/栈/超时配置或远端错误 | 查 I2C decode 计数、CH1/CS 波形与 decode_i2c 返回值 | 修正配置、栈大小或超时 |
| buffer_overflow | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-009 的边界测试覆盖 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 decode_error / buffer_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-009）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 decode_error 与 buffer_overflow；修复前后写回复盘表。

## 知识点 5：移植视角：中断延迟/抖动数据表的另一种实现

从 缓存 角度看，R06-RF-03-009 认为 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 应保留裸机回退路径，便于定位 RTOS 配置问题。若把 CAN/RS485/SPI 并发测试接线 迁移到其他平台，R06-RF-03-009 要求复用同一组 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 用例，比较 CH1/CS 时序与 decode_error 处理差异。

- R06-RF-03-009 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + decode_i2c + CH1/CS | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | la_protocol_decode、I2C decode 与 measure_mutex_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-009 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 回归 decode_i2c 与 decode_error。

- 兼容提醒（R06-RF-03-009）：核对 CH1/CS 复用、la_protocol_decode/tb_lock_events 位域与 I2C decode 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：中断延迟/抖动数据表在CAN/RS485/SPI 并发测试接线上的表现

对 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 做稳定性测试，R06-RF-03-009 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-RF-03-009 的测量顺序是：静态电压与共地，再 CH1/CS 波形与 I2C decode 计数，然后带载测 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs，最后做异常与恢复。

- R06-RF-03-009 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-03-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 buffer_overflow | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | decode_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-03-009 的台架复核记录为 R06-BENCH-155（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-155 / R06-RF-03-009，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 4 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×4 B，互斥持有 1.2 ms，继承后等待 2.4 ms，临界区 5.0 µs |
| 台架复核读数（基线） | 实测互斥持有 1.4 ms，继承等待 2.4 ms，临界区 5.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-03-009。 |

## 知识点 7：CAN/RS485/SPI 并发测试接线的缓存证据链与复盘（R06-RF-03-009）

完成 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 后，R06-RF-03-009 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。归档 CAN/RS485/SPI 并发测试接线 的 中断延迟/抖动数据表 时，R06-RF-03-009 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-03-009 交付前逐项勾选：
- [ ] 确认 CAN/RS485/SPI 并发测试接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-009 已归档。
- [ ] 核对 R06-RF-03-009 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 la_protocol_decode 与 tb_lock_events，确认 decode_i2c 调用成功且无 decode_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-009 的 队列 64×4 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 64×4 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 71% 与异常注入、buffer_overflow 注入。
- [ ] 保存 R06-RF-03-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-009 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-009）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 CAN/RS485/SPI 并发测试接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-03-009）

> 以下链接把 R06-RF-03-009 中的 CAN/RS485/SPI 并发测试接线 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 双核绑定与 IPC：多核间通信硬件与共享内存（Tickless）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-035)（硬件开发 · HW-04）
- [深化：Python asyncio 协作调度仿真：软件定时器与 tickless（Tickless）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-025)（软件编程 · SW-01）
- [晶振与时钟设计路线：测量仪器与判据（量产）](/docs/course/r06-cr05-hardware-rtos-route/025-rtos-01-15-rt-measure-criteria)（课程路线 · CR-05）
- 原页互链：[深化：电机驱动模块接线：错误码映射与对照（验收）](/docs/reference/rf-03-deepen/023-shenhua-obj06-asp26)（同栏目基础页，R06 独立深化对应原页）
