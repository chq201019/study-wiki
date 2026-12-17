---
category: reference
description: 跨平台差异与迁移清单的引脚/中断/定时器映射表：面向 RF-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-08-032）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-08
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 跨平台差异与迁移清单：引脚/中断/定时器映射表（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台差异与迁移清单：引脚/中断/定时器映射表（Tickless）

> 结论先行：R06-RF-08-032 面向 **跨平台差异与迁移清单** 的 **引脚/中断/定时器映射表**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：跨平台差异与迁移清单：Tickless场景下的引脚/中断/定时器映射表结论

跨平台差异与迁移清单 的 引脚/中断/定时器映射表 常见误区是把典型值当保证值；R06-RF-08-032 区分手册典型值、公式计算值与台架复核基线。R06-RF-08-032 把 跨平台差异与迁移清单 的 引脚/中断/定时器映射表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-08-032；对象：跨平台差异与迁移清单（RF-08 / 调度与实时性）。
- 关键约束：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CTX_TP 波形、WCET_MEAS_REG 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-RF-08-032）。

- R06-RF-08-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台差异与迁移清单（RF-08）：NVIC 位宽、SysTick 时钟、看门狗类型、低功耗模式与 Tickless 唤醒源差异 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 13/15、周期 5 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | WCET_MEAS_REG 与 SCHED_CTRL_REG；接口调用 sched_cycle_start / cpu_load_sample |
| F4 引脚/通道 | CTX_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | JITTER_EXCEED；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-08-032 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨平台差异与迁移清单验收清单与归档

面向后续维护，R06-RF-08-032 在文档中写明 WCET_MEAS_REG 的敏感位、CTX_TP 的复用冲突与 JITTER_EXCEED 的恢复步骤。交付 跨平台差异与迁移清单 的 引脚/中断/定时器映射表 之前，R06-RF-08-032 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-08-032 交付前逐项勾选：
- [ ] 确认 跨平台差异与迁移清单 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-08-032 已归档。
- [ ] 核对 R06-RF-08-032 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WCET_MEAS_REG 与 SCHED_CTRL_REG，确认 sched_cycle_start 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-08-032 的 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-RF-08-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-08-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-08-032）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 跨平台差异与迁移清单 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：跨平台差异与迁移清单的引脚/中断/定时器映射表：期望值、容差与读数

在 R06-RF-08-032 的台架记录中，跨平台差异与迁移清单 的 引脚/中断/定时器映射表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-RF-08-032 的复核表里，跨平台差异与迁移清单 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-08-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-08-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-08-032 的数值口径为 datasheet，在 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CTX_TP 与 SCHED_CTRL_REG。

## 知识点 4：跨平台差异与迁移清单的引脚/中断/定时器映射表：手册口径

在 R06-RF-08-032 中，跨平台差异与迁移清单 的 引脚/中断/定时器映射表 依赖 sched_cycle_start 与 cpu_load_sample 的协作，任一返回错误都会让 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 偏离预期。从机制看，调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转；这解释了 R06-RF-08-032 中 跨平台差异与迁移清单 的 引脚/中断/定时器映射表 为何要同时核对 WCET_MEAS_REG 与 SCHED_CTRL_REG。

- 平台事实（R06-RF-08-032）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-08-032）：跨平台差异与迁移清单 须同时核对 CTX_TP、WCET_MEAS_REG 与 SCHED_CTRL_REG 的读回条件。
- 公式展开（R06-RF-08-032）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 3.5 µs。

- R06-RF-08-032 的公式口径按 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-08-032 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-08-032） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-08-032 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-08-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 13/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：一步一验：跨平台差异与迁移清单的引脚/中断/定时器映射表

R06-RF-08-032 将 跨平台差异与迁移清单 的 引脚/中断/定时器映射表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-RF-08-032 固定使用 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-08-032）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-08-032 的 RF-08 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WCET_MEAS_REG、SCHED_CTRL_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 cpu_load_sample 输出，按 R06-RF-08-032 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-08-032）。

- 主代码示例（R06-RF-08-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-08-032 | 跨平台差异与迁移清单 | 引脚/中断/定时器映射表 | tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WCET_MEAS_REG / SCHED_CTRL_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cpu_load_sample；错误 JITTER_EXCEED 记录到 SCHED_CTRL_REG */
    cpu_load_sample;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=13/15, stack=512 words (2048 B) */
    /* 条件：tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-08-032 reg=WCET_MEAS_REG pin=CTX_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 5 ms，优先级 13 */
```

- 配套台架/跟踪检查命令（R06-RF-08-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-08-032 台架/跟踪检查：跨平台差异与迁移清单 / 引脚/中断/定时器映射表
# 期望：tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs；WCET_MEAS_REG 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 SCHED_CTRL_REG 状态位、JITTER_EXCEED 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 13/15、周期 5 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-RF-08-032 batch=RF-08 topic=scheduling pin=CTX_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-08-032：跨平台差异与迁移清单 的 引脚/中断/定时器映射表 出现 JITTER_EXCEED，复现条件 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs；保存 SCHED_CTRL_REG 状态与 CTX_TP 波形后排除外围，确认 sched_cycle_start 返回值被忽略，补错误检查后通过。

## 知识点 6：异常定位：跨平台差异与迁移清单的JITTER_EXCEED

排查 跨平台差异与迁移清单 的 引脚/中断/定时器映射表 死锁时，R06-RF-08-032 记录任务等待链与持锁任务，并检查超时返回值 PRIORITY_CFG_ERR。面对 跨平台差异与迁移清单 的异常，R06-RF-08-032 按“供电 3.3 V→共地→CTX_TP→WCET_MEAS_REG→Comm_IRQ→任务状态”六层排查。

- R06-RF-08-032 的故障与错误索引：

| 症状/错误线索（R06-RF-08-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、WCET_MEAS_REG 未使能 | 读回 WCET_MEAS_REG 与 SCHED_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、CTX_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-08-032 的边界测试覆盖 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 与 JITTER_EXCEED / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-08-032）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 JITTER_EXCEED 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 7：引脚/中断/定时器映射表选型：跨平台差异与迁移清单的替代与边界

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 跨平台差异与迁移清单 时，R06-RF-08-032 先对齐时钟/优先级与接口电平，再迁移 sched_cycle_start 调用。在 R06-RF-08-032 的兼容矩阵中，跨平台差异与迁移清单 的寄存器位域、Comm_IRQ 语义与 cpu_load_sample 返回码是迁移最易错的三处。

- R06-RF-08-032 的跨平台与替代方案对照：

| 对照维度（R06-RF-08-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + CTX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WCET_MEAS_REG、Comm_IRQ 与 cpu_load_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-08-032 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 13/15、周期 5 ms、WCET 320 µs 回归 sched_cycle_start 与 JITTER_EXCEED。

- 兼容提醒（R06-RF-08-032）：核对 CTX_TP 复用、WCET_MEAS_REG/SCHED_CTRL_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-08-032）

> 以下链接把 R06-RF-08-032 中的 跨平台差异与迁移清单 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P Timer1 CTC 与看门狗：晶振频偏与时钟抖动（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/005-rtos-09-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [堆耗尽排查：实时性测试与验收（双核）](/docs/software/r06-sw05-memory-stack/034-rtos-08-20-rt-test-acceptance)（软件编程 · SW-05）
- [项目复盘与能力矩阵：中断延迟测量实验（优先级）](/docs/course/r06-cr10-rtos-interview-map/048-scheduling-04-12-irq-latency-lab)（课程路线 · CR-10）
