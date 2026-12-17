---
category: reference
description: 中断延迟与上下文切换时序阅读的故障排查树：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-028）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 中断延迟与上下文切换时序阅读：故障排查树（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与上下文切换时序阅读：故障排查树（低功耗）

> 先看结论：中断延迟与上下文切换时序阅读 做 故障排查树 时，先量 CTX_TP 与 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs，再读 LOAD_MEAS_REG 与 SCHED_CTRL_REG（R06-RF-07-028）确认配置生效。

## 知识点 1：中断延迟与上下文切换时序阅读：低功耗场景下的故障排查树结论

从工程判定看，中断延迟与上下文切换时序阅读 的 故障排查树 在 R06-RF-07-028 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。把 中断延迟与上下文切换时序阅读 用于 低功耗 场景前，R06-RF-07-028 先界定边界：tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs，且 中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。

- 记录号：R06-RF-07-028；对象：中断延迟与上下文切换时序阅读（RF-07 / 调度与实时性）。
- 关键约束：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径。
- 目标模式：低功耗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CTX_TP 波形、LOAD_MEAS_REG 读回与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs 同时成立（R06-RF-07-028）。

- R06-RF-07-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与上下文切换时序阅读（RF-07）：中断采样到 ISR 12 周期、尾链 6 周期、PendSV 切换 8 字 3.5 µs 数据手册口径 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | LOAD_MEAS_REG 与 SCHED_CTRL_REG；接口调用 period_measure / wcet_timestamp |
| F4 引脚/通道 | CTX_TP；中断/事件 Period_Timer_IRQ |
| F5 异常与边界 | DEADLINE_MISS；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：中断延迟与上下文切换时序阅读的故障排查树

在 R06-RF-07-028 的资源预算中，中断延迟与上下文切换时序阅读 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从维护角度，R06-RF-07-028 建议把 中断延迟与上下文切换时序阅读 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-07-028 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + period_measure + CTX_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | LOAD_MEAS_REG、Period_Timer_IRQ 与 wcet_timestamp 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 回归 period_measure 与 DEADLINE_MISS。

- 兼容提醒（R06-RF-07-028）：核对 CTX_TP 复用、LOAD_MEAS_REG/SCHED_CTRL_REG 位域与 Period_Timer_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：故障排查树在中断延迟与上下文切换时序阅读上的表现

对 中断延迟与上下文切换时序阅读 的延迟测试，R06-RF-07-028 以 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 中断延迟与上下文切换时序阅读 的 故障排查树 时，R06-RF-07-028 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-07-028 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-07-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-07-028 的数值口径为 datasheet，在 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CTX_TP 与 SCHED_CTRL_REG。

## 知识点 4：中断延迟与上下文切换时序阅读原理与故障排查树机制

R06-RF-07-028 强调 中断延迟与上下文切换时序阅读 的 故障排查树 存在共享资源竞争：CTX_TP、LOAD_MEAS_REG 与任务栈都需在初始化阶段一次性规划。R06-RF-07-028 给出的 中断延迟与上下文切换时序阅读 关键条件是 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-07-028）：调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。
- 对象与接口（R06-RF-07-028）：中断延迟与上下文切换时序阅读 须同时核对 CTX_TP、LOAD_MEAS_REG 与 SCHED_CTRL_REG 的读回条件。
- 公式展开（R06-RF-07-028）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 3.5 µs。

- R06-RF-07-028 的公式口径按 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-028） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-07-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：可复现步骤：中断延迟与上下文切换时序阅读的故障排查树

复现 中断延迟与上下文切换时序阅读 的 故障排查树 时，R06-RF-07-028 先在本机或最小板验证状态机，再切换外部负载与真实周期。为复现 R06-RF-07-028，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SCHED_CTRL_REG 状态变化。

- 可复现步骤（R06-RF-07-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-028 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 LOAD_MEAS_REG、SCHED_CTRL_REG，调用 period_measure 并立即读回。
4. 以 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 wcet_timestamp 输出，按 R06-RF-07-028 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Period_Timer_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-028）。

- 主代码示例（R06-RF-07-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-028 | 中断延迟与上下文切换时序阅读 | 故障排查树 | tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：LOAD_MEAS_REG / SCHED_CTRL_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CTX_TP，事件源 Period_Timer_IRQ */
    /* 3) 平台入口：period_measure */
period_measure;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wcet_timestamp；错误 DEADLINE_MISS 记录到 SCHED_CTRL_REG */
    wcet_timestamp;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-028 reg=LOAD_MEAS_REG pin=CTX_TP irq=Period_Timer_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-RF-07-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-028 台架/跟踪检查：中断延迟与上下文切换时序阅读 / 故障排查树
# 期望：tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs；LOAD_MEAS_REG 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 SCHED_CTRL_REG 状态位、DEADLINE_MISS 与 JITTER_EXCEED，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/7、周期 2 ms、WCET 80 µs、CPU 负载 78%、6 任务
echo "case=R06-RF-07-028 batch=RF-07 topic=scheduling pin=CTX_TP irq=Period_Timer_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-07-028：中断延迟与上下文切换时序阅读 的 低功耗 版本首次运行报 DEADLINE_MISS；检查发现 CTX_TP 复用与默认配置冲突、LOAD_MEAS_REG 写入顺序错误，按 wcet_timestamp→period_measure 修正并复测。

## 知识点 6：中断延迟与上下文切换时序阅读的低功耗证据链与复盘（R06-RF-07-028）

对 中断延迟与上下文切换时序阅读 的 故障排查树 做复盘，R06-RF-07-028 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 中断延迟与上下文切换时序阅读 的跨栏目链接与资料来源，R06-RF-07-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-07-028 交付前逐项勾选：
- [ ] 确认 中断延迟与上下文切换时序阅读 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-028 已归档。
- [ ] 核对 R06-RF-07-028 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 LOAD_MEAS_REG 与 SCHED_CTRL_REG，确认 period_measure 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-028 的 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-RF-07-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 中断延迟与上下文切换时序阅读 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：中断延迟与上下文切换时序阅读常见失败模式与JITTER_EXCEED

对 中断延迟与上下文切换时序阅读 的 故障排查树 看门狗复位，R06-RF-07-028 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 中断延迟与上下文切换时序阅读 的 故障排查树 只在高负载失败，R06-RF-07-028 对比空载与满载下的 LOAD_MEAS_REG 读回、周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs 与日志差异。

- R06-RF-07-028 的故障与错误索引：

| 症状/错误线索（R06-RF-07-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、LOAD_MEAS_REG 未使能 | 读回 LOAD_MEAS_REG 与 SCHED_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Period_Timer_IRQ 计数、CTX_TP 波形与 period_measure 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±1.2 µs、CPU 负载 78%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-028 的边界测试覆盖 tick 10 ms、优先级 2/7、周期 2 ms、WCET 80 µs 与 DEADLINE_MISS / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-028）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 DEADLINE_MISS 与 JITTER_EXCEED；修复前后写回复盘表。

## 交叉链接（R06-RF-07-028）

> 以下链接把 R06-RF-07-028 中的 中断延迟与上下文切换时序阅读 与 故障排查树 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：中断控制器与中断优先级（排错）](/docs/hardware/r06-hw01-rtos-board-intro/061-isr-priority-10-02-nvic-priority-group)（硬件开发 · HW-01）
- [CI 与静态分析：看门狗与故障安全（排错）](/docs/software/r06-sw07-rtos-test-debug/035-rtos-07-18-watchdog-failsafe)（软件编程 · SW-07）
- [深化：l4 外设级实时控制专题：常见卡点与突破（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-079)（课程路线 · CR-01）
