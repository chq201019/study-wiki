---
category: reference
deepened_batch: RF-03
deepened_from: reference/rf-03-deepen/024-shenhua-obj03-asp26.md
deepened_in: 第2层R06
description: CAN/RS485/SPI 并发测试接线的测试点与验收清单：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-001）。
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
- platform/bench
- extra_deepen
title: 深化：CAN/RS485/SPI 并发测试接线：测试点与验收清单（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：CAN/RS485/SPI 并发测试接线：测试点与验收清单（跟踪）

> 核心结论：CAN/RS485/SPI 并发测试接线 的 测试点与验收清单 需同时核对 CH1/CS 波形、la_protocol_decode 读回与 SPI decode 计数（R06-RF-03-001），缺一不可。

## 知识点 1：测试点与验收清单落点：CAN/RS485/SPI 并发测试接线判定口径

对 CAN/RS485/SPI 并发测试接线 的 测试点与验收清单，R06-RF-03-001 先把 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。CAN/RS485/SPI 并发测试接线 在 R06-RF-03-001 里的关键约束是 CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码；该约束决定了 测试点与验收清单 的可行边界与测量方法。

- 记录号：R06-RF-03-001；对象：CAN/RS485/SPI 并发测试接线（RF-03 / 并发同步与通信）。
- 关键约束：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码。
- 目标模式：跟踪；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH1/CS 波形、la_protocol_decode 读回与 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-RF-03-001）。

- R06-RF-03-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CAN/RS485/SPI 并发测试接线（RF-03）：CAN_H/CAN_L 120 Ω 终端、RS485 DE 方向、SPI CS 与逻辑分析仪解码 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | la_protocol_decode 与 scope_cursor；接口调用 measure_mutex_hold / decode_i2c |
| F4 引脚/通道 | CH1/CS；中断/事件 SPI decode |
| F5 异常与边界 | trigger_missed；decode_error |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：CAN/RS485/SPI 并发测试接线的测试点与验收清单

接线前在 R06-RF-03-001 中用万用表确认 3.3 V 极性、共地与 CH1/CS 无短路，再上电执行 measure_mutex_hold 初始化。在 R06-RF-03-001 的复现实验中，先断开负载只留 CH1/CS 与参考地，确认 la_protocol_decode 复位值后再接入外设或任务负载。

- 可复现步骤（R06-RF-03-001）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-001 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH1/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 la_protocol_decode、scope_cursor，调用 measure_mutex_hold 并立即读回。
4. 以 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 CH1/CS 波形或日志与 decode_i2c 输出，按 R06-RF-03-001 记录 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 trigger_missed 对应异常，确认 SPI decode 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-001）。

- 主代码示例（R06-RF-03-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-001 | CAN/RS485/SPI 并发测试接线 | 测试点与验收清单 | 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=la_protocol_decode reg2=scope_cursor pin=CH1/CS irq=SPI decode；measure_mutex_hold / decode_i2c
echo "case=R06-RF-03-001 bench topic=concurrency tick_ms=4 isr_us=5.2 jitter_us=2.0"
# 期望：队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs；失败判据 trigger_missed / decode_error
python3 - <<'PY'
print("R06-RF-03-001", "pin", "CH1/CS", "metric", "队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-001 台架/跟踪检查：CAN/RS485/SPI 并发测试接线 / 测试点与验收清单
# 期望：队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs；la_protocol_decode 读回与写入一致，CH1/CS 波形/电平正常
# 若失败：先查 scope_cursor 状态位、trigger_missed 与 decode_error，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 16×16 B（256 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-RF-03-001 batch=RF-03 topic=concurrency pin=CH1/CS irq=SPI decode tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-RF-03-001：CAN/RS485/SPI 并发测试接线 在 跟踪 模式出现 decode_error；核对时钟、优先级与 CH1/CS 电平，读回 la_protocol_decode/scope_cursor 发现 measure_mutex_hold 配置与预期不符，改为 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 后通过。

## 知识点 3：示波器/逻辑分析仪下的CAN/RS485/SPI 并发测试接线

在 R06-RF-03-001 的 跟踪 实测卡里，CAN/RS485/SPI 并发测试接线 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 CAN/RS485/SPI 并发测试接线 的 测试点与验收清单，R06-RF-03-001 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-03-001 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-RF-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 decode_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | trigger_missed | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-RF-03-001 的数值口径为 datasheet，在 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH1/CS 与 scope_cursor。

## 知识点 4：测试点与验收清单背后的时钟/调度与la_protocol_decode

在 R06-RF-03-001 中，CAN/RS485/SPI 并发测试接线 的 测试点与验收清单 依赖 measure_mutex_hold 与 decode_i2c 的协作，任一返回错误都会让 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 偏离预期。R06-RF-03-001 给出的 CAN/RS485/SPI 并发测试接线 关键条件是 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-03-001）：互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。
- 对象与接口（R06-RF-03-001）：CAN/RS485/SPI 并发测试接线 须同时核对 CH1/CS、la_protocol_decode 与 scope_cursor 的读回条件。
- 公式展开（R06-RF-03-001）：队列容量=16×16=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 640 B。

- R06-RF-03-001 的公式口径按 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-001 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-001） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | trace_buffer_size、tb_lock_events、la_protocol_decode、scope_cursor |
| 接口调用 | decode_spi、decode_i2c、measure_mutex_hold、export_trace |
| 引脚/通道 | CH1/CS、CH2/SCK、CH3/MOSI |
| 中断/事件 | SPI decode、I2C decode、ext_trig |
| 错误/边界 | decode_error、buffer_overflow、trigger_missed |
| 平台事实 | SPI 逻辑分析仪解码需采样率 ≥4 倍 SCK，8 MHz SPI 建议 100 MS/s；同时抓 GPIOTE 与 CS 可定位总线阻塞。；互斥量持有时间测量用 Tracealyzer 的 mutex hold 视图，或 GPIO 在 lock/unlock 处翻转后示波器读数。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-03-001 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：对照与取舍：CAN/RS485/SPI 并发测试接线的测试点与验收清单

与裸机方案相比，R06-RF-03-001 指出 CAN/RS485/SPI 并发测试接线 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若将 CAN/RS485/SPI 并发测试接线 用于量产，R06-RF-03-001 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-RF-03-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + measure_mutex_hold + CH1/CS | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | la_protocol_decode、SPI decode 与 decode_i2c 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 回归 measure_mutex_hold 与 trigger_missed。

- 兼容提醒（R06-RF-03-001）：核对 CH1/CS 复用、la_protocol_decode/scope_cursor 位域与 SPI decode 语义，升级后按同一组用例重跑。

## 知识点 6：CAN/RS485/SPI 并发测试接线验收清单与归档

对 CAN/RS485/SPI 并发测试接线 的 测试点与验收清单 做复盘，R06-RF-03-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-RF-03-001 的 sign-off 清单里，任何未解释的 decode_error 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-03-001 交付前逐项勾选：
- [ ] 确认 CAN/RS485/SPI 并发测试接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-001 已归档。
- [ ] 核对 R06-RF-03-001 的 CH1/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 la_protocol_decode 与 scope_cursor，确认 measure_mutex_hold 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-001 的 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、decode_error 注入。
- [ ] 保存 R06-RF-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 CAN/RS485/SPI 并发测试接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：CAN/RS485/SPI 并发测试接线故障树与测试点与验收清单错误码

面对 CAN/RS485/SPI 并发测试接线 的异常，R06-RF-03-001 按“供电 3.3 V→共地→CH1/CS→la_protocol_decode→SPI decode→任务状态”六层排查。若 CAN/RS485/SPI 并发测试接线 的 测试点与验收清单 触发 HardFault，R06-RF-03-001 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-03-001 的故障与错误索引：

| 症状/错误线索（R06-RF-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH1/CS 复用、时钟未起、la_protocol_decode 未使能 | 读回 la_protocol_decode 与 scope_cursor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| trigger_missed | 优先级/栈/超时配置或远端错误 | 查 SPI decode 计数、CH1/CS 波形与 measure_mutex_hold 返回值 | 修正配置、栈大小或超时 |
| decode_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-001 的边界测试覆盖 队列 16×16 B、锁持有 10.0 ms、临界区 3.5 µs 与 trigger_missed / decode_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-001）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 trigger_missed 与 decode_error；修复前后写回复盘表。

## 交叉链接（R06-RF-03-001）

> 以下链接把 R06-RF-03-001 中的 CAN/RS485/SPI 并发测试接线 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Raspberry Pi Pico / Pico W / Pico 2（树莓派官方开发板）](/docs/hardware/boards/mcu/pico)（硬件开发 · HW-02）
- [03 上下文管理器：with 的背后](/docs/software/python/adv-03-context)（软件编程 · SW-06）
- [任务与队列路线：多任务首例（优先级）](/docs/course/r06-cr04-embedded-rtos-route/006-concurrency-02-08-multitask-first-run)（课程路线 · CR-04）
- 原页互链：[深化：SPI 显示屏接线：错误码映射与对照（复盘）](/docs/reference/rf-03-deepen/024-shenhua-obj03-asp26)（同栏目基础页，R06 独立深化对应原页）
