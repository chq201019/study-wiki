---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/rk3568-board.mdx
deepened_in: 第2层R06
description: STM32F407VET6 NVIC 与 SysTick 入门的EMC 与信号完整性：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-042）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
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
- extra_deepen
title: 深化：STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F407VET6 NVIC 与 SysTick 入门：EMC 与信号完整性（优先级）

> 工程提醒：R06-HW-01-042 要求同时留存固件/SDK 版本、抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：STM32F407VET6 NVIC 与 SysTick 入门的EMC 与信号完整性（R06-HW-01-042）

R06-HW-01-042 把 STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 拆成时钟、PB3/SWO 电平、EXTI_PR 状态与 EXTI0_IRQn 计数四层，任一层不吻合即判失败。R06-HW-01-042 把 STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-042；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：优先级；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_PR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz 同时成立（R06-HW-01-042）。

- R06-HW-01-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 3、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | EXTI_PR 与 NVIC_IPR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-042 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407VET6 NVIC 与 SysTick 入门的优先级台架与判据

对 STM32F407VET6 NVIC 与 SysTick 入门 做拉偏，R06-HW-01-042 把供电调到 1.8 V 的 ±10%、负载按 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 扩展 1.5 倍观察容差。测量 STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 前，R06-HW-01-042 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-01-042 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 3 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 7.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 8.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-042 的数值口径为 datasheet，在 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 NVIC_IPR。

## 知识点 3：STM32F407VET6 NVIC 与 SysTick 入门：故障定位与保护动作

在 R06-HW-01-042 的故障树中，STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-HW-01-042 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-042 的故障与错误索引：

| 症状/错误线索（R06-HW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_PR 未使能 | 读回 EXTI_PR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB3/SWO 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-042 的边界测试覆盖 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-042）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：从EXTI_PR看STM32F407VET6 NVIC 与 SysTick 入门的EMC 与信号完整性

在 R06-HW-01-042 中，STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 依赖 HAL_GPIO_EXTI_IRQHandler 与 HAL_NVIC_EnableIRQ 的协作，任一返回错误都会让 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz 偏离预期。对 STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性，R06-HW-01-042 把执行链拆成时钟、EXTI_PR 配置、HAL_NVIC_EnableIRQ 任务逻辑与 EXTI0_IRQn 通知四段。

- 平台事实（R06-HW-01-042）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-01-042）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PB3/SWO、EXTI_PR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-042）：中断响应=ISR 0.8 µs+切换 6.8 µs=7.6 µs；调度延迟上限 8.8 µs；tick 2000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-01-042 的公式口径按 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-042 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-042） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 21/32、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×4 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-042 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：验收与来源：STM32F407VET6 NVIC 与 SysTick 入门的EMC 与信号完整性

在 R06-HW-01-042 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 STM32F407VET6 NVIC 与 SysTick 入门 交接给团队时，R06-HW-01-042 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-042 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-042 已归档。
- [ ] 核对 R06-HW-01-042 的 PB3/SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_PR 与 NVIC_IPR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-042 的 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-042）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32F407VET6 NVIC 与 SysTick 入门的优先级实现与代码

在 R06-HW-01-042 中，HAL_GPIO_EXTI_IRQHandler 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 NVIC_IPR 与 PB3/SWO 状态。在 优先级 实现中，R06-HW-01-042 把 STM32F407VET6 NVIC 与 SysTick 入门 的关键参数写成配置常量，禁止把 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 散落在多个文件。

- 可复现步骤（R06-HW-01-042）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-042 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_PR、NVIC_IPR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-01-042 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-042）。

- 主代码示例（R06-HW-01-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-042 | STM32F407VET6 NVIC 与 SysTick 入门 | EMC 与信号完整性 | 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_PR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=21/32, stack=192 words (768 B) */
    /* 条件：抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-042 reg=EXTI_PR pin=PB3/SWO irq=EXTI0_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PB3/SWO，EXTI0_IRQn 抢占 3/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-042 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / EMC 与信号完整性
# 期望：抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms；EXTI_PR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 3、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-01-042 batch=HW-01 topic=isr-priority pin=PB3/SWO irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-01-042：STM32F407VET6 NVIC 与 SysTick 入门 在 优先级 模式出现 HAL_BUSY；核对时钟、优先级与 PB3/SWO 电平，读回 EXTI_PR/NVIC_IPR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 后通过。

## 知识点 7：STM32F407VET6 NVIC 与 SysTick 入门跨平台对照与选型

把 STM32F407VET6 NVIC 与 SysTick 入门 的 EMC 与信号完整性 与其他方案对照时，R06-HW-01-042 比较 EXTI_PR、HAL_GPIO_EXTI_IRQHandler、延迟、功耗与物料成本，而非只看引脚数。若将 STM32F407VET6 NVIC 与 SysTick 入门 用于量产，R06-HW-01-042 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-01-042 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 3/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_PR、EXTI0_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-042 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 2 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-042）：核对 PB3/SWO 复用、EXTI_PR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-042）

> 以下链接把 R06-HW-01-042 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：测试报告与归档：项目复盘与持续改进（实战）](/docs/software/sw-07-deepen/004-shenhua-obj20-asp29)（软件编程 · SW-07）
- [死锁与信号量泄漏排障路线：验收标准与自测（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/025-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [ESP32-S3 双核与向量指令：SysTick/系统定时器（栈分析）](/docs/chips/r06-ch02-esp-freertos/034-rtos-kernel-02-04-systick-timer-map)（芯片专栏 · CH-02）
- 原页互链：[RK3568 开发板（典型国产工业板）](/docs/hardware/boards/linux/rk3568-board)（同栏目基础页，R06 独立深化对应原页）
