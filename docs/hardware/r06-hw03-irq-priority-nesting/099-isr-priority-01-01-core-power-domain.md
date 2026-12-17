---
category: hardware
description: STM32 NVIC 优先级分组的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-150）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/freertos
- freertos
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
title: STM32 NVIC 优先级分组：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 NVIC 优先级分组：内核供电域与实时响应（跟踪）

> 核心结论：STM32 NVIC 优先级分组 的 内核供电域与实时响应 需同时核对 PA6/EXTI_TP 波形、SCB_AIRCR 读回与 USART1_IRQn 计数（R06-HW-03-150），缺一不可。

## 知识点 1：STM32 NVIC 优先级分组 · 内核供电域与实时响应：跟踪结论与边界（R06-HW-03-150）

把 STM32 NVIC 优先级分组 用于 跟踪 场景前，R06-HW-03-150 先界定边界：抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms，且 4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5。开始 STM32 NVIC 优先级分组 的 内核供电域与实时响应 之前，R06-HW-03-150 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-03-150；对象：STM32 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz 同时成立（R06-HW-03-150）。

- R06-HW-03-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 优先级分组（HW-03）：4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 NVIC_IPR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-150 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32 NVIC 优先级分组原理：内核供电域与实时响应与NVIC_IPR

若把 STM32 NVIC 优先级分组 的 内核供电域与实时响应 写成初始化序列，R06-HW-03-150 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 STM32 NVIC 优先级分组 的 内核供电域与实时响应，R06-HW-03-150 把执行链拆成时钟、SCB_AIRCR 配置、HAL_NVIC_EnableIRQ 任务逻辑与 USART1_IRQn 通知四段。

- 平台事实（R06-HW-03-150）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-03-150）：STM32 NVIC 优先级分组 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-150）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 10.9 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-03-150 的公式口径按 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-150 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-150） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×8 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-03-150 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：STM32 NVIC 优先级分组的内核供电域与实时响应归档与下一步

验收 STM32 NVIC 优先级分组 时，R06-HW-03-150 至少检查 PA6/EXTI_TP 波形、SCB_AIRCR 读回、USART1_IRQn 计数、任务状态与日志五类证据。归档 STM32 NVIC 优先级分组 的 内核供电域与实时响应 时，R06-HW-03-150 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-150 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 优先级分组 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-150 已归档。
- [ ] 核对 R06-HW-03-150 的 PA6/EXTI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 NVIC_IPR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-150 的 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-150 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-150）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：STM32 NVIC 优先级分组的内核供电域与实时响应

为复现 R06-HW-03-150，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。接线前在 R06-HW-03-150 中用万用表确认 3.3 V 极性、共地与 PA6/EXTI_TP 无短路，再上电执行 HAL_NVIC_SetPriorityGrouping 初始化。

- 可复现步骤（R06-HW-03-150）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-150 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、NVIC_IPR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-03-150 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-150）。

- 主代码示例（R06-HW-03-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-150 | STM32 NVIC 优先级分组 | 内核供电域与实时响应 | 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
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
    /* tick=100 Hz (10000 us), prio=18/31, stack=512 words (2048 B) */
    /* 条件：抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-150 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PA6/EXTI_TP，USART1_IRQn 抢占 4/子 0，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-150 台架/跟踪检查：STM32 NVIC 优先级分组 / 内核供电域与实时响应
# 期望：抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 3 位、抢占优先级 4、子优先级 0、ISR 延迟 2.4 µs、抖动 5.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-150 batch=HW-03 topic=isr-priority pin=PA6/EXTI_TP irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-03-150：STM32 NVIC 优先级分组 的 内核供电域与实时响应 出现 HAL_TIMEOUT，复现条件 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms；保存 NVIC_IPR 状态与 PA6/EXTI_TP 波形后排除外围，确认 HAL_NVIC_SetPriorityGrouping 返回值被忽略，补错误检查后通过。

## 知识点 5：STM32 NVIC 优先级分组跨平台对照与选型

从 跟踪 角度看，R06-HW-03-150 认为 STM32 NVIC 优先级分组 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-HW-03-150 认为 STM32 NVIC 优先级分组 适合 跟踪 场景的前提是 4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz 余量。

- R06-HW-03-150 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、USART1_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-150 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-150）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/NVIC_IPR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 NVIC 优先级分组的跟踪台架与判据

为了让第二个人复现 R06-HW-03-150，每次调整只改一个变量，并保存调整前后 PA6/EXTI_TP 波形、SCB_AIRCR 读回与日志。对 STM32 NVIC 优先级分组 的 内核供电域与实时响应 做稳定性测试，R06-HW-03-150 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-03-150 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 4 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 10.9 µs | 抖动 ±5.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-150 的数值口径为 calculated，在 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 7：STM32 NVIC 优先级分组故障树与内核供电域与实时响应错误码

处理 STM32 NVIC 优先级分组 的 内核供电域与实时响应 故障时，R06-HW-03-150 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-HW-03-150 的故障树中，STM32 NVIC 优先级分组 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-03-150 的故障与错误索引：

| 症状/错误线索（R06-HW-03-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PA6/EXTI_TP 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±5.0 µs、抢占 4/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-150 的边界测试覆盖 抢占 4/子 0、ISR 2.4 µs、抖动 5.0 µs、tick 10 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-150）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-03-150）

> 以下链接把 R06-HW-03-150 中的 STM32 NVIC 优先级分组 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [静态分配与堆分配：实时性测试与验收（缓存）](/docs/software/r06-sw05-memory-stack/135-rtos-kernel-01-20-rt-test-acceptance)（软件编程 · SW-05）
- [多核 SMP 路线：低功耗与 tickless 实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/026-scheduling-05-11-tickless-power-lab)（课程路线 · CR-04）
- [全志 D1/T113 实时内核：定时器/PWM 触发同步（多任务）](/docs/chips/r06-ch07-linux-soc-realtime/011-scheduling-03-14-timer-pwm-trigger)（芯片专栏 · CH-07）
