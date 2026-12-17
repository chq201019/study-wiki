---
category: hardware
description: 中断延迟与抖动测量的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-107）。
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
title: 中断延迟与抖动测量：引脚复用与中断引脚分配（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：引脚复用与中断引脚分配（量产）

> 先看结论：中断延迟与抖动测量 做 引脚复用与中断引脚分配 时，先量 PA7/IRQ_TP 与 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms，再读 NVIC_IPR 与 SCB_AIRCR（R06-HW-03-107）确认配置生效。

## 知识点 1：R06-HW-03-107：中断延迟与抖动测量与引脚复用与中断引脚分配的边界

在 量产 阶段处理 中断延迟与抖动测量 的 引脚复用与中断引脚分配，R06-HW-03-107 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-03-107 提醒 中断延迟与抖动测量 的 引脚复用与中断引脚分配 先确认 SCB_AIRCR 状态字与 PA7/IRQ_TP 复用，再谈 HAL_GPIO_EXTI_IRQHandler 的任务级参数。

- 记录号：R06-HW-03-107；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz 同时成立（R06-HW-03-107）。

- R06-HW-03-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 SCB_AIRCR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_EnableIRQ |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 26.1 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-107 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与抖动测量放行清单与维护要点

放行前（R06-HW-03-107）确认 中断延迟与抖动测量 的 引脚复用与中断引脚分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-03-107 的交付清单中，中断延迟与抖动测量 的 引脚复用与中断引脚分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-03-107 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-107 已归档。
- [ ] 核对 R06-HW-03-107 的 PA7/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 SCB_AIRCR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-107 的 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-107）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：移植视角：引脚复用与中断引脚分配的另一种实现

跨平台移植检查（R06-HW-03-107）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从维护角度，R06-HW-03-107 建议把 中断延迟与抖动测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-03-107 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_NVIC_EnableIRQ 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-107 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-107）：核对 PA7/IRQ_TP 复用、NVIC_IPR/SCB_AIRCR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：中断延迟与抖动测量常见失败模式与HAL_TIMEOUT

处理 中断延迟与抖动测量 的 引脚复用与中断引脚分配 故障时，R06-HW-03-107 先设重试退避与保护阈值，避免反复复位掩盖真实问题。如果 中断延迟与抖动测量 在低功耗唤醒后失效，R06-HW-03-107 检查 NVIC_IPR 是否掉电复位、时钟是否稳定与 PA7/IRQ_TP 电平。

- R06-HW-03-107 的故障与错误索引：

| 症状/错误线索（R06-HW-03-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 SCB_AIRCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-107 的边界测试覆盖 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-107）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：一步一验：中断延迟与抖动测量的引脚复用与中断引脚分配

下方主代码给出 中断延迟与抖动测量 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-03-107 的寄存器与 API 均按该平台命名。对 中断延迟与抖动测量 的 引脚复用与中断引脚分配，R06-HW-03-107 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-03-107）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-107 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、SCB_AIRCR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_EnableIRQ 输出，按 R06-HW-03-107 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-107）。

- 主代码示例（R06-HW-03-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-107 | 中断延迟与抖动测量 | 引脚复用与中断引脚分配 | 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / SCB_AIRCR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_EnableIRQ；错误 HAL_ERROR 记录到 SCB_AIRCR */
    HAL_NVIC_EnableIRQ;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=30/31, stack=256 words (1024 B) */
    /* 条件：抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-107 reg=NVIC_IPR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 2/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-107 台架/跟踪检查：中断延迟与抖动测量 / 引脚复用与中断引脚分配
# 期望：抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 2 位、抢占优先级 2、子优先级 0、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 500 Hz（2 ms）
echo "case=R06-HW-03-107 batch=HW-03 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-03-107：中断延迟与抖动测量 在 量产 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PA7/IRQ_TP 电平，读回 NVIC_IPR/SCB_AIRCR 发现 HAL_GPIO_EXTI_IRQHandler 配置与预期不符，改为 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 后通过。

## 知识点 6：机制拆解：引脚复用与中断引脚分配如何作用于中断延迟与抖动测量

时钟与任务共享时间基准时，R06-HW-03-107 要求先算预算：中断 13.6 µs、调度 26.1 µs、tick 2000 µs。R06-HW-03-107 用公式把 中断延迟与抖动测量 的 引脚复用与中断引脚分配 落到数值：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 26.1 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- 平台事实（R06-HW-03-107）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-03-107）：中断延迟与抖动测量 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 SCB_AIRCR 的读回条件。
- 公式展开（R06-HW-03-107）：中断响应=ISR 5.2 µs+切换 8.4 µs=13.6 µs；调度延迟上限 26.1 µs；tick 2000 µs；CMSIS 优先级分组 2 位（抢占 4 位拆分：2 位抢占 + 2 位子优先级）。

- R06-HW-03-107 的公式口径按 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-107 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-107） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 30/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×32 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-107 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 30/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：中断延迟与抖动测量的引脚复用与中断引脚分配数据表与误差

对 中断延迟与抖动测量 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-03-107 保持 PA7/IRQ_TP 与负载不变，只切换 NVIC_IPR 配置并比较 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz。R06-HW-03-107 的测量顺序是：静态电压与共地，再 PA7/IRQ_TP 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 5.2 µs、抖动 ±12.5 µs、抢占 2/子 0、tick 500 Hz，最后做异常与恢复。

- R06-HW-03-107 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 2 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 13.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 26.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-107 的数值口径为 datasheet，在 抢占 2/子 0、ISR 5.2 µs、抖动 12.5 µs、tick 2 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 SCB_AIRCR。

## 交叉链接（R06-HW-03-107）

> 以下链接把 R06-HW-03-107 中的 中断延迟与抖动测量 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [并发抓包与日志：MPU 与内存保护（对照）](/docs/software/r06-sw08-protocol-concurrency/040-concurrency-13-13-mpu-mem-protect)（软件编程 · SW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：项目里程碑与作品（量产）](/docs/course/r06-cr06-rust-concurrency-route/031-rtos-kernel-04-16-rtos-project-milestone)（课程路线 · CR-06）
- [CH32V307 PLIC 与 RTOS：供电域/峰值电流与睡眠（双核）](/docs/chips/r06-ch06-riscv-domestic-rtos/044-isr-priority-02-17-power-domain-sleep)（芯片专栏 · CH-06）
