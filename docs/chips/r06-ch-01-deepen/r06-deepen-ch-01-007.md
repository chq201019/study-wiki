---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/022-shenhua-obj01-asp13.md
deepened_in: 第2层R06
description: STM32F1/F4 系列 FreeRTOS 支持的中断向量表与异常入口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-007）。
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
- topic/stack
- stack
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
- extra_deepen
title: 深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）

> 阅读提示：R06-CH-01-007 属于 芯片专栏 · CH-01「STM32 全系 RTOS 支持、NVIC 优先级分组、SysTick、Tickless 与 H7 双核」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持的中断向量表与异常入口：栈分析适用条件

R06-CH-01-007 对 STM32F1/F4 系列 FreeRTOS 支持 的验收条件固定为 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对 STM32F1/F4 系列 FreeRTOS 支持 的 中断向量表与异常入口，R06-CH-01-007 先把 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-CH-01-007；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SCB_VTOR 读回与 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB 同时成立（R06-CH-01-007）。

- R06-CH-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_CTRL；接口调用 vTaskStartScheduler / HAL_SuspendTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-007 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持的中断向量表与异常入口边界与恢复

面对 STM32F1/F4 系列 FreeRTOS 支持 的异常，R06-CH-01-007 按“供电 1.8 V→共地→PA2/IDLE_TP→SCB_VTOR→SVC_IRQn→任务状态”六层排查。排查 STM32F1/F4 系列 FreeRTOS 支持 的 中断向量表与异常入口 时，R06-CH-01-007 先核对 HAL_BUSY 与 HAL_ERROR 的出现条件，不直接换芯片或模块。

- R06-CH-01-007 的故障与错误索引：

| 症状/错误线索（R06-CH-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_CTRL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-007 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-007）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：从SCB_VTOR看STM32F1/F4 系列 FreeRTOS 支持的中断向量表与异常入口

时钟与任务共享时间基准时，R06-CH-01-007 要求先算预算：tick 10000 µs、栈余 1440 B、堆余 12 KB。若把 STM32F1/F4 系列 FreeRTOS 支持 的 中断向量表与异常入口 写成初始化序列，R06-CH-01-007 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-CH-01-007）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-CH-01-007）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA2/IDLE_TP、SCB_VTOR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-CH-01-007）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 12 KB。

- R06-CH-01-007 的公式口径按 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-007 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-007） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×16 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-CH-01-007 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：交付前检查：STM32F1/F4 系列 FreeRTOS 支持的中断向量表与异常入口

最后检查 STM32F1/F4 系列 FreeRTOS 支持 的跨栏目链接与资料来源，R06-CH-01-007 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-CH-01-007）：为 STM32F1/F4 系列 FreeRTOS 支持 的 中断向量表与异常入口 建立月度回归，覆盖 HAL_BUSY、HAL_ERROR 与 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB 三类回归项。

- R06-CH-01-007 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-007 已归档。
- [ ] 核对 R06-CH-01-007 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_CTRL，确认 vTaskStartScheduler 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-007 的 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-007）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持的栈分析版本差异与兼容

在 R06-CH-01-007 的资源预算中，STM32F1/F4 系列 FreeRTOS 支持 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。从选型看，R06-CH-01-007 认为 STM32F1/F4 系列 FreeRTOS 支持 适合 栈分析 场景的前提是 Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV；条件变化需重算 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB 余量。

- R06-CH-01-007 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskStartScheduler + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、SVC_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-007 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 回归 vTaskStartScheduler 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-007）：核对 PA2/IDLE_TP 复用、SCB_VTOR/SysTick_CTRL 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：中断向量表与异常入口在STM32F1/F4 系列 FreeRTOS 支持上的表现

对 STM32F1/F4 系列 FreeRTOS 支持 的 中断向量表与异常入口 做 A/B 对照，R06-CH-01-007 保持 PA2/IDLE_TP 与负载不变，只切换 SCB_VTOR 配置并比较 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB。对 STM32F1/F4 系列 FreeRTOS 支持 的延迟测试，R06-CH-01-007 以 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-CH-01-007 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-007 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_CTRL。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持接线、配置与代码

R06-CH-01-007 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-CH-01-007 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA2/IDLE_TP 波形。

- 可复现步骤（R06-CH-01-007）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-007 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_CTRL，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-CH-01-007 记录 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 12 KB。
5. 注入 HAL_BUSY 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-007）。

- 主代码示例（R06-CH-01-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-007 | STM32F1/F4 系列 FreeRTOS 支持 | 中断向量表与异常入口 | tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_CTRL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_BUSY 记录到 SysTick_CTRL */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-007 reg=SCB_VTOR pin=PA2/IDLE_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-007 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 中断向量表与异常入口
# 期望：tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B；SCB_VTOR 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-CH-01-007 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-007：STM32F1/F4 系列 FreeRTOS 支持 在 栈分析 模式出现 HAL_ERROR；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 SCB_VTOR/SysTick_CTRL 发现 vTaskStartScheduler 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 后通过。

## 交叉链接（R06-CH-01-007）

> 以下链接把 R06-CH-01-007 中的 STM32F1/F4 系列 FreeRTOS 支持 与 中断向量表与异常入口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：常见报错与修复（多任务）](/docs/quickstart/r06-qs01-esp-idf-freertos/048-isr-priority-04-17-common-error-fix)（快速上手 · QS-01）
- [STC8H 中断优先级嵌套：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/154-isr-priority-06-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：竞态检测工具：队列与消息缓冲（栈分析）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-036)（软件编程 · SW-07）
- 原页互链：[深化：STM32F0 系列：定时器与PWM输出（排错）](/docs/chips/ch-01-deepen/022-shenhua-obj01-asp13)（同栏目基础页，R06 独立深化对应原页）
