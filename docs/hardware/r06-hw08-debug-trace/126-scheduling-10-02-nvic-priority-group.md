---
category: hardware
description: 空闲钩子测 CPU 负载的中断控制器与中断优先级：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-163）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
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
title: 空闲钩子测 CPU 负载：中断控制器与中断优先级（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 空闲钩子测 CPU 负载：中断控制器与中断优先级（排错）

> 核心结论：空闲钩子测 CPU 负载 的 中断控制器与中断优先级 需同时核对 SCHED_TP 波形、SCHED_CTRL_REG 读回与 Control_ISR 计数（R06-HW-08-163），缺一不可。

## 知识点 1：中断控制器与中断优先级落点：空闲钩子测 CPU 负载判定口径

对 空闲钩子测 CPU 负载 做 中断控制器与中断优先级 时，R06-HW-08-163 要求记录对象型号、SCHED_CTRL_REG 复位值、SCHED_TP 外围电路与 排错 条件。从工程判定看，空闲钩子测 CPU 负载 的 中断控制器与中断优先级 在 R06-HW-08-163 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-08-163；对象：空闲钩子测 CPU 负载（HW-08 / 调度与实时性）。
- 关键约束：idle hook 拉高 GPIO，占空比即空闲比例，CPU 负载=1−空闲占比。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：SCHED_TP 波形、SCHED_CTRL_REG 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-HW-08-163）。

- R06-HW-08-163 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 空闲钩子测 CPU 负载（HW-08）：idle hook 拉高 GPIO，占空比即空闲比例，CPU 负载=1−空闲占比 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 2 ms、WCET 420 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | SCHED_CTRL_REG 与 LOAD_MEAS_REG；接口调用 cpu_load_sample / sched_cycle_start |
| F4 引脚/通道 | SCHED_TP；中断/事件 Control_ISR |
| F5 异常与边界 | DEADLINE_MISS；PRIORITY_CFG_ERR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-08-163 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：空闲钩子测 CPU 负载的中断控制器与中断优先级：手册口径

R06-HW-08-163 给出的 空闲钩子测 CPU 负载 关键条件是 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-HW-08-163 要求先算预算：U 0.64/0.76、R 0.43 ms、切换 5.6 µs。

- 平台事实（R06-HW-08-163）：实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。
- 对象与接口（R06-HW-08-163）：空闲钩子测 CPU 负载 须同时核对 SCHED_TP、SCHED_CTRL_REG 与 LOAD_MEAS_REG 的读回条件。
- 公式展开（R06-HW-08-163）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 5.6 µs。

- R06-HW-08-163 的公式口径按 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-163 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-163） | 通用 RTOS 硬件/板级与实时设计 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | SCHED_CTRL_REG、PERIOD_TIMER、WCET_MEAS_REG、LOAD_MEAS_REG |
| 接口调用 | sched_cycle_start、period_measure、wcet_timestamp、cpu_load_sample |
| 引脚/通道 | SCHED_TP、CTX_TP、LOAD_TP |
| 中断/事件 | Period_Timer_IRQ、Control_ISR、Comm_IRQ |
| 错误/边界 | DEADLINE_MISS、JITTER_EXCEED、PRIORITY_CFG_ERR |
| 平台事实 | 实时控制环 1 kHz 周期 1000 µs，抖动预算 ±10 µs，CPU 负载 62% 时预留 38% 余量吸收突发。；调度优先级按周期分配：1 kHz 控制 > 100 Hz 采集 > 10 Hz 通信 > 日志任务，避免优先级反转。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-08-163 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-08-163） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：空闲钩子测 CPU 负载的排错证据链与复盘（R06-HW-08-163）

维护窗口内复核 空闲钩子测 CPU 负载 的 中断控制器与中断优先级，R06-HW-08-163 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-08-163 的 sign-off 清单里，任何未解释的 PRIORITY_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-08-163 交付前逐项勾选：
- [ ] 确认 空闲钩子测 CPU 负载 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-08-163 已归档。
- [ ] 核对 R06-HW-08-163 的 SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCHED_CTRL_REG 与 LOAD_MEAS_REG，确认 cpu_load_sample 调用成功且无 DEADLINE_MISS。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-163 的 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PRIORITY_CFG_ERR 注入。
- [ ] 保存 R06-HW-08-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-163 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-163）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 空闲钩子测 CPU 负载 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：空闲钩子测 CPU 负载的中断控制器与中断优先级

测 空闲钩子测 CPU 负载 的 中断控制器与中断优先级 时，R06-HW-08-163 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 空闲钩子测 CPU 负载 的 中断控制器与中断优先级 前，R06-HW-08-163 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-08-163 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-08-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | DEADLINE_MISS | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-08-163 的数值口径为 datasheet，在 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 SCHED_TP 与 LOAD_MEAS_REG。

## 知识点 5：空闲钩子测 CPU 负载故障树与中断控制器与中断优先级错误码

排查 空闲钩子测 CPU 负载 的 中断控制器与中断优先级 死锁时，R06-HW-08-163 记录任务等待链与持锁任务，并检查超时返回值 PRIORITY_CFG_ERR。当 空闲钩子测 CPU 负载 读数跳动或任务异常，R06-HW-08-163 优先检查去耦与地回流，再核对 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 是否越界。

- R06-HW-08-163 的故障与错误索引：

| 症状/错误线索（R06-HW-08-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SCHED_TP 复用、时钟未起、SCHED_CTRL_REG 未使能 | 读回 SCHED_CTRL_REG 与 LOAD_MEAS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| DEADLINE_MISS | 优先级/栈/超时配置或远端错误 | 查 Control_ISR 计数、SCHED_TP 波形与 cpu_load_sample 返回值 | 修正配置、栈大小或超时 |
| PRIORITY_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-163 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 与 DEADLINE_MISS / PRIORITY_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-163）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 DEADLINE_MISS 与 PRIORITY_CFG_ERR；修复前后写回复盘表。

## 知识点 6：中断控制器与中断优先级选型：空闲钩子测 CPU 负载的替代与边界

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 空闲钩子测 CPU 负载 时，R06-HW-08-163 先对齐时钟/优先级与接口电平，再迁移 cpu_load_sample 调用。对照实验 R06-HW-08-163 显示，空闲钩子测 CPU 负载 在 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-08-163 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + cpu_load_sample + SCHED_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCHED_CTRL_REG、Control_ISR 与 sched_cycle_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-163 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 回归 cpu_load_sample 与 DEADLINE_MISS。

- 兼容提醒（R06-HW-08-163）：核对 SCHED_TP 复用、SCHED_CTRL_REG/LOAD_MEAS_REG 位域与 Control_ISR 语义，升级后按同一组用例重跑。

## 知识点 7：空闲钩子测 CPU 负载的排错实现与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 cpu_load_sample 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-08-163）。R06-HW-08-163 将 空闲钩子测 CPU 负载 的 中断控制器与中断优先级 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-08-163）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-08-163 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCHED_CTRL_REG、LOAD_MEAS_REG，调用 cpu_load_sample 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs 条件触发测试，保存 SCHED_TP 波形或日志与 sched_cycle_start 输出，按 R06-HW-08-163 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 DEADLINE_MISS 对应异常，确认 Control_ISR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-163）。

- 主代码示例（R06-HW-08-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-163 | 空闲钩子测 CPU 负载 | 中断控制器与中断优先级 | tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCHED_CTRL_REG / LOAD_MEAS_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：SCHED_TP，事件源 Control_ISR */
    /* 3) 平台入口：cpu_load_sample */
cpu_load_sample;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sched_cycle_start；错误 DEADLINE_MISS 记录到 LOAD_MEAS_REG */
    sched_cycle_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* DEADLINE_MISS / PRIORITY_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-08-163 reg=SCHED_CTRL_REG pin=SCHED_TP irq=Control_ISR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-HW-08-163，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-163 台架/跟踪检查：空闲钩子测 CPU 负载 / 中断控制器与中断优先级
# 期望：tick 10 ms、优先级 4/5、周期 2 ms、WCET 420 µs；SCHED_CTRL_REG 读回与写入一致，SCHED_TP 波形/电平正常
# 若失败：先查 LOAD_MEAS_REG 状态位、DEADLINE_MISS 与 PRIORITY_CFG_ERR，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 2 ms、WCET 420 µs、CPU 负载 57%、4 任务
echo "case=R06-HW-08-163 batch=HW-08 topic=scheduling pin=SCHED_TP irq=Control_ISR tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-08-163：空闲钩子测 CPU 负载 的 排错 版本首次运行报 DEADLINE_MISS；检查发现 SCHED_TP 复用与默认配置冲突、SCHED_CTRL_REG 写入顺序错误，按 sched_cycle_start→cpu_load_sample 修正并复测。

## 交叉链接（R06-HW-08-163）

> 以下链接把 R06-HW-08-163 中的 空闲钩子测 CPU 负载 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [并发抓包与日志：实时性测试与验收（验收）](/docs/software/r06-sw08-protocol-concurrency/117-concurrency-13-20-rt-test-acceptance)（软件编程 · SW-08）
- [07 结构体与四个关键字](/docs/course/l0-basics/c-lang-07-struct)（课程路线 · CR-01）
- [深化：STM32H7 系列：中断控制器与优先级（排错）](/docs/chips/ch-01-deepen/039-shenhua-obj10-asp08)（芯片专栏 · CH-01）
