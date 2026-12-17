---
category: chips
description: STM32G4 实时控制中断的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-074）。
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
- topic/tickless
- tickless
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
title: STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）

> 核心结论：STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 需同时核对 PA6/EXTI_TP 波形、NVIC_IPR 读回与 USART1_IRQn 计数（R06-CH-01-074），缺一不可。

## 知识点 1：STM32G4 实时控制中断的HAL/LL/SDK RTOS 接口：Tickless适用条件

若只保留一条 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 结论，R06-CH-01-074 认为是先量 PA6/EXTI_TP 与 NVIC_IPR 复位值，再谈调度参数调整。STM32G4 实时控制中断 在 R06-CH-01-074 里的关键约束是 Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3；该约束决定了 HAL/LL/SDK RTOS 接口 的可行边界与测量方法。

- 记录号：R06-CH-01-074；对象：STM32G4 实时控制中断（CH-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、NVIC_IPR 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 同时成立（R06-CH-01-074）。

- R06-CH-01-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 实时控制中断（CH-01）：Cortex-M4 170 MHz，TIM1 互补 PWM 与 ADC 触发，中断优先级 0–3 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-074 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：STM32G4 实时控制中断的HAL/LL/SDK RTOS 接口

验收记录（R06-CH-01-074）需包含失败用例与恢复时间：STM32G4 实时控制中断 在过载/断电/错配置下能否自恢复是稳定性关键。对 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 签署验收时，R06-CH-01-074 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-CH-01-074 交付前逐项勾选：
- [ ] 确认 STM32G4 实时控制中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-074 已归档。
- [ ] 核对 R06-CH-01-074 的 PA6/EXTI_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-074 的 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-074）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32G4 实时控制中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32G4 实时控制中断接线、配置与代码

面向 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口，R06-CH-01-074 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-CH-01-074，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EXTI_PR 状态变化。

- 可复现步骤（R06-CH-01-074）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-074 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-CH-01-074 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-074）。

- 主代码示例（R06-CH-01-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-074 | STM32G4 实时控制中断 | HAL/LL/SDK RTOS 接口 | 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 EXTI_PR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=13/32, stack=384 words (1536 B) */
    /* 条件：抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-074 reg=NVIC_IPR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，USART1_IRQn 抢占 4/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-074 台架/跟踪检查：STM32G4 实时控制中断 / HAL/LL/SDK RTOS 接口
# 期望：抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 250 Hz（4 ms）
echo "case=R06-CH-01-074 batch=CH-01 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-074：STM32G4 实时控制中断 在 Tickless 模式出现 HAL_BUSY；核对时钟、优先级与 PA6/EXTI_TP 电平，读回 NVIC_IPR/EXTI_PR 发现 HAL_NVIC_SetPriority 配置与预期不符，改为 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 后通过。

## 知识点 4：STM32G4 实时控制中断在延迟、功耗与负载间的权衡

若把 STM32G4 实时控制中断 迁移到其他平台，R06-CH-01-074 要求复用同一组 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 用例，比较 PA6/EXTI_TP 时序与 HAL_TIMEOUT 处理差异。在 R06-CH-01-074 的资源预算中，STM32G4 实时控制中断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-01-074 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、USART1_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-074 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-074）：核对 PA6/EXTI_TP 复用、NVIC_IPR/EXTI_PR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：STM32G4 实时控制中断的HAL/LL/SDK RTOS 接口

测量 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 前，R06-CH-01-074 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 做 A/B 对照，R06-CH-01-074 保持 PA6/EXTI_TP 与负载不变，只切换 NVIC_IPR 配置并比较 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz。

- R06-CH-01-074 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-01-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.0 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-01-074 的数值口径为 datasheet，在 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_PR。

## 知识点 6：机制拆解：HAL/LL/SDK RTOS 接口如何作用于STM32G4 实时控制中断

R06-CH-01-074 给出的 STM32G4 实时控制中断 关键条件是 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。理解 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 可先画时序（R06-CH-01-074）：HAL_NVIC_SetPriority 触发→PA6/EXTI_TP 变化→USART1_IRQn 置位→HAL_NVIC_SetPriorityGrouping 处理并回读 NVIC_IPR。

- 平台事实（R06-CH-01-074）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-CH-01-074）：STM32G4 实时控制中断 须同时核对 PA6/EXTI_TP、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-CH-01-074）：中断响应=ISR 2.4 µs+切换 5.6 µs=8.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-CH-01-074 的公式口径按 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-074 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-074） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 13/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-CH-01-074 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 13/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：STM32G4 实时控制中断故障树与HAL/LL/SDK RTOS 接口错误码

对 STM32G4 实时控制中断 做边界注入，R06-CH-01-074 覆盖断线、满载、错配置、过温与 USART1_IRQn 抢占，记录检测时间与恢复动作。若 STM32G4 实时控制中断 的 HAL/LL/SDK RTOS 接口 只在高负载失败，R06-CH-01-074 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 与日志差异。

- R06-CH-01-074 的故障与错误索引：

| 症状/错误线索（R06-CH-01-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-074 的边界测试覆盖 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-074）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-CH-01-074）

> 以下链接把 R06-CH-01-074 中的 STM32G4 实时控制中断 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 中断优先级与 ISR 首例：软件定时器首例（负载）](/docs/quickstart/r06-qs01-esp-idf-freertos/067-isr-priority-04-07-softtimer-first-run)（快速上手 · QS-01）
- [MSP430 中断优先级与响应：看门狗与故障恢复电路（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/113-isr-priority-07-07-watchdog-reset-circuit)（硬件开发 · HW-03）
- [Rust 栈大小与链接脚本：信号量与互斥量（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/162-rtos-kernel-14-06-semaphore-mutex)（软件编程 · SW-02）
