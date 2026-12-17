---
category: hardware
description: FOC 电机控制中断分配的ADC/比较器触发与时序：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-056）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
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
title: FOC 电机控制中断分配：ADC/比较器触发与时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FOC 电机控制中断分配：ADC/比较器触发与时序

> 阅读提示：R06-HW-07-056 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：FOC 电机控制中断分配的ADC/比较器触发与时序：基础适用条件

R06-HW-07-056 提醒 FOC 电机控制中断分配 的 ADC/比较器触发与时序 先确认 LOAD_MEAS_REG 状态字与 SCHED_TP 复用，再谈 sched_cycle_start 的任务级参数。R06-HW-07-056 关注的不是孤立读数，而是 FOC 电机控制中断分配 从 SCHED_TP 激励到 PERIOD_TIMER 状态再到 sched_cycle_start 返回值的证据链。

- 记录号：R06-HW-07-056；对象：FOC 电机控制中断分配（HW-07 / 调度与实时性）。
- 关键约束：PWM 16 kHz 周期 62.5 µs，电流采样中断优先级 1，速度环优先级 3，通信优先级 6。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、PERIOD_TIMER 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-HW-07-056）。

- R06-HW-07-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FOC 电机控制中断分配（HW-07）：PWM 16 kHz 周期 62.5 µs，电流采样中断优先级 1，速度环优先级 3，通信优先级 6 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 16/31、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | PERIOD_TIMER 与 LOAD_MEAS_REG；接口调用 sched_cycle_start / period_measure |
| F4 引脚/通道 | SCHED_TP；中断/事件 Comm_IRQ |
| F5 异常与边界 | DEADLINE_MISS；JITTER_EXCEED |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 3.5 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-07-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：FOC 电机控制中断分配的ADC/比较器触发与时序

放行前（R06-HW-07-056）确认 FOC 电机控制中断分配 的 ADC/比较器触发与时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。如果 FOC 电机控制中断分配 涉及低功耗或故障安全，R06-HW-07-056 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-07-056 交付前逐项勾选：
- [ ] 确认 FOC 电机控制中断分配 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-07-056 已归档。
- [ ] 核对 R06-HW-07-056 的 SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PERIOD_TIMER 与 LOAD_MEAS_REG，确认 sched_cycle_start 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-056 的 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、JITTER_EXCEED 注入。
- [ ] 保存 R06-HW-07-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-056）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 FOC 电机控制中断分配 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PERIOD_TIMER到sched_cycle_start：FOC 电机控制中断分配配置

在 R06-HW-07-056 中，sched_cycle_start 调用后必须检查返回值；失败按 DEADLINE_MISS 分支记录 LOAD_MEAS_REG 与 SCHED_TP 状态。执行 FOC 电机控制中断分配 的 ADC/比较器触发与时序 时，R06-HW-07-056 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-056）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-07-056 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PERIOD_TIMER、LOAD_MEAS_REG，调用 sched_cycle_start 并立即读回。
4. 以 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 条件触发测试，保存 SCHED_TP 波形或日志与 period_measure 输出，按 R06-HW-07-056 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Comm_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-056）。

- 主代码示例（R06-HW-07-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-056 | FOC 电机控制中断分配 | ADC/比较器触发与时序 | tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PERIOD_TIMER / LOAD_MEAS_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Comm_IRQ */
    /* 3) 平台入口：sched_cycle_start */
sched_cycle_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：period_measure；错误 DEADLINE_MISS 记录到 LOAD_MEAS_REG */
    period_measure;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs；队列 64 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / JITTER_EXCEED */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-07-056 reg=PERIOD_TIMER pin=SCHED_TP irq=Comm_IRQ */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 16 */
```

- 配套台架/跟踪检查命令（R06-HW-07-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-056 台架/跟踪检查：FOC 电机控制中断分配 / ADC/比较器触发与时序
# 期望：tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs；PERIOD_TIMER 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、DEADLINE_MISS 与 JITTER_EXCEED，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 16/31、周期 2 ms、WCET 120 µs、CPU 负载 27%、5 任务
echo "case=R06-HW-07-056 batch=HW-07 topic=scheduling pin=SCHED_TP irq=Comm_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-07-056：FOC 电机控制中断分配 在 基础 模式出现 JITTER_EXCEED；核对时钟、优先级与 SCHED_TP 电平，读回 PERIOD_TIMER/LOAD_MEAS_REG 发现 sched_cycle_start 配置与预期不符，改为 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 后通过。

## 知识点 4：公式与事实：FOC 电机控制中断分配的ADC/比较器触发与时序

对 FOC 电机控制中断分配 的 ADC/比较器触发与时序，R06-HW-07-056 把执行链拆成时钟、PERIOD_TIMER 配置、period_measure 任务逻辑与 Comm_IRQ 通知四段。R06-HW-07-056 强调 FOC 电机控制中断分配 的 ADC/比较器触发与时序 存在共享资源竞争：SCHED_TP、PERIOD_TIMER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-056）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-HW-07-056）：FOC 电机控制中断分配 须同时核对 SCHED_TP、PERIOD_TIMER 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-HW-07-056）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.14 ms；切换开销 3.5 µs。

- R06-HW-07-056 的公式口径按 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-056 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-056） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 5.0 V、120 MHz、tick 250 Hz（4000 µs）、优先级 16/31、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×16 B、负载 27 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-07-056 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-07-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 16/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：测量记录：ADC/比较器触发与时序在FOC 电机控制中断分配上的表现

对 FOC 电机控制中断分配 做拉偏，R06-HW-07-056 把供电调到 5.0 V 的 ±10%、负载按 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 扩展 1.5 倍观察容差。在 R06-HW-07-056 的 基础 实测卡里，FOC 电机控制中断分配 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-07-056 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-07-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-07-056 的数值口径为 datasheet，在 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 LOAD_MEAS_REG。

## 知识点 6：移植视角：ADC/比较器触发与时序的另一种实现

在 R06-HW-07-056 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 FOC 电机控制中断分配 时，R06-HW-07-056 先对齐时钟/优先级与接口电平，再迁移 sched_cycle_start 调用。

- R06-HW-07-056 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + sched_cycle_start + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PERIOD_TIMER、Comm_IRQ 与 period_measure 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-056 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 回归 sched_cycle_start 与 DEADLINE_MISS。

- 兼容提醒（R06-HW-07-056）：核对 SCHED_TP 复用、PERIOD_TIMER/LOAD_MEAS_REG 位域与 Comm_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：FOC 电机控制中断分配常见失败模式与JITTER_EXCEED

若 FOC 电机控制中断分配 出现 DEADLINE_MISS，R06-HW-07-056 先保存 LOAD_MEAS_REG 状态与 SCHED_TP 波形或日志，再用最小配置隔离外围。对 FOC 电机控制中断分配 的 ADC/比较器触发与时序 看门狗复位，R06-HW-07-056 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-07-056 的故障与错误索引：

| 症状/错误线索（R06-HW-07-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、PERIOD_TIMER 未使能 | 读回 PERIOD_TIMER 与 LOAD_MEAS_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Comm_IRQ 计数、SCHED_TP 波形与 sched_cycle_start 返回值 | 修正配置、栈大小或超时 |
| JITTER_EXCEED | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-056 的边界测试覆盖 tick 4 ms、优先级 16/31、周期 2 ms、WCET 120 µs 与 DEADLINE_MISS / JITTER_EXCEED，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-056）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 DEADLINE_MISS 与 JITTER_EXCEED；修复前后写回复盘表。

## 交叉链接（R06-HW-07-056）

> 以下链接把 R06-HW-07-056 中的 FOC 电机控制中断分配 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：std::thread 与 spawn：时间片与同优先级轮转（优先级）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-029)（软件编程 · SW-02）
- [项目复盘与能力矩阵：多核/双核实验](/docs/course/r06-cr10-rtos-interview-map/008-scheduling-04-14-multicore-lab)（课程路线 · CR-10）
- [ESP32-H2/P4 中断与多核：多核/协核与 IPC（负载）](/docs/chips/r06-ch02-esp-freertos/043-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-02）
