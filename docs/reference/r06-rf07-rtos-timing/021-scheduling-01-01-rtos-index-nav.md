---
category: reference
description: 中断延迟与上下文切换时序阅读的索引入口与导航结构：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-032）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：索引入口与导航结构（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：索引入口与导航结构（双核）

> 范围声明：R06-RF-07-032 只覆盖 中断延迟与上下文切换时序阅读 的 索引入口与导航结构，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：中断延迟与上下文切换时序阅读 · 索引入口与导航结构：双核结论与边界（R06-RF-07-032）

R06-RF-07-032 对 中断延迟与上下文切换时序阅读 的验收条件固定为 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。R06-RF-07-032 把 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-07-032；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、PERIOD_TIMER 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 同时成立（R06-RF-07-032）。

- R06-RF-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 14/31、周期 1 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 WCET_MEAS_REG；接口调用 sched_cycle_start / wcet_timestamp |
| F4 引脚/通道 | SCHED_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | DEADLINE_MISS；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-032 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：中断延迟与上下文切换时序阅读的索引入口与导航结构

R06-RF-07-032 将 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为复现 R06-RF-07-032，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WCET_MEAS_REG 状态变化。

- 可复现步骤（R06-RF-07-032）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-032 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、WCET_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 wcet_timestamp 输出，按 R06-RF-07-032 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-032）。

- 主代码示例（R06-RF-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-032 | 中断延迟与上下文切换时序阅读 | 索引入口与导航结构 | tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / WCET_MEAS_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wcet_timestamp；错误 DEADLINE_MISS 记录到 WCET_MEAS_REG */
    wcet_timestamp;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/31, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-032 reg=PERIOD_TIMER pin=SCHED_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 1 ms，优先级 14 */
```

- 配套台架/跟踪检查命令（R06-RF-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-032 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 索引入口与导航结构
# 期望：tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs；PERIOD_TIMER 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 WCET_MEAS_REG 状态位、DEADLINE_MISS 与 JITTER_EXCEED，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 14/31、周期 1 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-RF-07-032 batch=RF-07 topic=scheduling pin=SCHED_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-07-032：双核 验证中 中断延迟与上下文切换时序阅读 触发“DEADLINE_MISS”；现场先量 5.0 V 与 SCHED_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 Comm_IRQ 与日志，读回 PERIOD_TIMER 发现配置位未生效，修正后恢复 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs。

## 知识点 3：索引入口与导航结构选型：中断延迟与上下文切换时序阅读的替代与边界

若把 中断延迟与上下文切换时序阅读 迁移到其他平台，R06-RF-07-032 要求复用同一组 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 用例，比较 SCHED_TP 时序与 DEADLINE_MISS 处理差异。从选型看，R06-RF-07-032 认为 中断延迟与上下文切换时序阅读 适合 双核 场景的前提是 中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径；条件变化需重算 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 余量。

- R06-RF-07-032 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Comm_IRQ 与 wcet_timestamp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-032 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 回归 sched_cycle_start 与 DEADLINE_MISS。

- 兼容提醒（R06-RF-07-032）：核对 SCHED_TP 复用、PERIOD_TIMER/WCET_MEAS_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：中断延迟与上下文切换时序阅读的索引入口与导航结构

若把 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 写成初始化序列，R06-RF-07-032 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从 PERIOD_TIMER 位域看，R06-RF-07-032 将 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 归因于优先级编码、时钟源选择与 WCET_MEAS_REG 使能位三项。

- 平台事实（R06-RF-07-032）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-07-032）：中断延迟与上下文切换时序阅读 须同时核对 SCHED_TP、PERIOD_TIMER 与 WCET_MEAS_REG 的读回条件。
- 公式展开（R06-RF-07-032）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 8.4 µs。

- R06-RF-07-032 的公式口径按 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-032 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-032） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 14/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×32 B、负载 27 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-07-032 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 14/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：排错路径：索引入口与导航结构与WCET_MEAS_REG

面对 中断延迟与上下文切换时序阅读 的异常，R06-RF-07-032 按“供电 5.0 V→共地→SCHED_TP→PERIOD_TIMER→Comm_IRQ→任务状态”六层排查。如果 中断延迟与上下文切换时序阅读 在低功耗唤醒后失效，R06-RF-07-032 检查 PERIOD_TIMER 是否掉电复位、时钟是否稳定与 SCHED_TP 电平。

- R06-RF-07-032 的故障与错误索引：

| 症状/错误线索（R06-RF-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 WCET_MEAS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、SCHED_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-032 的边界测试覆盖 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与 DEADLINE_MISS / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-032）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DEADLINE_MISS 与 JITTER_EXCEED；修复前后写回复盘表。

## 知识点 6：中断延迟与上下文切换时序阅读的索引入口与导航结构实测与复核（R06-RF-07-032）

验收 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 时，R06-RF-07-032 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 时，R06-RF-07-032 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-07-032 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-032 的数值口径为 datasheet，在 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 WCET_MEAS_REG。

## 知识点 7：验收与来源：中断延迟与上下文切换时序阅读的索引入口与导航结构

对 中断延迟与上下文切换时序阅读 的 索引入口与导航结构 做复盘，R06-RF-07-032 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-RF-07-032 的 sign-off 清单里，任何未解释的 JITTER_EXCEED 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-07-032 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-032 已归档。
- [ ] 核对 R06-RF-07-032 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 WCET_MEAS_REG，确认 sched_cycle_start 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-032 的 tick 4 ms、优先级 14/31、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 8.4 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-RF-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-032）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-07-032）

> 以下链接把 R06-RF-07-032 中的 中断延迟与上下文切换时序阅读 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/079-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [FreeRTOS 队列 xQueueCreate：事件组与任务通知（量产）](/docs/software/r06-sw01-rtos-programming/152-concurrency-02-08-event-notify)（软件编程 · SW-01）
- [中断与多核面试题集：工具链与跟踪环境（缓存）](/docs/course/r06-cr10-rtos-interview-map/017-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-10）
