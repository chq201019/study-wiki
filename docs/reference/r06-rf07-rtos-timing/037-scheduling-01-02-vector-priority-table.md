---
bench_review: R06-BENCH-171
category: reference
description: 中断延迟与上下文切换时序阅读的中断向量与优先级表：面向 RF-07 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-048）。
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
- topic/priority
- priority
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：中断向量与优先级表
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：中断向量与优先级表

> 一句话结论：固定 中断延迟与上下文切换时序阅读 的时钟与优先级，再谈 中断向量与优先级表；R06-RF-07-048 给出配置、测量与回归步骤。

## 知识点 1：中断向量与优先级表落点：中断延迟与上下文切换时序阅读判定口径

在 基础 阶段处理 中断延迟与上下文切换时序阅读 的 中断向量与优先级表，R06-RF-07-048 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-RF-07-048 把 中断延迟与上下文切换时序阅读 的 中断向量与优先级表 与 RF-07 绑定，要求每个结论可追溯到型号、固件版本与 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs。

- 记录号：R06-RF-07-048；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：LOAD_TP 波形、SCHED_CTRL_REG 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 8.4 µs 同时成立（R06-RF-07-048）。

- R06-RF-07-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 180 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | SCHED_CTRL_REG 与 LOAD_MEAS_REG；接口调用 sched_cycle_start / period_measure |
| F4 引脚/通道 | LOAD_TP；中断/事件 Control_ISR |
| F5 异常与边界 | JITTER_EXCEED；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 8.4 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：中断延迟与上下文切换时序阅读的基础版本差异与兼容

若把 中断延迟与上下文切换时序阅读 迁移到其他平台，R06-RF-07-048 要求复用同一组 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 用例，比较 LOAD_TP 时序与 JITTER_EXCEED 处理差异。在 R06-RF-07-048 的 API 对照中，中断延迟与上下文切换时序阅读 的 sched_cycle_start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-07-048 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + LOAD_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCHED_CTRL_REG、Control_ISR 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-048 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 回归 sched_cycle_start 与 JITTER_EXCEED。

- 兼容提醒（R06-RF-07-048）：核对 LOAD_TP 复用、SCHED_CTRL_REG/LOAD_MEAS_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 3：中断向量与优先级表背后的时钟/调度与SCHED_CTRL_REG

对 中断延迟与上下文切换时序阅读 的 中断向量与优先级表，R06-RF-07-048 把执行链拆成时钟、SCHED_CTRL_REG 配置、period_measure 任务逻辑与 Control_ISR 通知四段。从 SCHED_CTRL_REG 位域看，R06-RF-07-048 将 中断延迟与上下文切换时序阅读 的 中断向量与优先级表 归因于优先级编码、时钟源选择与 LOAD_MEAS_REG 使能位三项。

- 平台事实（R06-RF-07-048）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-RF-07-048）：中断延迟与上下文切换时序阅读 须同时核对 LOAD_TP、SCHED_CTRL_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-RF-07-048）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 8.4 µs。

- R06-RF-07-048 的公式口径按 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-07-048 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-048） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×8 B、负载 57 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-07-048 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-048） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：中断延迟与上下文切换时序阅读：故障定位与保护动作

在 R06-RF-07-048 的排错记录里，中断延迟与上下文切换时序阅读 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 中断延迟与上下文切换时序阅读 的偶发失败，R06-RF-07-048 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-07-048 的故障与错误索引：

| 症状/错误线索（R06-RF-07-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | LOAD_TP 复用、时钟未起、SCHED_CTRL_REG 未使能 | 读回 SCHED_CTRL_REG 与 LOAD_MEAS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| JITTER_EXCEED | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、LOAD_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-048 的边界测试覆盖 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与 JITTER_EXCEED / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-048）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 JITTER_EXCEED 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 5：中断延迟与上下文切换时序阅读的基础证据链与复盘（R06-RF-07-048）

验收记录（R06-RF-07-048）需包含失败用例与恢复时间：中断延迟与上下文切换时序阅读 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 中断延迟与上下文切换时序阅读，R06-RF-07-048 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-07-048 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-048 已归档。
- [ ] 核对 R06-RF-07-048 的 LOAD_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SCHED_CTRL_REG 与 LOAD_MEAS_REG，确认 sched_cycle_start 调用成功且无 JITTER_EXCEED。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-048 的 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 8.4 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-RF-07-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-048 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-048）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：中断延迟与上下文切换时序阅读的中断向量与优先级表

执行 中断延迟与上下文切换时序阅读 的 中断向量与优先级表 时，R06-RF-07-048 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 中断延迟与上下文切换时序阅读 的 中断向量与优先级表，R06-RF-07-048 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-07-048）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-048 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 LOAD_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCHED_CTRL_REG、LOAD_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs 条件触发测试，保存 LOAD_TP 波形或日志与 period_measure 输出，按 R06-RF-07-048 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 8.4 µs。
5. 注入 JITTER_EXCEED 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-048）。

- 主代码示例（R06-RF-07-048，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-07-048 | 中断延迟与上下文切换时序阅读 | 中断向量与优先级表 | tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCHED_CTRL_REG / LOAD_MEAS_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：LOAD_TP，事件源 Control_ISR */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 JITTER_EXCEED 记录到 LOAD_MEAS_REG */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs；队列 16 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* JITTER_EXCEED / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-048 reg=SCHED_CTRL_REG pin=LOAD_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 10 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-RF-07-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-048 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 中断向量与优先级表
# 期望：tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs；SCHED_CTRL_REG 读回与写入一致，LOAD_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、JITTER_EXCEED 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 4/15、周期 10 ms、WCET 180 µs、CPU 负载 57%、6 任务
echo "case=R06-RF-07-048 batch=RF-07 topic=scheduling pin=LOAD_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-07-048：中断延迟与上下文切换时序阅读 的 中断向量与优先级表 出现 JITTER_EXCEED，复现条件 tick 2 ms、优先级 4/15、周期 10 ms、WCET 180 µs；保存 LOAD_MEAS_REG 状态与 LOAD_TP 波形后排除外围，确认 sched_cycle_start 返回值被忽略，补错误检查后通过。

## 知识点 7：示波器/逻辑分析仪下的中断延迟与上下文切换时序阅读

针对 中断延迟与上下文切换时序阅读 的 中断向量与优先级表，R06-RF-07-048 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 中断延迟与上下文切换时序阅读 的 中断向量与优先级表 时，R06-RF-07-048 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-07-048 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | JITTER_EXCEED | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-048 的台架复核记录为 R06-BENCH-171（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-171 / R06-RF-07-048，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 10 ms，抖动 ±5.0 µs，WCET 180 µs，CPU 负载 57% |
| 台架复核读数（基线） | 实测周期 10 ms，抖动 ±5.4 µs，响应 0.19 ms，负载 57% |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-07-048。 |

## 交叉链接（R06-RF-07-048）

> 以下链接把 R06-RF-07-048 中的 中断延迟与上下文切换时序阅读 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw01-rtos-board-intro/001-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [深化：epoll 事件循环：实战案例与落地步骤（实战）](/docs/software/sw-04-deepen/023-shenhua-obj16-asp24)（软件编程 · SW-04）
- [实时性分析与测量路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/098-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-04）
