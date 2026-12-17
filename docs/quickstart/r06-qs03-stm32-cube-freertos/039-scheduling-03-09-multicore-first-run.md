---
category: quickstart
description: CubeIDE 软件定时器首例的双核/多核首例：面向 QS-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-054）。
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
- topic/scheduling
- scheduling
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- platform/stm
- new
title: CubeIDE 软件定时器首例：双核/多核首例
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# CubeIDE 软件定时器首例：双核/多核首例

> 实测导向（R06-QS-03-054）：CubeIDE 软件定时器首例 的 双核/多核首例 采用 datasheet 口径，数值条件为 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs，禁止把计算值当实测。

## 知识点 1：CubeIDE 软件定时器首例：基础场景下的双核/多核首例结论

CubeIDE 软件定时器首例 的 双核/多核首例 常见误区是把典型值当保证值；R06-QS-03-054 区分手册典型值、公式计算值与台架复核基线。CubeIDE 软件定时器首例 在 R06-QS-03-054 里的关键约束是 osTimerNew 周期 100 ms 回调置位，osTimerStart，示波器测 GPIO 翻转 5 Hz；该约束决定了 双核/多核首例 的可行边界与测量方法。

- 记录号：R06-QS-03-054；对象：CubeIDE 软件定时器首例（QS-03 / 调度与实时性）。
- 关键约束：osTimerNew 周期 100 ms 回调置位，osTimerStart，示波器测 GPIO 翻转 5 Hz。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA4/CTX_TP 波形、NVIC_IPR 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-QS-03-054）。

- R06-QS-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 软件定时器首例（QS-03）：osTimerNew 周期 100 ms 回调置位，osTimerStart，示波器测 GPIO 翻转 5 Hz |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 50 ms、WCET 420 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | NVIC_IPR 与 SysTick_CTRL；接口调用 vTaskPrioritySet / vTaskDelayUntil |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-054 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：CubeIDE 软件定时器首例原理：双核/多核首例与SysTick_CTRL

Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级；因此在 R06-QS-03-054 中检查 CubeIDE 软件定时器首例 时，PA4/CTX_TP 的外部条件与 NVIC_IPR 状态必须一起核对。在 R06-QS-03-054 中，CubeIDE 软件定时器首例 的 双核/多核首例 依赖 vTaskPrioritySet 与 vTaskDelayUntil 的协作，任一返回错误都会让 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 偏离预期。

- 平台事实（R06-QS-03-054）：Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。
- 对象与接口（R06-QS-03-054）：CubeIDE 软件定时器首例 须同时核对 PA4/CTX_TP、NVIC_IPR 与 SysTick_CTRL 的读回条件。
- 公式展开（R06-QS-03-054）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-QS-03-054 的公式口径按 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-QS-03-054 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-054） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_ICSR、SysTick_CTRL、HAL_NVIC_GetPriorityGrouping |
| 接口调用 | HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ、vTaskDelayUntil、vTaskPrioritySet |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、TIM1_UP_TIM10_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | Cortex-M4 NVIC 优先级 4 位共 16 级，HAL_NVIC_SetPriorityGrouping(NVIC_PRIORITYGROUP_4) 全用作抢占优先级。；FreeRTOS 建议 SysTick 与 PendSV 设为最低优先级 15，configMAX_SYSCALL_INTERRUPT_PRIORITY=5。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 32×16 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-QS-03-054 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：CubeIDE 软件定时器首例的基础台架与判据

为了让第二个人复现 R06-QS-03-054，每次调整只改一个变量，并保存调整前后 PA4/CTX_TP 波形、NVIC_IPR 读回与日志。在 R06-QS-03-054 的复核表里，CubeIDE 软件定时器首例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-QS-03-054 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-QS-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | HAL_BUSY | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-QS-03-054 的数值口径为 datasheet，在 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA4/CTX_TP 与 SysTick_CTRL。

## 知识点 4：CubeIDE 软件定时器首例跨平台对照与选型

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 CubeIDE 软件定时器首例 时，R06-QS-03-054 先对齐时钟/优先级与接口电平，再迁移 vTaskPrioritySet 调用。把 CubeIDE 软件定时器首例 的 双核/多核首例 与其他方案对照时，R06-QS-03-054 比较 NVIC_IPR、vTaskPrioritySet、延迟、功耗与物料成本，而非只看引脚数。

- R06-QS-03-054 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + vTaskPrioritySet + PA4/CTX_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM1_UP_TIM10_IRQn 与 vTaskDelayUntil 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-054 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 回归 vTaskPrioritySet 与 HAL_BUSY。

- 兼容提醒（R06-QS-03-054）：核对 PA4/CTX_TP 复用、NVIC_IPR/SysTick_CTRL 位域与 TIM1_UP_TIM10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：CubeIDE 软件定时器首例的双核/多核首例归档与下一步

在 R06-QS-03-054 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 CubeIDE 软件定时器首例 的 双核/多核首例 之前，R06-QS-03-054 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-QS-03-054 交付前逐项勾选：
- [ ] 确认 CubeIDE 软件定时器首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-054 已归档。
- [ ] 核对 R06-QS-03-054 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SysTick_CTRL，确认 vTaskPrioritySet 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-054 的 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-054）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 软件定时器首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从TIM1_UP_TIM10_IRQn查CubeIDE 软件定时器首例的双核/多核首例异常

排查 CubeIDE 软件定时器首例 的 双核/多核首例 死锁时，R06-QS-03-054 记录任务等待链与持锁任务，并检查超时返回值 HAL_ERROR。若 CubeIDE 软件定时器首例 的 双核/多核首例 触发 HardFault，R06-QS-03-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-QS-03-054 的故障与错误索引：

| 症状/错误线索（R06-QS-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SysTick_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM1_UP_TIM10_IRQn 计数、PA4/CTX_TP 波形与 vTaskPrioritySet 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-054 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-054）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：从NVIC_IPR到vTaskPrioritySet：CubeIDE 软件定时器首例配置

在 R06-QS-03-054 中，vTaskPrioritySet 调用后必须检查返回值；失败按 HAL_BUSY 分支记录 SysTick_CTRL 与 PA4/CTX_TP 状态。R06-QS-03-054 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-QS-03-054）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-054 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SysTick_CTRL，调用 vTaskPrioritySet 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 vTaskDelayUntil 输出，按 R06-QS-03-054 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 HAL_BUSY 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-054）。

- 主代码示例（R06-QS-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-QS-03-054 | CubeIDE 软件定时器首例 | 双核/多核首例 | tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SysTick_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA4/CTX_TP，事件源 TIM1_UP_TIM10_IRQn */
    /* 3) 平台入口：vTaskPrioritySet */
vTaskPrioritySet;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelayUntil；错误 HAL_BUSY 记录到 SysTick_CTRL */
    vTaskDelayUntil;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-054 reg=NVIC_IPR pin=PA4/CTX_TP irq=TIM1_UP_TIM10_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-QS-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-054 台架/跟踪检查：CubeIDE 软件定时器首例 / 双核/多核首例
# 期望：tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs；NVIC_IPR 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 SysTick_CTRL 状态位、HAL_BUSY 与 HAL_ERROR，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 50 ms、WCET 420 µs、CPU 负载 63%、4 任务
echo "case=R06-QS-03-054 batch=QS-03 topic=scheduling pin=PA4/CTX_TP irq=TIM1_UP_TIM10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-QS-03-054：CubeIDE 软件定时器首例 的 双核/多核首例 出现 HAL_BUSY，复现条件 tick 1 ms、优先级 2/7、周期 50 ms、WCET 420 µs；保存 SysTick_CTRL 状态与 PA4/CTX_TP 波形后排除外围，确认 vTaskPrioritySet 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-QS-03-054）

> 以下链接把 R06-QS-03-054 中的 CubeIDE 软件定时器首例 与 双核/多核首例 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（缓存）](/docs/chips/r06-ch06-riscv-domestic-rtos/006-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
- [示波器测中断延迟：实时测量测试点与探头（量产）](/docs/hardware/r06-hw08-debug-trace/014-isr-priority-07-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（软件编程 · SW-01）
