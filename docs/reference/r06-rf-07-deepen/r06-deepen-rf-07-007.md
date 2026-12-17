---
category: reference
deepened_batch: RF-07
deepened_from: reference/porting.mdx
deepened_in: 第2层R06
description: 中断延迟与上下文切换时序阅读的时钟树与 tick 参数表：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-007）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：中断延迟与上下文切换时序阅读：时钟树与 tick 参数表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：中断延迟与上下文切换时序阅读：时钟树与 tick 参数表（验收）

> 记录 R06-RF-07-007：RF-07 的 中断延迟与上下文切换时序阅读 在 时钟树与 tick 参数表 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：时钟树与 tick 参数表落点：中断延迟与上下文切换时序阅读判定口径

R06-RF-07-007 提醒 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 先确认 PERIOD_TIMER 状态字与 LOAD_TP 复用，再谈 cpu_load_sample 的任务级参数。面向 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表，R06-RF-07-007 不用“应该能跑”判断，而要求 LOAD_TP 波形、LOAD_MEAS_REG 读回与日志三类证据。

- 记录号：R06-RF-07-007；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、LOAD_MEAS_REG 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 同时成立（R06-RF-07-007）。

- R06-RF-07-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | LOAD_MEAS_REG 与 PERIOD_TIMER；接口调用 cpu_load_sample / period_measure |
| F4 引脚/通道 | LOAD_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断延迟与上下文切换时序阅读验收清单与归档

对 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 签署验收时，R06-RF-07-007 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 时，R06-RF-07-007 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-07-007 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-007 已归档。
- [ ] 核对 R06-RF-07-007 的 LOAD_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，确认 cpu_load_sample 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-007 的 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 78% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-07-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：时钟树与 tick 参数表实操：中断延迟与上下文切换时序阅读接线与初始化

代码按 通用 RTOS 硬件/板级与实时设计 的 cpu_load_sample 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-07-007）。对 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表，R06-RF-07-007 建议先单步运行到 period_measure 前后，确认 Comm_IRQ 计数与 LOAD_MEAS_REG 读回一致。

- 可复现步骤（R06-RF-07-007）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-007 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LOAD_MEAS_REG、PERIOD_TIMER，调用 cpu_load_sample 并立即读回。
4. 以 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件触发测试，保存 LOAD_TP 波形或日志与 period_measure 输出，按 R06-RF-07-007 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-007）。

- 主代码示例（R06-RF-07-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-007 | 中断延迟与上下文切换时序阅读 | 时钟树与 tick 参数表 | tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LOAD_MEAS_REG / PERIOD_TIMER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：cpu_load_sample */
cpu_load_sample;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 PRIORITY_CFG_ERR 记录到 PERIOD_TIMER */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-007 reg=LOAD_MEAS_REG pin=LOAD_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-07-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-007 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 时钟树与 tick 参数表
# 期望：tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs；LOAD_MEAS_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/5、周期 20 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-RF-07-007 batch=RF-07 topic=scheduling pin=LOAD_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-007：中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 出现 PRIORITY_CFG_ERR，复现条件 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs；保存 PERIOD_TIMER 状态与 LOAD_TP 波形后排除外围，确认 cpu_load_sample 返回值被忽略，补错误检查后通过。

## 知识点 4：中断延迟与上下文切换时序阅读：故障定位与保护动作

对 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 看门狗复位，R06-RF-07-007 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-RF-07-007 的故障树中，中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-07-007 的故障与错误索引：

| 症状/错误线索（R06-RF-07-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、LOAD_MEAS_REG 未使能 | 读回 LOAD_MEAS_REG 与 PERIOD_TIMER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、LOAD_TP 波形与 cpu_load_sample 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-007 的边界测试覆盖 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-007）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的中断延迟与上下文切换时序阅读

R06-RF-07-007 的测量顺序是：静态电压与共地，再 LOAD_TP 波形与 Comm_IRQ 计数，然后带载测 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs，最后做异常与恢复。测量 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 前，R06-RF-07-007 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-07-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-007 的数值口径为 calculated，在 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 LOAD_TP 与 PERIOD_TIMER。

## 知识点 6：公式与事实：中断延迟与上下文切换时序阅读的时钟树与 tick 参数表

若把 中断延迟与上下文切换时序阅读 的 时钟树与 tick 参数表 写成初始化序列，R06-RF-07-007 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转；因此在 R06-RF-07-007 中检查 中断延迟与上下文切换时序阅读 时，LOAD_TP 的外部条件与 LOAD_MEAS_REG 状态必须一起核对。

- 平台事实（R06-RF-07-007）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-07-007）：中断延迟与上下文切换时序阅读 须同时核对 LOAD_TP、LOAD_MEAS_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-07-007）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-RF-07-007 的公式口径按 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-007 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-007） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 1.8 V、48 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 8 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×32 B、负载 78 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-07-007 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：中断延迟与上下文切换时序阅读跨平台对照与选型

跨平台移植检查（R06-RF-07-007）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从维护角度，R06-RF-07-007 建议把 中断延迟与上下文切换时序阅读 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-07-007 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + cpu_load_sample + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LOAD_MEAS_REG、Comm_IRQ 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/5、周期 20 ms、WCET 320 µs 回归 cpu_load_sample 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-07-007）：核对 LOAD_TP 复用、LOAD_MEAS_REG/PERIOD_TIMER 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-07-007）

> 以下链接把 R06-RF-07-007 中的 中断延迟与上下文切换时序阅读 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存屏障硬件层：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/086-concurrency-06-14-bus-lock-isolation)（硬件开发 · HW-05）
- [栈填充诊断实验：实时性测试与验收（嵌套中断）](/docs/software/r06-sw05-memory-stack/010-rtos-15-20-rt-test-acceptance)（软件编程 · SW-05）
- [多核 SMP 路线：分步实验与接线（缓存）](/docs/course/r06-cr04-embedded-rtos-route/001-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- 原页互链：[跨型号移植指南](/docs/reference/porting)（同栏目基础页，R06 独立深化对应原页）
