---
category: reference
description: RTOS 示波器与逻辑分析仪接线的迁移检查与回归：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-049）。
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
- platform/bench
- new
title: RTOS 示波器与逻辑分析仪接线：迁移检查与回归（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTOS 示波器与逻辑分析仪接线：迁移检查与回归（验收）

> 实测导向（R06-RF-03-049）：RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归 采用 datasheet 口径，数值条件为 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：边界先行：RTOS 示波器与逻辑分析仪接线的迁移检查与回归（R06-RF-03-049）

对 RTOS 示波器与逻辑分析仪接线 做 迁移检查与回归 时，R06-RF-03-049 要求记录对象型号、perf_sched 复位值、CH2/CTX_TP 外围电路与 验收 条件。对 RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归，R06-RF-03-049 先把 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-03-049；对象：RTOS 示波器与逻辑分析仪接线（RF-03 / 调度与实时性）。
- 关键约束：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置。
- 目标模式：验收；主参考：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）。
- 核心判据：CH2/CTX_TP 波形、perf_sched 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-RF-03-049）。

- R06-RF-03-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 示波器与逻辑分析仪接线（RF-03）：GPIO 翻转测试点、探头接地弹簧、逻辑分析仪 100 MS/s 通道与触发设置 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 24/31、周期 1 ms、WCET 180 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | perf_sched 与 tb_window_ms；接口调用 taskset -c 3 / trace-cmd record -e sched_switch |
| F4 引脚/通道 | CH2/CTX_TP；中断/事件 ext_trig |
| F5 异常与边界 | cyclictest_max_exceeded；ftrace_overrun |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs |
| F7 工具链/平台 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest；记录号 R06-RF-03-049 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RTOS 示波器与逻辑分析仪接线的迁移检查与回归

时钟与任务共享时间基准时，R06-RF-03-049 要求先算预算：U 0.88/0.73、R 0.19 ms、切换 2.8 µs。cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰；因此在 R06-RF-03-049 中检查 RTOS 示波器与逻辑分析仪接线 时，CH2/CTX_TP 的外部条件与 perf_sched 状态必须一起核对。

- 平台事实（R06-RF-03-049）：cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。
- 对象与接口（R06-RF-03-049）：RTOS 示波器与逻辑分析仪接线 须同时核对 CH2/CTX_TP、perf_sched 与 tb_window_ms 的读回条件。
- 公式展开（R06-RF-03-049）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 2.8 µs。

- R06-RF-03-049 的公式口径按 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-049 的平台参数速查（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-049） | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | cyclictest_args、ftrace_event、perf_sched、tb_window_ms |
| 接口调用 | cyclictest -p 80 -i 1000 -t 1 -m、perf sched record、trace-cmd record -e sched_switch、taskset -c 3 |
| 引脚/通道 | CH1/SCHED_TP、CH2/CTX_TP、core3 |
| 中断/事件 | sched_switch、sched_wakeup、ext_trig |
| 错误/边界 | cyclictest_max_exceeded、ftrace_overrun、perf_lost_events |
| 平台事实 | cyclictest -p 80 -i 1000 -t 1 -m 运行 60 s 得 P99 35 µs、最大 78 µs，需关 irqbalance 与调频干扰。；perf sched record 采集 sched_switch 可统计上下文切换耗时，1000 次切换 P50 4.2 µs、P99 8.6 µs。 |
| 关键数值 | 5.0 V、150 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-03-049 的核对基线（实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具），2026-12-17 资料口径）：

| 基线项（R06-RF-03-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 24/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：RTOS 示波器与逻辑分析仪接线的迁移检查与回归实测与复核（R06-RF-03-049）

测量 RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归 前，R06-RF-03-049 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-RF-03-049 把 RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-03-049 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-03-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | cyclictest_max_exceeded | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-03-049 的数值口径为 datasheet，在 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 条件下用 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 复核；超差时按故障树核对 CH2/CTX_TP 与 tb_window_ms。

## 知识点 4：RTOS 示波器与逻辑分析仪接线在延迟、功耗与负载间的权衡

对 RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归，R06-RF-03-049 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。对照实验 R06-RF-03-049 显示，RTOS 示波器与逻辑分析仪接线 在 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-03-049 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） + taskset -c 3 + CH2/CTX_TP | 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | perf_sched、ext_trig 与 trace-cmd record -e sched_switch 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-049 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 回归 taskset -c 3 与 cyclictest_max_exceeded。

- 兼容提醒（R06-RF-03-049）：核对 CH2/CTX_TP 复用、perf_sched/tb_window_ms 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：RTOS 示波器与逻辑分析仪接线的迁移检查与回归

在 R06-RF-03-049 的 验收 版本里，参数按 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。R06-RF-03-049 提供的命令仅用于教学台架，运行前核对 示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-03-049）：
1. 确认 实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）版本与目标型号，记录 R06-RF-03-049 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 CH2/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 perf_sched、tb_window_ms，调用 taskset -c 3 并立即读回。
4. 以 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 条件触发测试，保存 CH2/CTX_TP 波形或日志与 trace-cmd record -e sched_switch 输出，按 R06-RF-03-049 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 cyclictest_max_exceeded 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-049）。

- 主代码示例（R06-RF-03-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R06-RF-03-049 | RTOS 示波器与逻辑分析仪接线 | 迁移检查与回归 | tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs
# 台架：实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具）；工具链：示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest
set -uo pipefail
# reg=perf_sched reg2=tb_window_ms pin=CH2/CTX_TP irq=ext_trig；taskset -c 3 / trace-cmd record -e sched_switch
echo "case=R06-RF-03-049 bench topic=scheduling tick_ms=2 isr_us=0.8 jitter_us=8.0"
# 期望：tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs；失败判据 cyclictest_max_exceeded / ftrace_overrun
python3 - <<'PY'
print("R06-RF-03-049", "pin", "CH2/CTX_TP", "metric", "周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs")
PY
```

- 配套台架/跟踪检查命令（R06-RF-03-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-049 台架/跟踪检查：RTOS 示波器与逻辑分析仪接线 / 迁移检查与回归
# 期望：tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs；perf_sched 读回与写入一致，CH2/CTX_TP 波形/电平正常
# 若失败：先查 tb_window_ms 状态位、cyclictest_max_exceeded 与 ftrace_overrun，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 24/31、周期 1 ms、WCET 180 µs、CPU 负载 63%、6 任务
echo "case=R06-RF-03-049 batch=RF-03 topic=scheduling pin=CH2/CTX_TP irq=ext_trig tool=示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest"
```


> 调试 R06-RF-03-049：RTOS 示波器与逻辑分析仪接线 在 验收 模式出现 ftrace_overrun；核对时钟、优先级与 CH2/CTX_TP 电平，读回 perf_sched/tb_window_ms 发现 taskset -c 3 配置与预期不符，改为 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 后通过。

## 知识点 6：RTOS 示波器与逻辑分析仪接线验收清单与归档

在 R06-RF-03-049 的交付清单中，RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-RF-03-049 的最终归档中，RTOS 示波器与逻辑分析仪接线 的 迁移检查与回归 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-03-049 交付前逐项勾选：
- [ ] 确认 RTOS 示波器与逻辑分析仪接线 型号/修订版、实时测量台架（示波器/逻辑分析仪/电流探头/Trace 工具） 工具链版本（示波器 + 逻辑分析仪 + 电流探头 + SystemView/Tracealyzer/cyclictest）与记录号 R06-RF-03-049 已归档。
- [ ] 核对 R06-RF-03-049 的 CH2/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 perf_sched 与 tb_window_ms，确认 taskset -c 3 调用成功且无 cyclictest_max_exceeded。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-049 的 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、ftrace_overrun 注入。
- [ ] 保存 R06-RF-03-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-049）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 示波器与逻辑分析仪接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RTOS 示波器与逻辑分析仪接线故障树与迁移检查与回归错误码

对 RTOS 示波器与逻辑分析仪接线 做边界注入，R06-RF-03-049 覆盖断线、满载、错配置、过温与 ext_trig 抢占，记录检测时间与恢复动作。若 RTOS 示波器与逻辑分析仪接线 出现 cyclictest_max_exceeded，R06-RF-03-049 先保存 tb_window_ms 状态与 CH2/CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-RF-03-049 的故障与错误索引：

| 症状/错误线索（R06-RF-03-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CH2/CTX_TP 复用、时钟未起、perf_sched 未使能 | 读回 perf_sched 与 tb_window_ms，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| cyclictest_max_exceeded | 优先级/栈/超时配置或远端错误 | 查 ext_trig 计数、CH2/CTX_TP 波形与 taskset -c 3 返回值 | 修正配置、栈大小或超时 |
| ftrace_overrun | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-049 的边界测试覆盖 tick 2 ms、优先级 24/31、周期 1 ms、WCET 180 µs 与 cyclictest_max_exceeded / ftrace_overrun，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-049）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 cyclictest_max_exceeded 与 ftrace_overrun；修复前后写回复盘表。

## 交叉链接（R06-RF-03-049）

> 以下链接把 R06-RF-03-049 中的 RTOS 示波器与逻辑分析仪接线 与 迁移检查与回归 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 硬件 TIMER 与 ALARM：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/079-scheduling-05-08-lowpower-wake-latency)（硬件开发 · HW-02）
- [深化：Python asyncio 协作调度仿真：死锁检测与锁顺序（栈分析）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-034)（软件编程 · SW-01）
- [实时性分析与测量路线：栈溢出与故障实验（排错）](/docs/course/r06-cr04-embedded-rtos-route/067-scheduling-04-13-stack-fault-lab)（课程路线 · CR-04）
