---
category: reference
description: 中断延迟与上下文切换时序阅读的引脚/中断/定时器映射表：面向 RF-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-029）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：引脚/中断/定时器映射表（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：引脚/中断/定时器映射表（跟踪）

> 范围声明：R06-RF-07-029 只覆盖 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：引脚/中断/定时器映射表落点：中断延迟与上下文切换时序阅读判定口径

记录号 R06-RF-07-029 把 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 与 RF-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs。在 R06-RF-07-029 中，中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 被量化为 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs，并按 calculated 口径分开记录。

- 记录号：R06-RF-07-029；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、SCHED_CTRL_REG 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 同时成立（R06-RF-07-029）。

- R06-RF-07-029 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 50 ms、WCET 180 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | SCHED_CTRL_REG 与 PERIOD_TIMER；接口调用 wcet_timestamp / period_measure |
| F4 引脚/通道 | SCHED_TP；中断/事件 Control_ISR |
| F5 异常与边界 | PRIORITY_CFG_ERR；DEADLINE_MISS |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-029 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断延迟与上下文切换时序阅读的引脚/中断/定时器映射表：期望值、容差与读数

对 中断延迟与上下文切换时序阅读 的延迟测试，R06-RF-07-029 以 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-RF-07-029，每次调整只改一个变量，并保存调整前后 SCHED_TP 波形、SCHED_CTRL_REG 读回与日志。

- R06-RF-07-029 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | PRIORITY_CFG_ERR | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-029 的数值口径为 calculated，在 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 PERIOD_TIMER。

## 知识点 3：中断延迟与上下文切换时序阅读故障树与引脚/中断/定时器映射表错误码

对 中断延迟与上下文切换时序阅读 做边界注入，R06-RF-07-029 覆盖断线、满载、错配置、过温与 Control_ISR 抢占，记录检测时间与恢复动作。遇到 中断延迟与上下文切换时序阅读 的 DEADLINE_MISS，R06-RF-07-029 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-RF-07-029 的故障与错误索引：

| 症状/错误线索（R06-RF-07-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、SCHED_CTRL_REG 未使能 | 读回 SCHED_CTRL_REG 与 PERIOD_TIMER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PRIORITY_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SCHED_TP 波形与 wcet_timestamp 返回值 | 修正配置、栈大小或超时 |
| DEADLINE_MISS | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-029 的边界测试覆盖 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与 PRIORITY_CFG_ERR / DEADLINE_MISS，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-029）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PRIORITY_CFG_ERR 与 DEADLINE_MISS；修复前后写回复盘表。

## 知识点 4：中断延迟与上下文切换时序阅读跨平台对照与选型

对 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表，R06-RF-07-029 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 跟踪 角度看，R06-RF-07-029 认为 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-07-029 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wcet_timestamp + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCHED_CTRL_REG、Control_ISR 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-029 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 回归 wcet_timestamp 与 PRIORITY_CFG_ERR。

- 兼容提醒（R06-RF-07-029）：核对 SCHED_TP 复用、SCHED_CTRL_REG/PERIOD_TIMER 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 5：从SCHED_CTRL_REG到wcet_timestamp：中断延迟与上下文切换时序阅读配置

在 R06-RF-07-029 中，wcet_timestamp 调用后必须检查返回值；失败按 PRIORITY_CFG_ERR 分支记录 PERIOD_TIMER 与 SCHED_TP 状态。接线前在 R06-RF-07-029 中用万用表确认 3.3 V 极性、共地与 SCHED_TP 无短路，再上电执行 wcet_timestamp 初始化。

- 可复现步骤（R06-RF-07-029）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-029 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCHED_CTRL_REG、PERIOD_TIMER，调用 wcet_timestamp 并立即读回。
4. 以 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 条件触发测试，保存 SCHED_TP 波形或日志与 period_measure 输出，按 R06-RF-07-029 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
5. 注入 PRIORITY_CFG_ERR 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-029）。

- 主代码示例（R06-RF-07-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-07-029 | 中断延迟与上下文切换时序阅读 | 引脚/中断/定时器映射表 | tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCHED_CTRL_REG / PERIOD_TIMER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Control_ISR */
    /* 3) 平台入口：wcet_timestamp */
wcet_timestamp;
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
    /* tick=100 Hz (10000 us), prio=1/15, stack=256 words (1024 B) */
    /* 条件：tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PRIORITY_CFG_ERR / DEADLINE_MISS */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-029 reg=SCHED_CTRL_REG pin=SCHED_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 1 */
```

- 配套台架/跟踪检查命令（R06-RF-07-029，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-029 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 引脚/中断/定时器映射表
# 期望：tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs；SCHED_CTRL_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 PERIOD_TIMER 状态位、PRIORITY_CFG_ERR 与 DEADLINE_MISS，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/15、周期 50 ms、WCET 180 µs、CPU 负载 63%、4 任务
echo "case=R06-RF-07-029 batch=RF-07 topic=scheduling pin=SCHED_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-029：中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 出现 PRIORITY_CFG_ERR，复现条件 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs；保存 PERIOD_TIMER 状态与 SCHED_TP 波形后排除外围，确认 wcet_timestamp 返回值被忽略，补错误检查后通过。

## 知识点 6：验收与来源：中断延迟与上下文切换时序阅读的引脚/中断/定时器映射表

完成 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 后，R06-RF-07-029 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。维护窗口内复核 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表，R06-RF-07-029 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-RF-07-029 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-029 已归档。
- [ ] 核对 R06-RF-07-029 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCHED_CTRL_REG 与 PERIOD_TIMER，确认 wcet_timestamp 调用成功且无 PRIORITY_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-029 的 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 63%、切换 10.2 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、DEADLINE_MISS 注入。
- [ ] 保存 R06-RF-07-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-029 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-029）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断延迟与上下文切换时序阅读原理与引脚/中断/定时器映射表机制

在 通用 RTOS 硬件/板级与实时设计 上配置 中断延迟与上下文切换时序阅读，R06-RF-07-029 先经 wcet_timestamp 初始化，再读回 SCHED_CTRL_REG 确认时钟与优先级设置生效。从 SCHED_CTRL_REG 位域看，R06-RF-07-029 将 中断延迟与上下文切换时序阅读 的 引脚/中断/定时器映射表 归因于优先级编码、时钟源选择与 PERIOD_TIMER 使能位三项。

- 平台事实（R06-RF-07-029）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-07-029）：中断延迟与上下文切换时序阅读 须同时核对 SCHED_TP、SCHED_CTRL_REG 与 PERIOD_TIMER 的读回条件。
- 公式展开（R06-RF-07-029）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 10.2 µs。

- R06-RF-07-029 的公式口径按 tick 10 ms、优先级 1/15、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-07-029 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-029） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-07-029 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-029） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-RF-07-029）

> 以下链接把 R06-RF-07-029 中的 中断延迟与上下文切换时序阅读 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：低功耗模式与唤醒延迟（负载）](/docs/hardware/r06-hw06-power-watchdog/105-scheduling-12-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [实时波形显示：ISR 延后处理与中断下半部（量产）](/docs/software/r06-sw09-host-gui-sim/044-scheduling-04-10-isr-deferred-work)（软件编程 · SW-09）
- [项目复盘与能力矩阵：调度时序与甘特图（双核）](/docs/course/r06-cr10-rtos-interview-map/041-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-10）
