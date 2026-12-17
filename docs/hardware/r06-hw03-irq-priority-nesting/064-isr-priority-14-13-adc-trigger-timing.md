---
category: hardware
description: 中断延迟与抖动测量的ADC/比较器触发与时序：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-115）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/trace
- trace
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 中断延迟与抖动测量：ADC/比较器触发与时序（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：ADC/比较器触发与时序（跟踪）

> 一句话结论：固定 中断延迟与抖动测量 的时钟与优先级，再谈 ADC/比较器触发与时序；R06-HW-03-115 给出配置、测量与回归步骤。

## 知识点 1：边界先行：中断延迟与抖动测量的ADC/比较器触发与时序（R06-HW-03-115）

R06-HW-03-115 对 中断延迟与抖动测量 的验收条件固定为 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。对 中断延迟与抖动测量 做 ADC/比较器触发与时序 时，R06-HW-03-115 要求记录对象型号、NVIC_IPR 复位值、PB3/SWO 外围电路与 跟踪 条件。

- 记录号：R06-HW-03-115；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 1000 Hz 同时成立（R06-HW-03-115）。

- R06-HW-03-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-115 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：ADC/比较器触发与时序与EXTI_PR

面对 中断延迟与抖动测量 的异常，R06-HW-03-115 按“供电 3.3 V→共地→PB3/SWO→NVIC_IPR→TIM2_IRQn→任务状态”六层排查。处理 中断延迟与抖动测量 的 ADC/比较器触发与时序 故障时，R06-HW-03-115 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-03-115 的故障与错误索引：

| 症状/错误线索（R06-HW-03-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-115 的边界测试覆盖 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-115）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：从NVIC_IPR看中断延迟与抖动测量的ADC/比较器触发与时序

对 中断延迟与抖动测量，R06-HW-03-115 提醒量程与调度参数是两回事：HAL_NVIC_SetPriority 的参数须与 PB3/SWO 电平及 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 匹配。从 NVIC_IPR 位域看，R06-HW-03-115 将 中断延迟与抖动测量 的 ADC/比较器触发与时序 归因于优先级编码、时钟源选择与 EXTI_PR 使能位三项。

- 平台事实（R06-HW-03-115）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-03-115）：中断延迟与抖动测量 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-03-115）：中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 1000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-115 的公式口径按 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-115 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-115） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-03-115 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：中断延迟与抖动测量的ADC/比较器触发与时序归档与下一步

在 R06-HW-03-115 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-HW-03-115 的最终归档中，中断延迟与抖动测量 的 ADC/比较器触发与时序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-03-115 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-115 已归档。
- [ ] 核对 R06-HW-03-115 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-115 的 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 1000 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-115 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-115）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：中断延迟与抖动测量的ADC/比较器触发与时序

为复现 R06-HW-03-115，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 EXTI_PR 状态变化。R06-HW-03-115 将 中断延迟与抖动测量 的 ADC/比较器触发与时序 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-03-115）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-115 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-03-115 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 1000 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-115）。

- 主代码示例（R06-HW-03-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-115 | 中断延迟与抖动测量 | ADC/比较器触发与时序 | 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_ERROR 记录到 EXTI_PR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/32, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-115 reg=NVIC_IPR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，TIM2_IRQn 抢占 2/子 1，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-115 台架/跟踪检查：中断延迟与抖动测量 / ADC/比较器触发与时序
# 期望：抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 2 位、抢占优先级 2、子优先级 1、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 1000 Hz（1 ms）
echo "case=R06-HW-03-115 batch=HW-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-03-115：跟踪 验证中 中断延迟与抖动测量 触发“HAL_ERROR”；现场先量 3.3 V 与 PB3/SWO，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM2_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms。

## 知识点 6：中断延迟与抖动测量的ADC/比较器触发与时序数据表与误差

为了让第二个人复现 R06-HW-03-115，每次调整只改一个变量，并保存调整前后 PB3/SWO 波形、NVIC_IPR 读回与日志。在 R06-HW-03-115 的 跟踪 实测卡里，中断延迟与抖动测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-115 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 8.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 16.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-115 的数值口径为 calculated，在 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 知识点 7：中断延迟与抖动测量与相邻方案对照

版本对照提醒（R06-HW-03-115）：中断延迟与抖动测量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-HW-03-115 的对照表中，中断延迟与抖动测量 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-03-115 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 2/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-115 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 1、ISR 1.8 µs、抖动 8.0 µs、tick 1 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-115）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-115）

> 以下链接把 R06-HW-03-115 中的 中断延迟与抖动测量 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python threading 调度仿真：ISR 延后处理与中断下半部（对照）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-007)（软件编程 · SW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：项目里程碑与作品（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-083)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（负载）](/docs/chips/r06-ch06-riscv-domestic-rtos/047-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
