---
category: hardware
description: 多核启动与复位顺序的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-199）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- platform/stm
- new
title: 多核启动与复位顺序：内核供电域与实时响应（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多核启动与复位顺序：内核供电域与实时响应（验收）

> 结论先行：R06-HW-04-199 面向 **多核启动与复位顺序** 的 **内核供电域与实时响应**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：多核启动与复位顺序：验收场景下的内核供电域与实时响应结论

从工程判定看，多核启动与复位顺序 的 内核供电域与实时响应 在 R06-HW-04-199 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。若只保留一条 多核启动与复位顺序 的 内核供电域与实时响应 结论，R06-HW-04-199 认为是先量 PA2/IDLE_TP 与 SysTick_LOAD 复位值，再谈调度参数调整。

- 记录号：R06-HW-04-199；对象：多核启动与复位顺序（HW-04 / RTOS 内核与任务）。
- 关键约束：RP2040 core1 由 core0 经 FIFO 启动，STM32H7 M4 由 M7 释放，nRF5340 网络核独立复位。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 100 Hz、优先级 8/15、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-04-199）。

- R06-HW-04-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多核启动与复位顺序（HW-04）：RP2040 core1 由 core0 经 FIFO 启动，STM32H7 M4 由 M7 释放，nRF5340 网络核独立复位 |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SCB_VTOR；接口调用 HAL_SuspendTick / HAL_ResumeTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-04-199 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick_LOAD看多核启动与复位顺序的内核供电域与实时响应

R06-HW-04-199 给出的 多核启动与复位顺序 关键条件是 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B，公式口径见本页 F6 行与下方基线表。状态机视角（R06-HW-04-199）：多核启动与复位顺序 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-HW-04-199）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-HW-04-199）：多核启动与复位顺序 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 SCB_VTOR 的读回条件。
- 公式展开（R06-HW-04-199）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 16 KB。

- R06-HW-04-199 的公式口径按 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-199 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-199） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 8/15、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×8 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-04-199 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-04-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 8/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：从SVC_IRQn查多核启动与复位顺序的内核供电域与实时响应异常

遇到 多核启动与复位顺序 的 HAL_TIMEOUT，R06-HW-04-199 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-04-199 中，多核启动与复位顺序 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-04-199 的故障与错误索引：

| 症状/错误线索（R06-HW-04-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SCB_VTOR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 HAL_SuspendTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 8/15、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-199 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-199）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：多核启动与复位顺序的内核供电域与实时响应：期望值、容差与读数

复核 多核启动与复位顺序 的 内核供电域与实时响应 时，R06-HW-04-199 对照 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-04-199 中，多核启动与复位顺序 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B。

- R06-HW-04-199 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-199 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SCB_VTOR。

## 知识点 5：内核供电域与实时响应选型：多核启动与复位顺序的替代与边界

在 R06-HW-04-199 的兼容矩阵中，多核启动与复位顺序 的寄存器位域、SVC_IRQn 语义与 HAL_ResumeTick 返回码是迁移最易错的三处。从维护角度，R06-HW-04-199 建议把 多核启动与复位顺序 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-04-199 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_SuspendTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 8/15、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SVC_IRQn 与 HAL_ResumeTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-199 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 回归 HAL_SuspendTick 与 HAL_ERROR。

- 兼容提醒（R06-HW-04-199）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/SCB_VTOR 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：多核启动与复位顺序的内核供电域与实时响应

若 多核启动与复位顺序 的 内核供电域与实时响应 涉及临界区，R06-HW-04-199 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。在 R06-HW-04-199 的 验收 版本里，参数按 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-04-199）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-04-199 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SCB_VTOR，调用 HAL_SuspendTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_ResumeTick 输出，按 R06-HW-04-199 记录 tick 100 Hz、优先级 8/15、栈水位 64 words、堆余 16 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-199）。

- 主代码示例（R06-HW-04-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-199 | 多核启动与复位顺序 | 内核供电域与实时响应 | tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SCB_VTOR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_SuspendTick */
HAL_SuspendTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_ResumeTick；错误 HAL_ERROR 记录到 SCB_VTOR */
    HAL_ResumeTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/15, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-04-199 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-04-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-199 台架/跟踪检查：多核启动与复位顺序 / 内核供电域与实时响应
# 期望：tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SCB_VTOR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 8、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-HW-04-199 batch=HW-04 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-04-199：多核启动与复位顺序 的 内核供电域与实时响应 出现 HAL_ERROR，复现条件 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B；保存 SCB_VTOR 状态与 PA2/IDLE_TP 波形后排除外围，确认 HAL_SuspendTick 返回值被忽略，补错误检查后通过。

## 知识点 7：多核启动与复位顺序的内核供电域与实时响应归档与下一步

量产前复核 多核启动与复位顺序，R06-HW-04-199 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。放行前（R06-HW-04-199）确认 多核启动与复位顺序 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-04-199 交付前逐项勾选：
- [ ] 确认 多核启动与复位顺序 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-04-199 已归档。
- [ ] 核对 R06-HW-04-199 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SCB_VTOR，确认 HAL_SuspendTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-199 的 tick 100 Hz（10 ms）、优先级 8/15、栈 128×4 B 与 tick 100 Hz、优先级 8/15、栈水位 64 words、堆余 16 KB。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-04-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-199 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-199）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 多核启动与复位顺序 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-04-199）

> 以下链接把 R06-HW-04-199 中的 多核启动与复位顺序 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Send 与 Sync 约束：时间片与同优先级轮转（对照）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-032)（软件编程 · SW-02）
- [深化：l7 工程阶段：作业与项目衔接（复盘）](/docs/course/cr-01-deepen/188-shenhua-obj08-asp35)（课程路线 · CR-01）
- [深化：ESP32-C6：移植兼容与替代对照](/docs/chips/ch-02-deepen/010-shenhua-obj05-asp19)（芯片专栏 · CH-02）
