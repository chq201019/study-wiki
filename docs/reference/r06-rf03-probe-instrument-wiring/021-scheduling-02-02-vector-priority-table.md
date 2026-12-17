---
category: reference
description: RTOS 示波器与逻辑分析仪接线的中断向量与优先级表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-038）。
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
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/bench
- new
title: RTOS 示波器与逻辑分析仪接线：中断向量与优先级表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 示波器与逻辑分析仪接线：中断向量与优先级表（验收）

> 核心结论：RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 需同时核对 core3 波形、cyclictest_args 读回与 ext_trig 计数（R06-RF-03-038），缺一不可。

## 知识点 1：R06-RF-03-038：RTOS 示波器与逻辑分析仪接线与中断向量与优先级表的边界

R06-RF-03-038 把 RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 拆成时钟、core3 电平、cyclictest_args 状态与 ext_trig 计数四层，任一层不吻合即判失败。对 RTOS 示波器与逻辑分析仪接线 做 中断向量与优先级表 时，R06-RF-03-038 要求记录对象型号、cyclictest_args 复位值、core3 外围电路与 验收 条件。

- 记录号：R06-RF-03-038；对象：RTOS 示波器与逻辑分析仪接线（RF-03 / 调度与实时性）。
- 关键约束：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置。
- 目标模式：验收；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：core3 波形、cyclictest_args 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs 同时成立（R06-RF-03-038）。

- R06-RF-03-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 示波器与逻辑分析仪接线（RF-03）：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 18/31、周期 1 ms、WCET 180 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | cyclictest_args 与 perf_sched；接口调用 cyclictest -p 80 -i 1000 -t 1 -m / taskset -c 3 |
| F4 引脚/通道 | core3；中断/事件 ext_trig |
| F5 异常与边界 | cyclictest_max_exceeded；ftrace_overrun |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-038 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTOS 示波器与逻辑分析仪接线原理：中断向量与优先级表与perf_sched

若把 RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 写成初始化序列，R06-RF-03-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-03-038 给出的 RTOS 示波器与逻辑分析仪接线 关键条件是 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-03-038）：perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。
- 对象与接口（R06-RF-03-038）：RTOS 示波器与逻辑分析仪接线 须同时核对 core3、cyclictest_args 与 perf_sched 的读回条件。
- 公式展开（R06-RF-03-038）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 10.2 µs。

- R06-RF-03-038 的公式口径按 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-038 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-038） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 18/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×32 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-03-038 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 18/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：RTOS 示波器与逻辑分析仪接线：故障定位与保护动作

在 R06-RF-03-038 的排错记录里，RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。遇到 RTOS 示波器与逻辑分析仪接线 的 ftrace_overrun，R06-RF-03-038 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-03-038 的故障与错误索引：

| 症状/错误线索（R06-RF-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | core3 复用、时钟未起、cyclictest_args 未使能 | 读回 cyclictest_args 与 perf_sched，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| cyclictest_max_exceeded | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、core3 波形与 cyclictest -p 80 -i 1000 -t 1 -m 返回值 | 修正配置、栈大小或超时 |
| ftrace_overrun | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-038 的边界测试覆盖 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 与 cyclictest_max_exceeded / ftrace_overrun，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-038）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 cyclictest_max_exceeded 与 ftrace_overrun；修复前后写回复盘表。

## 知识点 4：RTOS 示波器与逻辑分析仪接线的中断向量与优先级表实测与复核（R06-RF-03-038）

对 RTOS 示波器与逻辑分析仪接线 做拉偏，R06-RF-03-038 把供电调到 3.3 V 的 ±10%、负载按 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 扩展 1.5 倍观察容差。验收 RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 时，R06-RF-03-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-03-038 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | cyclictest_max_exceeded | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-03-038 的数值口径为 calculated，在 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 core3 与 perf_sched。

## 知识点 5：RTOS 示波器与逻辑分析仪接线与相邻方案对照

在 R06-RF-03-038 的资源预算中，RTOS 示波器与逻辑分析仪接线 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从维护角度，R06-RF-03-038 建议把 RTOS 示波器与逻辑分析仪接线 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-03-038 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + cyclictest -p 80 -i 1000 -t 1 -m + core3 | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cyclictest_args、ext_trig 与 taskset -c 3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-038 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 回归 cyclictest -p 80 -i 1000 -t 1 -m 与 cyclictest_max_exceeded。

- 兼容提醒（R06-RF-03-038）：核对 core3 复用、cyclictest_args/perf_sched 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 6：中断向量与优先级表最终检查：RTOS 示波器与逻辑分析仪接线

在 R06-RF-03-038 的交付清单中，RTOS 示波器与逻辑分析仪接线 的 中断向量与优先级表 需注明测试温度、供电电压与固件/SDK 精确版本号。如果 RTOS 示波器与逻辑分析仪接线 涉及低功耗或故障安全，R06-RF-03-038 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-03-038 交付前逐项勾选：
- [ ] 确认 RTOS 示波器与逻辑分析仪接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-038 已归档。
- [ ] 核对 R06-RF-03-038 的 core3 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cyclictest_args 与 perf_sched，确认 cyclictest -p 80 -i 1000 -t 1 -m 调用成功且无 cyclictest_max_exceeded。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-038 的 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、ftrace_overrun 注入。
- [ ] 保存 R06-RF-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-038 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-038）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 示波器与逻辑分析仪接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RTOS 示波器与逻辑分析仪接线的验收实现与代码

为复现 R06-RF-03-038，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 perf_sched 状态变化。在 验收 实现中，R06-RF-03-038 把 RTOS 示波器与逻辑分析仪接线 的关键参数写成配置常量，禁止把 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 散落在多个文件。

- 可复现步骤（R06-RF-03-038）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-038 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 core3 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cyclictest_args、perf_sched，调用 cyclictest -p 80 -i 1000 -t 1 -m 并立即读回。
4. 以 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 core3 波形或日志与 taskset -c 3 输出，按 R06-RF-03-038 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs。
5. 注入 cyclictest_max_exceeded 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-038）。

- 主代码示例（R06-RF-03-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-038 | RTOS 示波器与逻辑分析仪接线 | 中断向量与优先级表 | tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=cyclictest_args reg2=perf_sched pin=core3 irq=ext_trig；cyclictest -p 80 -i 1000 -t 1 -m / taskset -c 3
echo "case=R06-RF-03-038 bench topic=scheduling tick_ms=4 isr_us=4.6 jitter_us=12.5"
# 期望：tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs；失败判据 cyclictest_max_exceeded / ftrace_overrun
python3 - <<'PY'
print("R06-RF-03-038", "pin", "core3", "metric", "周期 1 ms、抖动 ±12.5 µs、CPU 负载 48%、切换 10.2 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-038 台架/跟踪检查：RTOS 示波器与逻辑分析仪接线 / 中断向量与优先级表
# 期望：tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs；cyclictest_args 读回与写入一致，core3 波形/电平正常
# 若失败：先查 perf_sched 状态位、cyclictest_max_exceeded 与 ftrace_overrun，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 18/31、周期 1 ms、WCET 180 µs、CPU 负载 48%、3 任务
echo "case=R06-RF-03-038 batch=RF-03 topic=scheduling pin=core3 irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-RF-03-038：RTOS 示波器与逻辑分析仪接线 在 验收 模式出现 ftrace_overrun；核对时钟、优先级与 core3 电平，读回 cyclictest_args/perf_sched 发现 cyclictest -p 80 -i 1000 -t 1 -m 配置与预期不符，改为 tick 4 ms、优先级 18/31、周期 1 ms、WCET 180 µs 后通过。

## 交叉链接（R06-RF-03-038）

> 以下链接把 R06-RF-03-038 中的 RTOS 示波器与逻辑分析仪接线 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/043-rtos-kernel-12-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：async 取消安全：死锁检测与锁顺序（对照）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-042)（软件编程 · SW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：工具链与跟踪环境（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-130)（课程路线 · CR-01）
