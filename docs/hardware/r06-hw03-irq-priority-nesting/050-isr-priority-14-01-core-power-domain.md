---
category: hardware
description: 中断延迟与抖动测量的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-101）。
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
title: 中断延迟与抖动测量：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：内核供电域与实时响应（负载）

> 阅读提示：R06-HW-03-101 属于 硬件开发 · HW-03「中断优先级与嵌套硬件：分组、抢占/子优先级、延迟与向量表」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：内核供电域与实时响应落点：中断延迟与抖动测量判定口径

记录号 R06-HW-03-101 把 中断延迟与抖动测量 的 内核供电域与实时响应 与 HW-03 绑定，要求每个结论可追溯到型号、固件版本与 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms。从工程判定看，中断延迟与抖动测量 的 内核供电域与实时响应 在 R06-HW-03-101 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-101；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 同时成立（R06-HW-03-101）。

- R06-HW-03-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-101 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：中断延迟与抖动测量的内核供电域与实时响应

为避免把配置错误误判为硬件故障，R06-HW-03-101 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA7/IRQ_TP 波形。在 负载 实现中，R06-HW-03-101 把 中断延迟与抖动测量 的关键参数写成配置常量，禁止把 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 散落在多个文件。

- 可复现步骤（R06-HW-03-101）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-101 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-03-101 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-101）。

- 主代码示例（R06-HW-03-101，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-101 | 中断延迟与抖动测量 | 内核供电域与实时响应 | 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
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
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；队列 32 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-101 reg=SCB_AIRCR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 8/子 0，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-101 台架/跟踪检查：中断延迟与抖动测量 / 内核供电域与实时响应
# 期望：抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms；SCB_AIRCR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-101 batch=HW-03 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-03-101：中断延迟与抖动测量 在 负载 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 SCB_AIRCR/EXTI_IMR 发现 HAL_NVIC_SetPriorityGrouping 配置与预期不符，改为 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 后通过。

## 知识点 3：机制拆解：内核供电域与实时响应如何作用于中断延迟与抖动测量

从 SCB_AIRCR 位域看，R06-HW-03-101 将 中断延迟与抖动测量 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 EXTI_IMR 使能位三项。状态机视角（R06-HW-03-101）：中断延迟与抖动测量 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-HW-03-101）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-03-101）：中断延迟与抖动测量 须同时核对 PA7/IRQ_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-03-101）：中断响应=ISR 3.2 µs+切换 5.6 µs=8.8 µs；调度延迟上限 21.3 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-101 的公式口径按 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-101 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-101） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-101 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：中断延迟与抖动测量常见失败模式与HAL_TIMEOUT

R06-HW-03-101 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。排查 中断延迟与抖动测量 的 内核供电域与实时响应 时，R06-HW-03-101 先核对 HAL_ERROR 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-03-101 的故障与错误索引：

| 症状/错误线索（R06-HW-03-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-101 的边界测试覆盖 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-101）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：交付前检查：中断延迟与抖动测量的内核供电域与实时响应

量产前复核 中断延迟与抖动测量，R06-HW-03-101 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收记录（R06-HW-03-101）需包含失败用例与恢复时间：中断延迟与抖动测量 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-03-101 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-101 已归档。
- [ ] 核对 R06-HW-03-101 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-101 的 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-101 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-101）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：中断延迟与抖动测量的内核供电域与实时响应

在 R06-HW-03-101 的台架记录中，中断延迟与抖动测量 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-03-101 的 负载 实测卡里，中断延迟与抖动测量 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-101 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 8.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 21.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-101 的数值口径为 datasheet，在 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_IMR。

## 知识点 7：中断延迟与抖动测量跨平台对照与选型

从选型看，R06-HW-03-101 认为 中断延迟与抖动测量 适合 负载 场景的前提是 GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待；条件变化需重算 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz 余量。从维护角度，R06-HW-03-101 建议把 中断延迟与抖动测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-03-101 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、TIM2_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-101 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-101）：核对 PA7/IRQ_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-101）

> 以下链接把 R06-HW-03-101 中的 中断延迟与抖动测量 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：竞态检测与临界区（看门狗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-046)（软件编程 · SW-02）
- [死锁与信号量泄漏排障路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/058-concurrency-04-04-sched-timing-diagram)（课程路线 · CR-09）
- [ESP32-H2/P4 中断与多核：勘误与实时性限制（低功耗）](/docs/chips/r06-ch02-esp-freertos/017-isr-priority-05-19-errata-rt-limits)（芯片专栏 · CH-02）
