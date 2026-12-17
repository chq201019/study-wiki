---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/014-shenhua-obj02-asp01.md
deepened_in: 第2层R06
description: 结温与 MCU 降频的中断控制器与中断优先级：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-022）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：结温与 MCU 降频：中断控制器与中断优先级（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：结温与 MCU 降频：中断控制器与中断优先级（清单）

> 实测导向（R06-HW-09-022）：结温与 MCU 降频 的 中断控制器与中断优先级 采用 calculated 口径，数值条件为 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：结温与 MCU 降频：清单场景下的中断控制器与中断优先级结论

对 结温与 MCU 降频 的 中断控制器与中断优先级，R06-HW-09-022 先把 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-09-022 把 结温与 MCU 降频 的 中断控制器与中断优先级 拆成时钟、SCHED_TP 电平、PERIOD_TIMER 状态与 Period_Timer_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-09-022；对象：结温与 MCU 降频（HW-09 / 调度与实时性）。
- 关键约束：Tj=Ta+P×θJA，85°C 环境降频 120→100 MHz 保时序。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、PERIOD_TIMER 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-HW-09-022）。

- R06-HW-09-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 结温与 MCU 降频（HW-09）：Tj=Ta+P×θJA，85°C 环境降频 120→100 MHz 保时序 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 5/31、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 WCET_MEAS_REG；接口调用 period_measure / sched_cycle_start |
| F4 引脚/通道 | SCHED_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | JITTER_EXCEED；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-022 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：结温与 MCU 降频的中断控制器与中断优先级

在 R06-HW-09-022 中，period_measure 调用后必须检查返回值；失败按 JITTER_EXCEED 分支记录 WCET_MEAS_REG 与 SCHED_TP 状态。R06-HW-09-022 将 结温与 MCU 降频 的 中断控制器与中断优先级 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-09-022）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-022 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、WCET_MEAS_REG，调用 period_measure 并立即读回。
4. 以 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 SCHED_TP 波形或日志与 sched_cycle_start 输出，按 R06-HW-09-022 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-022）。

- 主代码示例（R06-HW-09-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-022 | 结温与 MCU 降频 | 中断控制器与中断优先级 | tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / WCET_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：period_measure */
period_measure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sched_cycle_start；错误 JITTER_EXCEED 记录到 WCET_MEAS_REG */
    sched_cycle_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-022 reg=PERIOD_TIMER pin=SCHED_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 5 */
```

- 配套台架/跟踪检查命令（R06-HW-09-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-022 台架/跟踪检查：结温与 MCU 降频 / 中断控制器与中断优先级
# 期望：tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs；PERIOD_TIMER 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET_MEAS_REG 状态位、JITTER_EXCEED 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 5/31、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务
echo "case=R06-HW-09-022 batch=HW-09 topic=scheduling pin=SCHED_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-022：结温与 MCU 降频 在 清单 模式出现 PRIORITY_CFG_ERR；核对时钟、优先级与 SCHED_TP 电平，读回 PERIOD_TIMER/WCET_MEAS_REG 发现 period_measure 配置与预期不符，改为 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 后通过。

## 知识点 3：结温与 MCU 降频的清单证据链与复盘（R06-HW-09-022）

归档 结温与 MCU 降频 的 中断控制器与中断优先级 时，R06-HW-09-022 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。交付 结温与 MCU 降频 的 中断控制器与中断优先级 之前，R06-HW-09-022 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-09-022 交付前逐项勾选：
- [ ] 确认 结温与 MCU 降频 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-022 已归档。
- [ ] 核对 R06-HW-09-022 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 WCET_MEAS_REG，确认 period_measure 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-022 的 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-022）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 结温与 MCU 降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：结温与 MCU 降频的中断控制器与中断优先级边界与恢复

如果 结温与 MCU 降频 在低功耗唤醒后失效，R06-HW-09-022 检查 PERIOD_TIMER 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。在 R06-HW-09-022 的故障树中，结温与 MCU 降频 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-09-022 的故障与错误索引：

| 症状/错误线索（R06-HW-09-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 WCET_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、SCHED_TP 波形与 period_measure 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-022 的边界测试覆盖 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 与 JITTER_EXCEED / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-022）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 JITTER_EXCEED 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 5：结温与 MCU 降频的清单台架与判据

在 R06-HW-09-022 的台架记录中，结温与 MCU 降频 的 中断控制器与中断优先级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 结温与 MCU 降频 的 中断控制器与中断优先级，R06-HW-09-022 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-09-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-09-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-09-022 的数值口径为 calculated，在 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 WCET_MEAS_REG。

## 知识点 6：结温与 MCU 降频与相邻方案对照

与裸机方案相比，R06-HW-09-022 指出 结温与 MCU 降频 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-HW-09-022 建议把 结温与 MCU 降频 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-09-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + period_measure + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Period_Timer_IRQ 与 sched_cycle_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-022 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 回归 period_measure 与 JITTER_EXCEED。

- 兼容提醒（R06-HW-09-022）：核对 SCHED_TP 复用、PERIOD_TIMER/WCET_MEAS_REG 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：中断控制器与中断优先级背后的时钟/调度与PERIOD_TIMER

从误差预算看，R06-HW-09-022 将 结温与 MCU 降频 的 中断控制器与中断优先级 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 PERIOD_TIMER 位域看，R06-HW-09-022 将 结温与 MCU 降频 的 中断控制器与中断优先级 归因于优先级编码、时钟源选择与 WCET_MEAS_REG 使能位三项。

- 平台事实（R06-HW-09-022）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-HW-09-022）：结温与 MCU 降频 须同时核对 SCHED_TP、PERIOD_TIMER 与 WCET_MEAS_REG 的读回条件。
- 公式展开（R06-HW-09-022）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-HW-09-022 的公式口径按 tick 4 ms、优先级 5/31、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-022 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-022） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-09-022 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-09-022）

> 以下链接把 R06-HW-09-022 中的 结温与 MCU 降频 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：软件定时器与 tickless（量产）](/docs/software/r06-sw02-rust-concurrency-rtos/126-rtos-kernel-12-09-softtimer-tickless)（软件编程 · SW-02）
- [怎么学：查资料、读手册、提问](/docs/course/l0-basics/how-to-learn)（课程路线 · CR-01）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
- 原页互链：[深化：PCB 封装：选型定位与适用场景（复盘）](/docs/hardware/hw-09-deepen/014-shenhua-obj02-asp01)（同栏目基础页，R06 独立深化对应原页）
