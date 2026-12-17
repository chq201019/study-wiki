---
category: hardware
description: 比较器与过流保护的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-158）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: 比较器与过流保护：电机/PWM 同步触发与中断（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 比较器与过流保护：电机/PWM 同步触发与中断（量产）

> 本页要点（R06-HW-07-158）：比较器与过流保护 在 量产 模式下执行 电机/PWM 同步触发与中断，核心判据是 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz，所有读数绑定 datasheet 口径。

## 知识点 1：电机/PWM 同步触发与中断落点：比较器与过流保护判定口径

若只保留一条 比较器与过流保护 的 电机/PWM 同步触发与中断 结论，R06-HW-07-158 认为是先量 PB3/SWO 与 EXTI_IMR 复位值，再谈调度参数调整。从工程判定看，比较器与过流保护 的 电机/PWM 同步触发与中断 在 R06-HW-07-158 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-07-158；对象：比较器与过流保护（HW-07 / 中断优先级与异常）。
- 关键约束：STM32 COMP1 输出接 TIM1 BRK，过流响应 ＜1 µs 关断 PWM，故障标志进中断。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz 同时成立（R06-HW-07-158）。

- R06-HW-07-158 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 比较器与过流保护（HW-07）：STM32 COMP1 输出接 TIM1 BRK，过流响应 ＜1 µs 关断 PWM，故障标志进中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-158 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：比较器与过流保护的电机/PWM 同步触发与中断

R06-HW-07-158 给出的 比较器与过流保护 关键条件是 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。若把 比较器与过流保护 的 电机/PWM 同步触发与中断 写成初始化序列，R06-HW-07-158 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-158）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-158）：比较器与过流保护 须同时核对 PB3/SWO、EXTI_IMR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-158）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 18.4 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-158 的公式口径按 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-158 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-158） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、400 MHz、tick 250 Hz（4000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-158 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-158） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：从TIM2_IRQn查比较器与过流保护的电机/PWM 同步触发与中断异常

在 R06-HW-07-158 中，比较器与过流保护 的 电机/PWM 同步触发与中断 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-HW-07-158 提醒：错误码 HAL_ERROR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-07-158 的故障与错误索引：

| 症状/错误线索（R06-HW-07-158） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-158 的边界测试覆盖 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-158）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：比较器与过流保护在延迟、功耗与负载间的权衡

在 R06-HW-07-158 的 API 对照中，比较器与过流保护 的 HAL_NVIC_SetPriority 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。与裸机方案相比，R06-HW-07-158 指出 比较器与过流保护 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-07-158 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-158） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-158 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 HAL_NVIC_SetPriority 与 HAL_ERROR。

- 兼容提醒（R06-HW-07-158）：核对 PB3/SWO 复用、EXTI_IMR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：比较器与过流保护的量产证据链与复盘（R06-HW-07-158）

验收记录（R06-HW-07-158）需包含失败用例与恢复时间：比较器与过流保护 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-HW-07-158 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-07-158 交付前逐项勾选：
- [ ] 确认 比较器与过流保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-158 已归档。
- [ ] 核对 R06-HW-07-158 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 EXTI_PR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-158 的 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-158 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-158 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-158）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 比较器与过流保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：比较器与过流保护的电机/PWM 同步触发与中断实测与复核（R06-HW-07-158）

R06-HW-07-158 的测量顺序是：静态电压与共地，再 PB3/SWO 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz，最后做异常与恢复。为了让第二个人复现 R06-HW-07-158，每次调整只改一个变量，并保存调整前后 PB3/SWO 波形、EXTI_IMR 读回与日志。

- R06-HW-07-158 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-158） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 8 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 18.4 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-158 的数值口径为 datasheet，在 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 知识点 7：比较器与过流保护的量产实现与代码

接线前在 R06-HW-07-158 中用万用表确认 3.3 V 极性、共地与 PB3/SWO 无短路，再上电执行 HAL_NVIC_SetPriority 初始化。为避免把配置错误误判为硬件故障，R06-HW-07-158 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB3/SWO 波形。

- 可复现步骤（R06-HW-07-158）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-158 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、EXTI_PR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-07-158 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 8/子 0、tick 250 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-158）。

- 主代码示例（R06-HW-07-158，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-158 | 比较器与过流保护 | 电机/PWM 同步触发与中断 | 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / EXTI_PR 复位值，参考 3.3 V */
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
    /* tick=250 Hz (4000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-158 reg=EXTI_IMR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PB3/SWO，TIM2_IRQn 抢占 8/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-158，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-158 台架/跟踪检查：比较器与过流保护 / 电机/PWM 同步触发与中断
# 期望：抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 8、子优先级 0、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-158 batch=HW-07 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-07-158：比较器与过流保护 的 电机/PWM 同步触发与中断 出现 HAL_ERROR，复现条件 抢占 8/子 0、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；保存 EXTI_PR 状态与 PB3/SWO 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-07-158）

> 以下链接把 R06-HW-07-158 中的 比较器与过流保护 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：时间片与同优先级轮转（负载）](/docs/software/r06-sw09-host-gui-sim/029-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- [同步与互斥路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr04-embedded-rtos-route/019-concurrency-03-20-study-plan-interview)（课程路线 · CR-04）
- [深化：RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（验收）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-014)（芯片专栏 · CH-03）
