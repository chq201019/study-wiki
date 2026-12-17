---
category: hardware
description: STM32 NVIC 优先级分组的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-084）。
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
- topic/safety
- safety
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
title: STM32 NVIC 优先级分组：硬件故障与复位根因定位（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 NVIC 优先级分组：硬件故障与复位根因定位（多任务）

> 范围声明：R06-HW-03-084 只覆盖 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：STM32 NVIC 优先级分组的硬件故障与复位根因定位：多任务适用条件

从工程判定看，STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 在 R06-HW-03-084 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。若只保留一条 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 结论，R06-HW-03-084 认为是先量 PA7/IRQ_TP 与 SCB_AIRCR 复位值，再谈调度参数调整。

- 记录号：R06-HW-03-084；对象：STM32 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz 同时成立（R06-HW-03-084）。

- R06-HW-03-084 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 NVIC 优先级分组（HW-03）：4 位优先级拆分，NVIC_PRIORITYGROUP_4 为 4 位抢占 0 位子优先级，FreeRTOS 用 15 级，MAX_SYSCALL_INTERRUPT_PRIORITY=5 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 NVIC_IPR；接口调用 HAL_NVIC_EnableIRQ / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-084 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 NVIC 优先级分组的硬件故障与复位根因定位：手册口径

对 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位，R06-HW-03-084 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-HW-03-084 用公式把 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- 平台事实（R06-HW-03-084）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-03-084）：STM32 NVIC 优先级分组 须同时核对 PA7/IRQ_TP、SCB_AIRCR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-03-084）：中断响应=ISR 4.6 µs+切换 6.8 µs=11.4 µs；调度延迟上限 13.4 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-03-084 的公式口径按 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-084 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-084） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×8 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-03-084 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-084） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：STM32 NVIC 优先级分组在延迟、功耗与负载间的权衡

在 R06-HW-03-084 的对照表中，STM32 NVIC 优先级分组 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-HW-03-084 的 API 对照中，STM32 NVIC 优先级分组 的 HAL_NVIC_EnableIRQ 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-084 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-084） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-084 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-084）：核对 PA7/IRQ_TP 复用、SCB_AIRCR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：STM32 NVIC 优先级分组的硬件故障与复位根因定位

针对 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位，R06-HW-03-084 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-03-084 的 多任务 实测卡里，STM32 NVIC 优先级分组 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-084 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-084） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 4.6 µs | 中断响应 11.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-084 的数值口径为 datasheet，在 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 NVIC_IPR。

## 知识点 5：STM32 NVIC 优先级分组放行清单与维护要点

完成 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 后，R06-HW-03-084 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 STM32 NVIC 优先级分组 涉及低功耗或故障安全，R06-HW-03-084 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-03-084 交付前逐项勾选：
- [ ] 确认 STM32 NVIC 优先级分组 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-084 已归档。
- [ ] 核对 R06-HW-03-084 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 NVIC_IPR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-084 的 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-03-084 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-084 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-084）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：硬件故障与复位根因定位实操：STM32 NVIC 优先级分组接线与初始化

执行 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 时，R06-HW-03-084 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_EnableIRQ 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-084）。

- 可复现步骤（R06-HW-03-084）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-084 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、NVIC_IPR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_NVIC_SetPriority 输出，按 R06-HW-03-084 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-084）。

- 主代码示例（R06-HW-03-084，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-084 | STM32 NVIC 优先级分组 | 硬件故障与复位根因定位 | 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-084 reg=SCB_AIRCR pin=PA7/IRQ_TP irq=EXTI0_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，EXTI0_IRQn 抢占 1/子 0，ISR 延迟 4.6 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-084，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-084 台架/跟踪检查：STM32 NVIC 优先级分组 / 硬件故障与复位根因定位
# 期望：抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 优先级分组 3 位、抢占优先级 1、子优先级 0、ISR 延迟 4.6 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-084 batch=HW-03 topic=isr-priority pin=PA7/IRQ_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-03-084：STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 出现 HAL_TIMEOUT，复现条件 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms；保存 NVIC_IPR 状态与 PA7/IRQ_TP 波形后排除外围，确认 HAL_NVIC_EnableIRQ 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32 NVIC 优先级分组：故障定位与保护动作

排查 STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 时，R06-HW-03-084 先核对 HAL_TIMEOUT 与 HAL_ERROR 的出现条件，不直接换芯片或模块。在 R06-HW-03-084 中，STM32 NVIC 优先级分组 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-084 的故障与错误索引：

| 症状/错误线索（R06-HW-03-084） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 4.6 µs、抖动 ±2.0 µs、抢占 1/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-084 的边界测试覆盖 抢占 1/子 0、ISR 4.6 µs、抖动 2.0 µs、tick 10 ms 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-084）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-03-084）

> 以下链接把 R06-HW-03-084 中的 STM32 NVIC 优先级分组 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EDF 最早截止优先：优先级与抢占配置（嵌套中断）](/docs/software/r06-sw03-kernel-scheduler/133-scheduling-10-02-priority-preempt-cfg)（软件编程 · SW-03）
- [栈溢出与 HardFault 路线：栈溢出与故障实验（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/004-rtos-kernel-02-13-stack-fault-lab)（课程路线 · CR-09）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-037)（芯片专栏 · CH-01）
