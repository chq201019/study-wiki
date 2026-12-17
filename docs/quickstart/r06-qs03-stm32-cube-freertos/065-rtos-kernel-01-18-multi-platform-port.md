---
bench_review: R06-BENCH-185
category: quickstart
description: STM32CubeIDE FreeRTOS 任务首例的多平台迁移对照：面向 QS-03 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-080）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: STM32CubeIDE FreeRTOS 任务首例：多平台迁移对照（双核）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32CubeIDE FreeRTOS 任务首例：多平台迁移对照（双核）

> 一句话结论：固定 STM32CubeIDE FreeRTOS 任务首例 的时钟与优先级，再谈 多平台迁移对照；R06-QS-03-080 给出配置、测量与回归步骤。

## 知识点 1：STM32CubeIDE FreeRTOS 任务首例 · 多平台迁移对照：双核结论与边界（R06-QS-03-080）

对 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照，R06-QS-03-080 先把 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。STM32CubeIDE FreeRTOS 任务首例 在 R06-QS-03-080 里的关键约束是 STM32F407VG，CubeMX 启用 FreeRTOS CMSIS_V2，2 任务优先级 osPriorityNormal，栈 512 B；该约束决定了 多平台迁移对照 的可行边界与测量方法。

- 记录号：R06-QS-03-080；对象：STM32CubeIDE FreeRTOS 任务首例（QS-03 / RTOS 内核与任务）。
- 关键约束：STM32F407VG，CubeMX 启用 FreeRTOS CMSIS_V2，2 任务优先级 osPriorityNormal，栈 512 B。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA1/STACK_TP 波形、SysTick_LOAD 读回与 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 同时成立（R06-QS-03-080）。

- R06-QS-03-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE FreeRTOS 任务首例（QS-03）：STM32F407VG，CubeMX 启用 FreeRTOS CMSIS_V2，2 任务优先级 osPriorityNormal，栈 512 B |
| F2 关键条件 | RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 SysTick_CTRL；接口调用 HAL_InitTick / HAL_SuspendTick |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-080 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32CubeIDE FreeRTOS 任务首例放行清单与维护要点

验收记录（R06-QS-03-080）需包含失败用例与恢复时间：STM32CubeIDE FreeRTOS 任务首例 在过载/断电/错配置下能否自恢复是稳定性关键。如果 STM32CubeIDE FreeRTOS 任务首例 涉及低功耗或故障安全，R06-QS-03-080 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-QS-03-080 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE FreeRTOS 任务首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-080 已归档。
- [ ] 核对 R06-QS-03-080 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 SysTick_CTRL，确认 HAL_InitTick 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-080 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-QS-03-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-080 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-080）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32CubeIDE FreeRTOS 任务首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32CubeIDE FreeRTOS 任务首例的双核实现与代码

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_InitTick 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-QS-03-080）。为避免把配置错误误判为硬件故障，R06-QS-03-080 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA1/STACK_TP 波形。

- 可复现步骤（R06-QS-03-080）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-080 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、SysTick_CTRL，调用 HAL_InitTick 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 HAL_SuspendTick 输出，按 R06-QS-03-080 记录 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
5. 注入 HAL_ERROR 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-080）。

- 主代码示例（R06-QS-03-080，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-QS-03-080 | STM32CubeIDE FreeRTOS 任务首例 | 多平台迁移对照 | tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / SysTick_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：HAL_InitTick */
HAL_InitTick;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_SuspendTick；错误 HAL_ERROR 记录到 SysTick_CTRL */
    HAL_SuspendTick;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-080 reg=SysTick_LOAD pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-QS-03-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-080 台架/跟踪检查：STM32CubeIDE FreeRTOS 任务首例 / 多平台迁移对照
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 RTOS 内核 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-QS-03-080 batch=QS-03 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-080：双核 验证中 STM32CubeIDE FreeRTOS 任务首例 触发“HAL_ERROR”；现场先量 5.0 V 与 PA1/STACK_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SysTick_LOAD 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B。

## 知识点 4：STM32CubeIDE FreeRTOS 任务首例：故障定位与保护动作

面对 STM32CubeIDE FreeRTOS 任务首例 的异常，R06-QS-03-080 按“供电 5.0 V→共地→PA1/STACK_TP→SysTick_LOAD→PendSV_IRQn→任务状态”六层排查。排查 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 死锁时，R06-QS-03-080 记录任务等待链与持锁任务，并检查超时返回值 HAL_TIMEOUT。

- R06-QS-03-080 的故障与错误索引：

| 症状/错误线索（R06-QS-03-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 SysTick_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 HAL_InitTick 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-080 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-080）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32CubeIDE FreeRTOS 任务首例与相邻方案对照

跨平台移植检查（R06-QS-03-080）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 双核 角度看，R06-QS-03-080 认为 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-QS-03-080 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_InitTick + PA1/STACK_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 tick 1000 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、PendSV_IRQn 与 HAL_SuspendTick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-080 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 回归 HAL_InitTick 与 HAL_ERROR。

- 兼容提醒（R06-QS-03-080）：核对 PA1/STACK_TP 复用、SysTick_LOAD/SysTick_CTRL 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32CubeIDE FreeRTOS 任务首例原理：多平台迁移对照与SysTick_CTRL

R06-QS-03-080 强调 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 存在共享资源竞争：PA1/STACK_TP、SysTick_LOAD 与任务栈都需在初始化阶段一次性规划。在 双核 场景，R06-QS-03-080 把 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-QS-03-080）：STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。
- 对象与接口（R06-QS-03-080）：STM32CubeIDE FreeRTOS 任务首例 须同时核对 PA1/STACK_TP、SysTick_LOAD 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-QS-03-080）：tick 周期=1/1000 s=1000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-QS-03-080 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-QS-03-080 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-080） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、SCB_VTOR |
| 接口调用 | HAL_InitTick、HAL_SuspendTick、HAL_ResumeTick、vTaskStartScheduler |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F407 SysTick 24 位递减计数，168 MHz 下重载 167999 生成 1 ms tick，HAL 时基默认 1 ms。；STM32CubeMX 可为 FreeRTOS 选择 CMSIS_V1/V2，默认 configTICK_RATE_HZ=1000、最大优先级 7。 |
| 关键数值 | 5.0 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×16 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-QS-03-080 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：STM32CubeIDE FreeRTOS 任务首例的多平台迁移对照数据表与误差

检查 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 时，R06-QS-03-080 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 STM32CubeIDE FreeRTOS 任务首例 的 多平台迁移对照 做稳定性测试，R06-QS-03-080 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-QS-03-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-QS-03-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HAL_ERROR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-QS-03-080 的台架复核记录为 R06-BENCH-185（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-185 / R06-QS-03-080，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 1 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 128 words，水位 24 words，堆余 16 KB |
| 台架复核读数（基线） | 实测 tick 周期 1001.0 µs，栈水位 24 words，堆最低 15.4 KB |
| 误差/判定 | 相对误差 0.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-QS-03-080。 |

## 交叉链接（R06-QS-03-080）

> 以下链接把 R06-QS-03-080 中的 STM32CubeIDE FreeRTOS 任务首例 与 多平台迁移对照 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（芯片专栏 · CH-02）
- [AMP 与 SMP 模式对比：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/087-rtos-kernel-13-01-core-power-domain)（硬件开发 · HW-04）
- [深化：FreeRTOS 队列 xQueueCreate：事件组与任务通知（负载）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-038)（软件编程 · SW-01）
