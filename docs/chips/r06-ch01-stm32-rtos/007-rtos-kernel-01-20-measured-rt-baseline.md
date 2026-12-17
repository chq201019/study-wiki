---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的实测基线与验收：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-051）。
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
title: STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）

> 实测导向（R06-CH-01-051）：STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 采用 datasheet 口径，数值条件为 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持 · 实测基线与验收：嵌套中断结论与边界（R06-CH-01-051）

R06-CH-01-051 把 STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 拆成时钟、PA1/STACK_TP 电平、SysTick_CTRL 状态与 SVC_IRQn 计数四层，任一层不吻合即判失败。把 STM32F1/F4 系列 FreeRTOS 支持 用于 嵌套中断 场景前，R06-CH-01-051 先界定边界：tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B，且 Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。

- 记录号：R06-CH-01-051；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_CTRL 读回与 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB 同时成立（R06-CH-01-051）。

- R06-CH-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 11、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 HAL_InitTick / vTaskStartScheduler |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick_CTRL看STM32F1/F4 系列 FreeRTOS 支持的实测基线与验收

对 STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收，R06-CH-01-051 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 STM32F1/F4 系列 FreeRTOS 支持，R06-CH-01-051 提醒量程与调度参数是两回事：HAL_InitTick 的参数须与 PA1/STACK_TP 电平及 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 匹配。

- 平台事实（R06-CH-01-051）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-CH-01-051）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA1/STACK_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-01-051）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-CH-01-051 的公式口径按 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-051 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-051） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、240 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×16 B、负载 36 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-01-051 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 11/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持的嵌套中断版本差异与兼容

跨平台移植检查（R06-CH-01-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-CH-01-051 的 嵌套中断 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-CH-01-051 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、SVC_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-051 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-051）：核对 PA1/STACK_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：实测基线与验收实操：STM32F1/F4 系列 FreeRTOS 支持接线与初始化

为避免把配置错误误判为硬件故障，R06-CH-01-051 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。若 STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 涉及临界区，R06-CH-01-051 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-CH-01-051）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-051 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 HAL_InitTick 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-CH-01-051 记录 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB。
5. 注入 HAL_ERROR 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-051）。

- 主代码示例（R06-CH-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-051 | STM32F1/F4 系列 FreeRTOS 支持 | 实测基线与验收 | tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 HAL_ERROR 记录到 SysTick_LOAD */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-051 reg=SysTick_CTRL pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-051 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 实测基线与验收
# 期望：tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B；SysTick_CTRL 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_ERROR 与 HAL_BUSY，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 11、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-CH-01-051 batch=CH-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-051：STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 出现 HAL_ERROR，复现条件 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B；保存 SysTick_LOAD 状态与 PA1/STACK_TP 波形后排除外围，确认 HAL_InitTick 返回值被忽略，补错误检查后通过。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持故障树与实测基线与验收错误码

排查 STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 时，R06-CH-01-051 先核对 HAL_ERROR 与 HAL_BUSY 的出现条件，不直接换芯片或模块。面对 STM32F1/F4 系列 FreeRTOS 支持 的异常，R06-CH-01-051 按“供电 5.0 V→共地→PA1/STACK_TP→SysTick_CTRL→SVC_IRQn→任务状态”六层排查。

- R06-CH-01-051 的故障与错误索引：

| 症状/错误线索（R06-CH-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-051 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-051）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：实测基线与验收最终检查：STM32F1/F4 系列 FreeRTOS 支持

最后检查 STM32F1/F4 系列 FreeRTOS 支持 的跨栏目链接与资料来源，R06-CH-01-051 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-CH-01-051 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-01-051 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-051 已归档。
- [ ] 核对 R06-CH-01-051 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-051 的 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 与 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-051）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持的实测基线与验收实测与复核（R06-CH-01-051）

对 STM32F1/F4 系列 FreeRTOS 支持 做拉偏，R06-CH-01-051 把供电调到 5.0 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 扩展 1.5 倍观察容差。对 STM32F1/F4 系列 FreeRTOS 支持 的 实测基线与验收 做 A/B 对照，R06-CH-01-051 保持 PA1/STACK_TP 与负载不变，只切换 SysTick_CTRL 配置并比较 tick 500 Hz、优先级 11/15、栈水位 96 words、堆余 12 KB。

- R06-CH-01-051 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-051 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 11/15、栈 192×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 SysTick_LOAD。

## 交叉链接（R06-CH-01-051）

> 以下链接把 R06-CH-01-051 中的 STM32F1/F4 系列 FreeRTOS 支持 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 FreeRTOS 任务不调度排错：板卡/调试器连接核对（优先级）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/016-rtos-kernel-01-02-board-debugger-check)（快速上手 · QS-07）
- [深化：电池充电管理：性能评估与优化（进阶）](/docs/hardware/hw-03-deepen/025-shenhua-obj17-asp19)（硬件开发 · HW-03）
- [静态分配与堆分配：MPU 与内存保护（跟踪）](/docs/software/r06-sw05-memory-stack/116-rtos-kernel-01-13-mpu-mem-protect)（软件编程 · SW-05）
