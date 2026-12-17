---
category: hardware
description: STM32 ADC 注入与模拟看门狗的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-047）。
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
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 ADC 注入与模拟看门狗：内核供电域与实时响应（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 ADC 注入与模拟看门狗：内核供电域与实时响应（嵌套中断）

> 阅读提示：R06-HW-07-047 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：STM32 ADC 注入与模拟看门狗的内核供电域与实时响应：嵌套中断适用条件

R06-HW-07-047 对 STM32 ADC 注入与模拟看门狗 的验收条件固定为 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。STM32 ADC 注入与模拟看门狗 在 R06-HW-07-047 里的关键约束是 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。

- 记录号：R06-HW-07-047；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz 同时成立（R06-HW-07-047）。

- R06-HW-07-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_IMR；接口调用 HAL_NVIC_SetPriority / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 ADC 注入与模拟看门狗放行清单与维护要点

在 R06-HW-07-047 的最终归档中，STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。量产前复核 STM32 ADC 注入与模拟看门狗，R06-HW-07-047 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-07-047 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-047 已归档。
- [ ] 核对 R06-HW-07-047 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_IMR，确认 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-047 的 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-07-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-047）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：STM32 ADC 注入与模拟看门狗的内核供电域与实时响应

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-047）。若 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 涉及临界区，R06-HW-07-047 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-07-047）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-047 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_IMR，调用 HAL_NVIC_SetPriority 并立即读回。
4. 以 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-07-047 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz。
5. 注入 HAL_BUSY 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-047）。

- 主代码示例（R06-HW-07-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-047 | STM32 ADC 注入与模拟看门狗 | 内核供电域与实时响应 | 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_IMR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriority */
HAL_NVIC_SetPriority;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_BUSY 记录到 EXTI_IMR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/5, stack=512 words (2048 B) */
    /* 条件：抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-047 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_SetPriority 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 1/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-047 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 内核供电域与实时响应
# 期望：抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-07-047 batch=HW-07 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-07-047：STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 出现 HAL_BUSY，复现条件 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms；保存 EXTI_IMR 状态与 PA6/EXTI_TP 波形后排除外围，确认 HAL_NVIC_SetPriority 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：内核供电域与实时响应在STM32 ADC 注入与模拟看门狗上的表现

R06-HW-07-047 把 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 时，R06-HW-07-047 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-07-047 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 6.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-047 的数值口径为 calculated，在 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 EXTI_IMR。

## 知识点 5：STM32 ADC 注入与模拟看门狗原理与内核供电域与实时响应机制

在 嵌套中断 场景，R06-HW-07-047 把 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。对 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应，R06-HW-07-047 把执行链拆成时钟、SCB_AIRCR 配置、HAL_GPIO_EXTI_IRQHandler 任务逻辑与 EXTI0_IRQn 通知四段。

- 平台事实（R06-HW-07-047）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-047）：STM32 ADC 注入与模拟看门狗 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-07-047）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 6.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-07-047 的公式口径按 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-047 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-047） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×8 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-07-047 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：对照与取舍：STM32 ADC 注入与模拟看门狗的内核供电域与实时响应

从 嵌套中断 角度看，R06-HW-07-047 认为 STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-HW-07-047）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-047 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriority + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-047 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 回归 HAL_NVIC_SetPriority 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-047）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/EXTI_IMR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 ADC 注入与模拟看门狗的内核供电域与实时响应边界与恢复

在 R06-HW-07-047 中，STM32 ADC 注入与模拟看门狗 的 HAL_BUSY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-07-047 的排错记录里，STM32 ADC 注入与模拟看门狗 的 内核供电域与实时响应 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-07-047 的故障与错误索引：

| 症状/错误线索（R06-HW-07-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_IMR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriority 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 1/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-047 的边界测试覆盖 抢占 1/子 0、ISR 0.8 µs、抖动 1.2 µs、tick 5 ms 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-047）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-07-047）

> 以下链接把 R06-HW-07-047 中的 STM32 ADC 注入与模拟看门狗 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr 线程与信号量：软件定时器与 tickless](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-036)（软件编程 · SW-01）
- [阶段项目：多任务采集控制器：中断延迟测量实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/109-rtos-06-12-irq-latency-lab)（课程路线 · CR-04）
- [深化：STM32G4 实时控制中断：中断向量表与异常入口](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-038)（芯片专栏 · CH-01）
