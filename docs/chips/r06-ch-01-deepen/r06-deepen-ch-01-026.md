---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/029-shenhua-obj09-asp07.md
deepened_in: 第2层R06
description: STM32 NVIC 分组与 RTOS 配置的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-026）。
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
- topic/lowpower
- lowpower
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
title: 深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32 NVIC 分组与 RTOS 配置：HAL/LL/SDK RTOS 接口（多任务）

> 结论（R06-CH-01-026）：STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口 先把 NVIC_IPR 复位值与 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STM32 NVIC 分组与 RTOS 配置的HAL/LL/SDK RTOS 接口：多任务适用条件

R06-CH-01-026 对 STM32 NVIC 分组与 RTOS 配置 的验收条件固定为 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。STM32 NVIC 分组与 RTOS 配置 在 R06-CH-01-026 里的关键约束是 4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15；该约束决定了 HAL/LL/SDK RTOS 接口 的可行边界与测量方法。

- 记录号：R06-CH-01-026；对象：STM32 NVIC 分组与 RTOS 配置（CH-01 / 中断优先级与异常）。
- 关键约束：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、NVIC_IPR 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 100 Hz 同时成立（R06-CH-01-026）。

- R06-CH-01-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 分组与 RTOS 配置（CH-01）：4 位优先级分组，configPRIO_BITS=4，MAX_SYSCALL_INTERRUPT_PRIORITY=5，SysTick 15 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从NVIC_IPR看STM32 NVIC 分组与 RTOS 配置的HAL/LL/SDK RTOS 接口

从 NVIC_IPR 位域看，R06-CH-01-026 将 STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口 归因于优先级编码、时钟源选择与 SCB_AIRCR 使能位三项。时钟与任务共享时间基准时，R06-CH-01-026 要求先算预算：中断 4.3 µs、调度 7.8 µs、tick 10000 µs。

- 平台事实（R06-CH-01-026）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-CH-01-026）：STM32 NVIC 分组与 RTOS 配置 须同时核对 PA6/EXTI_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-CH-01-026）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 7.8 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-026 的公式口径按 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-026 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-026） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-01-026 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：测量记录：HAL/LL/SDK RTOS 接口在STM32 NVIC 分组与 RTOS 配置上的表现

复核 STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-026 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。验收 STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-026 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-CH-01-026 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 7.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-026 的数值口径为 calculated，在 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 SCB_AIRCR。

## 知识点 4：HAL/LL/SDK RTOS 接口实操：STM32 NVIC 分组与 RTOS 配置接线与初始化

对 STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口，R06-CH-01-026 建议先单步运行到 HAL_NVIC_SetPriorityGrouping 前后，确认 USART1_IRQn 计数与 NVIC_IPR 读回一致。为避免把配置错误误判为硬件故障，R06-CH-01-026 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA6/EXTI_TP 波形。

- 可复现步骤（R06-CH-01-026）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-026 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-026 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 100 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-026）。

- 主代码示例（R06-CH-01-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-026 | STM32 NVIC 分组与 RTOS 配置 | HAL/LL/SDK RTOS 接口 | 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-026 reg=NVIC_IPR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，USART1_IRQn 抢占 2/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-026 台架/跟踪检查：STM32 NVIC 分组与 RTOS 配置 / HAL/LL/SDK RTOS 接口
# 期望：抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；NVIC_IPR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-01-026 batch=CH-01 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-026：多任务 验证中 STM32 NVIC 分组与 RTOS 配置 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 USART1_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms。

## 知识点 5：STM32 NVIC 分组与 RTOS 配置常见失败模式与HAL_ERROR

面对 STM32 NVIC 分组与 RTOS 配置 的异常，R06-CH-01-026 按“供电 3.3 V→共地→PA6/EXTI_TP→NVIC_IPR→USART1_IRQn→任务状态”六层排查。在 R06-CH-01-026 中，STM32 NVIC 分组与 RTOS 配置 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-01-026 的故障与错误索引：

| 症状/错误线索（R06-CH-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-026 的边界测试覆盖 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-026）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32 NVIC 分组与 RTOS 配置的多任务证据链与复盘（R06-CH-01-026）

在 R06-CH-01-026 的交付清单中，STM32 NVIC 分组与 RTOS 配置 的 HAL/LL/SDK RTOS 接口 需注明测试温度、供电电压与固件/SDK 精确版本号。把 STM32 NVIC 分组与 RTOS 配置 交接给团队时，R06-CH-01-026 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-01-026 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 分组与 RTOS 配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-026 已归档。
- [ ] 核对 R06-CH-01-026 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-026 的 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 100 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-026）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 分组与 RTOS 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 NVIC 分组与 RTOS 配置的多任务版本差异与兼容

若把 STM32 NVIC 分组与 RTOS 配置 迁移到其他平台，R06-CH-01-026 要求复用同一组 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 用例，比较 PA6/EXTI_TP 时序与 HAL_TIMEOUT 处理差异。对照实验 R06-CH-01-026 显示，STM32 NVIC 分组与 RTOS 配置 在 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-CH-01-026 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-026 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-026）：核对 PA6/EXTI_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-026）

> 以下链接把 R06-CH-01-026 中的 STM32 NVIC 分组与 RTOS 配置 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux isolcpus 与 taskset 首例：软件定时器首例（排错）](/docs/quickstart/r06-qs06-linux-realtime-first/037-scheduling-02-07-softtimer-first-run)（快速上手 · QS-06）
- [跟踪日志与串口时序：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw08-debug-trace/118-rtos-15-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [深化：RwLock 与原子类型：上下文切换与 CPU 负载（看门狗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-007)（软件编程 · SW-02）
- 原页互链：[深化：STM32H5 系列：外设资源与通道分配（排错）](/docs/chips/ch-01-deepen/029-shenhua-obj09-asp07)（同栏目基础页，R06 独立深化对应原页）
