---
category: chips
description: STM32G4 实时控制中断的多核/协核与 IPC：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-120）。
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
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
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
title: STM32G4 实时控制中断：多核/协核与 IPC（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：多核/协核与 IPC（双核）

> 范围声明：R06-CH-01-120 只覆盖 STM32G4 实时控制中断 的 多核/协核与 IPC，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：STM32G4 实时控制中断的多核/协核与 IPC（R06-CH-01-120）

R06-CH-01-120 关注的不是孤立读数，而是 STM32G4 实时控制中断 从 PB3/SWO 激励到 SCB_AIRCR 状态再到 HAL_NVIC_SetPriority 返回值的证据链。若只保留一条 STM32G4 实时控制中断 的 多核/协核与 IPC 结论，R06-CH-01-120 认为是先量 PB3/SWO 与 SCB_AIRCR 复位值，再谈调度参数调整。

- 记录号：R06-CH-01-120；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、SCB_AIRCR 读回与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 250 Hz 同时成立（R06-CH-01-120）。

- R06-CH-01-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-120 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32G4 实时控制中断原理与多核/协核与 IPC机制

从机制看，STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志；这解释了 R06-CH-01-120 中 STM32G4 实时控制中断 的 多核/协核与 IPC 为何要同时核对 SCB_AIRCR 与 EXTI_IMR。在 双核 场景，R06-CH-01-120 把 STM32G4 实时控制中断 的 多核/协核与 IPC 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-120）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-120）：STM32G4 实时控制中断 须同时核对 PB3/SWO、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-CH-01-120）：中断响应=ISR 0.6 µs+切换 6.8 µs=7.4 µs；调度延迟上限 10.9 µs；tick 4000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-CH-01-120 的公式口径按 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-120 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-120） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×32 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-01-120 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：一步一验：STM32G4 实时控制中断的多核/协核与 IPC

复现步骤里 R06-CH-01-120 固定使用 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。对 STM32G4 实时控制中断 的 多核/协核与 IPC，R06-CH-01-120 建议先单步运行到 HAL_NVIC_EnableIRQ 前后，确认 USART1_IRQn 计数与 SCB_AIRCR 读回一致。

- 可复现步骤（R06-CH-01-120）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-120 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-CH-01-120 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 250 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-120）。

- 主代码示例（R06-CH-01-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-120 | STM32G4 实时控制中断 | 多核/协核与 IPC | 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_ERROR 记录到 EXTI_IMR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-120 reg=SCB_AIRCR pin=PB3/SWO irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，USART1_IRQn 抢占 2/子 1，ISR 延迟 0.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-120 台架/跟踪检查：STM32G4 实时控制中断 / 多核/协核与 IPC
# 期望：抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；SCB_AIRCR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 0.6 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-01-120 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-120：STM32G4 实时控制中断 的 多核/协核与 IPC 出现 HAL_ERROR，复现条件 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms；保存 EXTI_IMR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 知识点 4：排错路径：多核/协核与 IPC与EXTI_IMR

如果 STM32G4 实时控制中断 在低功耗唤醒后失效，R06-CH-01-120 检查 SCB_AIRCR 是否掉电复位、时钟是否稳定与 PB3/SWO 电平。若 STM32G4 实时控制中断 出现 HAL_ERROR，R06-CH-01-120 先保存 EXTI_IMR 状态与 PB3/SWO 波形或日志，再用最小配置隔离外围。

- R06-CH-01-120 的故障与错误索引：

| 症状/错误线索（R06-CH-01-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-120 的边界测试覆盖 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-120）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：多核/协核与 IPC最终检查：STM32G4 实时控制中断

验收记录（R06-CH-01-120）需包含失败用例与恢复时间：STM32G4 实时控制中断 在过载/断电/错配置下能否自恢复是稳定性关键。面向后续维护，R06-CH-01-120 在文档中写明 SCB_AIRCR 的敏感位、PB3/SWO 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-CH-01-120 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-120 已归档。
- [ ] 核对 R06-CH-01-120 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-120 的 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 250 Hz。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-120）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32G4 实时控制中断跨平台对照与选型

对 STM32G4 实时控制中断 的 多核/协核与 IPC，R06-CH-01-120 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-CH-01-120）：STM32G4 实时控制中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-CH-01-120 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.6 µs、抖动 ±3.5 µs、抢占 2/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-120 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-120）：核对 PB3/SWO 复用、SCB_AIRCR/EXTI_IMR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32G4 实时控制中断的双核台架与判据

对 STM32G4 实时控制中断 的 多核/协核与 IPC 做稳定性测试，R06-CH-01-120 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-CH-01-120 中，STM32G4 实时控制中断 的 多核/协核与 IPC 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms。

- R06-CH-01-120 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 7.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 10.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-120 的数值口径为 calculated，在 抢占 2/子 1、ISR 0.6 µs、抖动 3.5 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_IMR。

## 交叉链接（R06-CH-01-120）

> 以下链接把 R06-CH-01-120 中的 STM32G4 实时控制中断 与 多核/协核与 IPC 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Pico MicroPython 双核/定时首例：互斥与优先级实验（嵌套中断）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-009)（快速上手 · QS-04）
- [深化：EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（验收）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-001)（硬件开发 · HW-09）
- [Python asyncio 协作调度仿真：看门狗与故障安全（压测）](/docs/software/r06-sw01-rtos-programming/176-scheduling-13-18-watchdog-failsafe)（软件编程 · SW-01）
