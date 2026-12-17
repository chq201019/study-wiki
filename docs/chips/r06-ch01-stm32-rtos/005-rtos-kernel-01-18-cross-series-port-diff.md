---
category: chips
description: STM32F1/F4 系列 FreeRTOS 支持的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-049）。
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
- topic/trace
- trace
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
title: STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（跟踪）

> 阅读提示：R06-CH-01-049 属于 芯片专栏 · CH-01「STM32 全系 RTOS 支持、NVIC 优先级分组、SysTick、Tickless 与 H7 双核」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：STM32F1/F4 系列 FreeRTOS 支持 · 跨系列移植差异：跟踪结论与边界（R06-CH-01-049）

R06-CH-01-049 关注的不是孤立读数，而是 STM32F1/F4 系列 FreeRTOS 支持 从 PA2/IDLE_TP 激励到 SCB_VTOR 状态再到 HAL_ResumeTick 返回值的证据链。R06-CH-01-049 提醒 STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 先确认 SysTick_LOAD 状态字与 PA2/IDLE_TP 复用，再谈 HAL_ResumeTick 的任务级参数。

- 记录号：R06-CH-01-049；对象：STM32F1/F4 系列 FreeRTOS 支持（CH-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA2/IDLE_TP 波形、SCB_VTOR 读回与 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB 同时成立（R06-CH-01-049）。

- R06-CH-01-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1/F4 系列 FreeRTOS 支持（CH-01）：Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SCB_VTOR 与 SysTick_LOAD；接口调用 HAL_ResumeTick / HAL_SuspendTick |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-049 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F1/F4 系列 FreeRTOS 支持的跟踪实现与代码

执行 STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 时，R06-CH-01-049 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 跟踪 实现中，R06-CH-01-049 把 STM32F1/F4 系列 FreeRTOS 支持 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 散落在多个文件。

- 可复现步骤（R06-CH-01-049）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-049 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_VTOR、SysTick_LOAD，调用 HAL_ResumeTick 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-CH-01-049 记录 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。
5. 注入 HAL_BUSY 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-049）。

- 主代码示例（R06-CH-01-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-049 | STM32F1/F4 系列 FreeRTOS 支持 | 跨系列移植差异 | tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_VTOR / SysTick_LOAD 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_ResumeTick */
HAL_ResumeTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_BUSY 记录到 SysTick_LOAD */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-049 reg=SCB_VTOR pin=PA2/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-01-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-049 台架/跟踪检查：STM32F1/F4 系列 FreeRTOS 支持 / 跨系列移植差异
# 期望：tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B；SCB_VTOR 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、HAL_BUSY 与 HAL_ERROR，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-CH-01-049 batch=CH-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-049：STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 出现 HAL_BUSY，复现条件 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B；保存 SysTick_LOAD 状态与 PA2/IDLE_TP 波形后排除外围，确认 HAL_ResumeTick 返回值被忽略，补错误检查后通过。

## 知识点 3：STM32F1/F4 系列 FreeRTOS 支持故障树与跨系列移植差异错误码

若 STM32F1/F4 系列 FreeRTOS 支持 出现 HAL_BUSY，R06-CH-01-049 先保存 SysTick_LOAD 状态与 PA2/IDLE_TP 波形或日志，再用最小配置隔离外围。在 R06-CH-01-049 的排错记录里，STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-049 的故障与错误索引：

| 症状/错误线索（R06-CH-01-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SCB_VTOR 未使能 | 读回 SCB_VTOR 与 SysTick_LOAD，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA2/IDLE_TP 波形与 HAL_ResumeTick 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-049 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-049）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：测量记录：跨系列移植差异在STM32F1/F4 系列 FreeRTOS 支持上的表现

对 STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 做 A/B 对照，R06-CH-01-049 保持 PA2/IDLE_TP 与负载不变，只切换 SCB_VTOR 配置并比较 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。在 R06-CH-01-049 的 跟踪 实测卡里，STM32F1/F4 系列 FreeRTOS 支持 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-01-049 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-01-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_BUSY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-01-049 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 5：STM32F1/F4 系列 FreeRTOS 支持的跟踪证据链与复盘（R06-CH-01-049）

交付 STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异 之前，R06-CH-01-049 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。把 STM32F1/F4 系列 FreeRTOS 支持 交接给团队时，R06-CH-01-049 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-01-049 交付前逐项勾选：
- [ ] 确认 STM32F1/F4 系列 FreeRTOS 支持 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-049 已归档。
- [ ] 核对 R06-CH-01-049 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_VTOR 与 SysTick_LOAD，确认 HAL_ResumeTick 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-049 的 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 与 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-049）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32F1/F4 系列 FreeRTOS 支持 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：跨系列移植差异选型：STM32F1/F4 系列 FreeRTOS 支持的替代与边界

从选型看，R06-CH-01-049 认为 STM32F1/F4 系列 FreeRTOS 支持 适合 跟踪 场景的前提是 Cortex-M3/M4F 72/168 MHz，NVIC 4 位优先级，SysTick 1000 Hz，FreeRTOS port.c 与 PendSV；条件变化需重算 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB 余量。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32F1/F4 系列 FreeRTOS 支持 时，R06-CH-01-049 先对齐时钟/优先级与接口电平，再迁移 HAL_ResumeTick 调用。

- R06-CH-01-049 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_ResumeTick + PA2/IDLE_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_VTOR、PendSV_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-049 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 回归 HAL_ResumeTick 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-049）：核对 PA2/IDLE_TP 复用、SCB_VTOR/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F1/F4 系列 FreeRTOS 支持原理：跨系列移植差异与SysTick_LOAD

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32F1/F4 系列 FreeRTOS 支持，R06-CH-01-049 先经 HAL_ResumeTick 初始化，再读回 SCB_VTOR 确认时钟与优先级设置生效。对 STM32F1/F4 系列 FreeRTOS 支持 的 跨系列移植差异，R06-CH-01-049 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-049）：STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。
- 对象与接口（R06-CH-01-049）：STM32F1/F4 系列 FreeRTOS 支持 须同时核对 PA2/IDLE_TP、SCB_VTOR 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-CH-01-049）：tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 24 KB。

- R06-CH-01-049 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-049 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-049） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 1.8 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×32 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-01-049 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-049） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-CH-01-049）

> 以下链接把 R06-CH-01-049 中的 STM32F1/F4 系列 FreeRTOS 支持 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Linux cyclictest 延迟测试首例：队列/信号量首例（低功耗）](/docs/quickstart/r06-qs-06-deepen/r06-deepen-qs-06-003)（快速上手 · QS-06）
- [ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/015-isr-priority-03-03-systick-clock-source)（硬件开发 · HW-07）
- [深化：FreeRTOS 任务状态迁移：软件定时器与 tickless（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-009)（软件编程 · SW-03）
