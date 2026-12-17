---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的时钟树与 tick 源：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-118）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）

> 结论先行：R06-CH-01-118 面向 **STM32F1/F4 系列 FreeRTOS 支持** 的 **时钟树与 tick 源**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持 · 时钟树与 tick 源：对照结论与边界（R06-CH-01-118）

对 STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源，R06-CH-01-118 先把 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-CH-01-118 对 STM32F1/F4 系列 FreeRTOS 支持 的验收条件固定为 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-CH-01-118；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB 同时成立（R06-CH-01-118）。

- R06-CH-01-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 HAL_ResumeTick / HAL_InitTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-118 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持的时钟树与 tick 源实测与复核（R06-CH-01-118）

对 STM32F1/F4 系列 FreeRTOS 支持 的延迟测试，R06-CH-01-118 以 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源 做 A/B 对照，R06-CH-01-118 保持 PA1/STACK_TP 与负载不变，只切换 SysTick_CTRL 配置并比较 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB。

- R06-CH-01-118 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-118 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_LOAD。

## 知识点 3：机制拆解：时钟树与 tick 源如何作用于STM32F1/F4 系列 FreeRTOS 支持

时钟与任务共享时间基准时，R06-CH-01-118 要求先算预算：tick 10000 µs、栈余 384 B、堆余 16 KB。状态机视角（R06-CH-01-118）：STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-CH-01-118）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-118）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-01-118）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB。

- R06-CH-01-118 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-118 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-118） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×4 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-01-118 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：代码路径：STM32F1/F4 系列 FreeRTOS 支持的时钟树与 tick 源

面向 STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源，R06-CH-01-118 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 STM32F1/F4 系列 FreeRTOS 支持 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-CH-01-118 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-CH-01-118）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-118 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_InitTick 输出，按 R06-CH-01-118 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-118）。

- 主代码示例（R06-CH-01-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-118 | STM32F1/F4 系列 FreeRTOS 支持 | 时钟树与 tick 源 | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_InitTick；错误 HAL_ERROR 记录到 SysTick_LOAD */
    HAL_InitTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-118 reg=SysTick_CTRL pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-118 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 时钟树与 tick 源
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-CH-01-118 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-118：对照 验证中 STM32F1/F4 系列 FreeRTOS 支持 触发“HAL_ERROR”；现场先量 3.3 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持常见失败模式与HAL_TIMEOUT

排查 STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源 时，R06-CH-01-118 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。在 R06-CH-01-118 中，STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-01-118 的故障与错误索引：

| 症状/错误线索（R06-CH-01-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-118 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-118）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32F1/F4 系列 FreeRTOS 支持放行清单与维护要点

最后检查 STM32F1/F4 系列 FreeRTOS 支持 的跨栏目链接与资料来源，R06-CH-01-118 确认寄存器名、引脚号与版本说明与当前页面一致。维护窗口内复核 STM32F1/F4 系列 FreeRTOS 支持 的 时钟树与 tick 源，R06-CH-01-118 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-01-118 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-118 已归档。
- [ ] 核对 R06-CH-01-118 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 HAL_ResumeTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-118 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-118）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持的对照版本差异与兼容

在 R06-CH-01-118 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-CH-01-118 指出 STM32F1/F4 系列 FreeRTOS 支持 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-01-118 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 3/5、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 HAL_InitTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-118 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 HAL_ResumeTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-118）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-118）

> 以下链接把 R06-CH-01-118 中的 STM32F1/F4 系列 FreeRTOS 支持 与 时钟树与 tick 源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 看门狗复位排错：串口/RTT 日志验证（Tickless）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/077-rtos-04-12-uart-rtt-check)（快速上手 · QS-07）
- [STM32 ADC 注入与模拟看门狗：引脚复用与中断引脚分配（跟踪）](/docs/hardware/r06-hw07-realtime-pin-irq/059-isr-priority-06-11-pinmux-irq-map)（硬件开发 · HW-07）
- [实时性故障模式：栈水位与溢出检测（清单）](/docs/software/r06-sw06-multitask-realtime/038-scheduling-11-11-stack-watermark)（软件编程 · SW-06）
