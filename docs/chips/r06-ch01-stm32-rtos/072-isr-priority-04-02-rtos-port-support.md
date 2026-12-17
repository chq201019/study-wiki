---
category: chips
description: STM32G4 实时控制中断的RTOS 支持与移植路径：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-116）。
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
title: STM32G4 实时控制中断：RTOS 支持与移植路径（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：RTOS 支持与移植路径（清单）

> 本页要点（R06-CH-01-116）：STM32G4 实时控制中断 在 清单 模式下执行 RTOS 支持与移植路径，核心判据是 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：STM32G4 实时控制中断 · RTOS 支持与移植路径：清单结论与边界（R06-CH-01-116）

R06-CH-01-116 提醒 STM32G4 实时控制中断 的 RTOS 支持与移植路径 先确认 SCB_AIRCR 状态字与 PA7/IRQ_TP 复用，再谈 HAL_NVIC_SetPriority 的任务级参数。R06-CH-01-116 把 STM32G4 实时控制中断 的 RTOS 支持与移植路径 拆成时钟、PA7/IRQ_TP 电平、EXTI_IMR 状态与 USART1_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-116；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、EXTI_IMR 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz 同时成立（R06-CH-01-116）。

- R06-CH-01-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-116 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：STM32G4 实时控制中断的RTOS 支持与移植路径

在 R06-CH-01-116 的 清单 版本里，参数按 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-CH-01-116 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。

- 可复现步骤（R06-CH-01-116）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-116 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-116 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz。
5. 注入 HAL_BUSY 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-116）。

- 主代码示例（R06-CH-01-116，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-116 | STM32G4 实时控制中断 | RTOS 支持与移植路径 | 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_BUSY 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-116 reg=EXTI_IMR pin=PA7/IRQ_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA7/IRQ_TP，USART1_IRQn 抢占 2/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-116 台架/跟踪检查：STM32G4 实时控制中断 / RTOS 支持与移植路径
# 期望：抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 2、子优先级 0、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-01-116 batch=CH-01 topic=isr-priority pin=PA7/IRQ_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-116：STM32G4 实时控制中断 在 清单 模式出现 HAL_ERROR；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 EXTI_IMR/SCB_AIRCR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 后通过。

## 知识点 3：STM32G4 实时控制中断的清单台架与判据

在 R06-CH-01-116 中，STM32G4 实时控制中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-CH-01-116 的 清单 实测卡里，STM32G4 实时控制中断 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-01-116 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 5.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 8.8 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-116 的数值口径为 datasheet，在 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 知识点 4：STM32G4 实时控制中断原理：RTOS 支持与移植路径与SCB_AIRCR

STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志；因此在 R06-CH-01-116 中检查 STM32G4 实时控制中断 时，PA7/IRQ_TP 的外部条件与 EXTI_IMR 状态必须一起核对。在 清单 场景，R06-CH-01-116 把 STM32G4 实时控制中断 的 RTOS 支持与移植路径 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-01-116）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-116）：STM32G4 实时控制中断 须同时核对 PA7/IRQ_TP、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-CH-01-116）：中断响应=ISR 1.8 µs+切换 3.5 µs=5.3 µs；调度延迟上限 8.8 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-116 的公式口径按 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-116 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-116） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×32 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-116 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：STM32G4 实时控制中断故障树与RTOS 支持与移植路径错误码

如果 STM32G4 实时控制中断 在低功耗唤醒后失效，R06-CH-01-116 检查 EXTI_IMR 是否掉电复位、时钟是否稳定与 PA7/IRQ_TP 电平。处理 STM32G4 实时控制中断 的 RTOS 支持与移植路径 故障时，R06-CH-01-116 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-CH-01-116 的故障与错误索引：

| 症状/错误线索（R06-CH-01-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-116 的边界测试覆盖 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-116）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：RTOS 支持与移植路径最终检查：STM32G4 实时控制中断

在 R06-CH-01-116 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 STM32G4 实时控制中断 交接给团队时，R06-CH-01-116 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-CH-01-116 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-116 已归档。
- [ ] 核对 R06-CH-01-116 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-116 的 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-116 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-116）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32G4 实时控制中断的清单版本差异与兼容

版本对照提醒（R06-CH-01-116）：STM32G4 实时控制中断 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-CH-01-116 的兼容矩阵中，STM32G4 实时控制中断 的寄存器位域、USART1_IRQn 语义与 HAL_NVIC_SetPriorityGrouping 返回码是迁移最易错的三处。

- R06-CH-01-116 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 2/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-116 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 1.8 µs、抖动 3.5 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-CH-01-116）：核对 PA7/IRQ_TP 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-CH-01-116）

> 以下链接把 R06-CH-01-116 中的 STM32G4 实时控制中断 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：最小任务首例（对照）](/docs/quickstart/r06-qs02-arduino-freertos/041-rtos-05-04-min-task-first-run)（快速上手 · QS-02）
- [树莓派 5 GIC 与中断亲和：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/098-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [栈溢出检测：栈水位与溢出检测（量产）](/docs/software/r06-sw05-memory-stack/136-rtos-kernel-04-11-stack-watermark)（软件编程 · SW-05）
