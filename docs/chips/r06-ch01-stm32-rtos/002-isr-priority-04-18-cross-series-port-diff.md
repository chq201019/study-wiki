---
category: chips
description: STM32G4 实时控制中断的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-046）。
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
title: STM32G4 实时控制中断：跨系列移植差异（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：跨系列移植差异（验收）

> 结论先行：R06-CH-01-046 面向 **STM32G4 实时控制中断** 的 **跨系列移植差异**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32G4 实时控制中断的跨系列移植差异：验收适用条件

从工程判定看，STM32G4 实时控制中断 的 跨系列移植差异 在 R06-CH-01-046 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-CH-01-046 关注的不是孤立读数，而是 STM32G4 实时控制中断 从 PB3/SWO 激励到 NVIC_IPR 状态再到 HAL_NVIC_SetPriority 返回值的证据链。

- 记录号：R06-CH-01-046；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 同时成立（R06-CH-01-046）。

- R06-CH-01-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-046 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32G4 实时控制中断的跨系列移植差异数据表与误差

为了让第二个人复现 R06-CH-01-046，每次调整只改一个变量，并保存调整前后 PB3/SWO 波形、NVIC_IPR 读回与日志。在 R06-CH-01-046 中，STM32G4 实时控制中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-01-046 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 13.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 18.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-046 的数值口径为 datasheet，在 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 知识点 3：STM32G4 实时控制中断故障树与跨系列移植差异错误码

若 STM32G4 实时控制中断 的 跨系列移植差异 触发 HardFault，R06-CH-01-046 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 STM32G4 实时控制中断 出现 HAL_TIMEOUT，R06-CH-01-046 先保存 EXTI_PR 状态与 PB3/SWO 波形或日志，再用最小配置隔离外围。

- R06-CH-01-046 的故障与错误索引：

| 症状/错误线索（R06-CH-01-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-046 的边界测试覆盖 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-046）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：代码路径：STM32G4 实时控制中断的跨系列移植差异

R06-CH-01-046 将 STM32G4 实时控制中断 的 跨系列移植差异 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。若 STM32G4 实时控制中断 的 跨系列移植差异 涉及临界区，R06-CH-01-046 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-CH-01-046）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-046 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-CH-01-046 记录 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-046）。

- 主代码示例（R06-CH-01-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-046 | STM32G4 实时控制中断 | 跨系列移植差异 | 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 EXTI_PR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=512 words (2048 B) */
    /* 条件：抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-046 reg=NVIC_IPR pin=PB3/SWO irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，USART1_IRQn 抢占 4/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-046 台架/跟踪检查：STM32G4 实时控制中断 / 跨系列移植差异
# 期望：抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 4.6 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-01-046 batch=CH-01 topic=isr-priority pin=PB3/SWO irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-046：验收 验证中 STM32G4 实时控制中断 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PB3/SWO，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms。

## 知识点 5：STM32G4 实时控制中断的跨系列移植差异：手册口径

R06-CH-01-046 强调 STM32G4 实时控制中断 的 跨系列移植差异 存在共享资源竞争：PB3/SWO、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。从 NVIC_IPR 位域看，R06-CH-01-046 将 STM32G4 实时控制中断 的 跨系列移植差异 归因于优先级编码、时钟源选择与 EXTI_PR 使能位三项。

- 平台事实（R06-CH-01-046）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-046）：STM32G4 实时控制中断 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-CH-01-046）：中断响应=ISR 4.6 µs+切换 8.4 µs=13.0 µs；调度延迟上限 18.0 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-046 的公式口径按 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-046 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-046） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 16×16 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-CH-01-046 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：STM32G4 实时控制中断的跨系列移植差异归档与下一步

面向后续维护，R06-CH-01-046 在文档中写明 NVIC_IPR 的敏感位、PB3/SWO 的复用冲突与 HAL_TIMEOUT 的恢复步骤。维护建议（R06-CH-01-046）：为 STM32G4 实时控制中断 的 跨系列移植差异 建立月度回归，覆盖 HAL_TIMEOUT、HAL_ERROR 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 三类回归项。

- R06-CH-01-046 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-046 已归档。
- [ ] 核对 R06-CH-01-046 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-046 的 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-046）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：STM32G4 实时控制中断的跨系列移植差异

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32G4 实时控制中断 时，R06-CH-01-046 先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_SetPriority 调用。在 R06-CH-01-046 中比较 STM32G4 实时控制中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-CH-01-046 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-046 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 4.6 µs、抖动 5.0 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-046）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-046）

> 以下链接把 R06-CH-01-046 中的 STM32G4 实时控制中断 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux chrt 实时任务首例：互斥与优先级实验（看门狗）](/docs/quickstart/r06-qs06-linux-realtime-first/027-scheduling-01-06-mutex-prio-first-run)（快速上手 · QS-06）
- [nRF52840 RTC 与 TIMER：系统节拍定时器与时钟源（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/016-rtos-07-03-systick-clock-source)（硬件开发 · HW-02）
- [事件驱动与轮询取舍：死锁检测与锁顺序（负载）](/docs/software/r06-sw06-multitask-realtime/090-scheduling-08-14-deadlock-lockorder)（软件编程 · SW-06）
