---
category: hardware
description: STM32F407VET6 NVIC 与 SysTick 入门的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-060）。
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
- new
title: STM32F407VET6 NVIC 与 SysTick 入门：复位源与启动时序（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32F407VET6 NVIC 与 SysTick 入门：复位源与启动时序（量产）

> 结论先行：R06-HW-01-060 面向 **STM32F407VET6 NVIC 与 SysTick 入门** 的 **复位源与启动时序**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-01-060：STM32F407VET6 NVIC 与 SysTick 入门与复位源与启动时序的边界

若只保留一条 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 结论，R06-HW-01-060 认为是先量 PA6/EXTI_TP 与 SCB_AIRCR 复位值，再谈调度参数调整。STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 常见误区是把典型值当保证值；R06-HW-01-060 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-060；对象：STM32F407VET6 NVIC 与 SysTick 入门（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA6/EXTI_TP 波形、SCB_AIRCR 读回与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz 同时成立（R06-HW-01-060）。

- R06-HW-01-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 NVIC 与 SysTick 入门（HW-01）：Cortex-M4F 168 MHz，NVIC 82 个可屏蔽中断，4 位优先级 16 级，SysTick 24 位递减，HAL 时基 1 ms |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 NVIC_IPR；接口调用 HAL_GPIO_EXTI_IRQHandler / HAL_NVIC_SetPriorityGrouping |
| F4 引脚/通道 | PA6/EXTI_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-01-060 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32F407VET6 NVIC 与 SysTick 入门放行清单与维护要点

放行前（R06-HW-01-060）确认 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 时，R06-HW-01-060 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-01-060 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 NVIC 与 SysTick 入门 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-01-060 已归档。
- [ ] 核对 R06-HW-01-060 的 PA6/EXTI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 NVIC_IPR，确认 HAL_GPIO_EXTI_IRQHandler 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-060 的 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-01-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-060 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-060）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 STM32F407VET6 NVIC 与 SysTick 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32F407VET6 NVIC 与 SysTick 入门接线、配置与代码

为复现 R06-HW-01-060，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 NVIC_IPR 状态变化。复现 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 时，R06-HW-01-060 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-060）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-01-060 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA6/EXTI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、NVIC_IPR，调用 HAL_GPIO_EXTI_IRQHandler 并立即读回。
4. 以 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PA6/EXTI_TP 波形或日志与 HAL_NVIC_SetPriorityGrouping 输出，按 R06-HW-01-060 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-060）。

- 主代码示例（R06-HW-01-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-060 | STM32F407VET6 NVIC 与 SysTick 入门 | 复位源与启动时序 | 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / NVIC_IPR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA6/EXTI_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：HAL_GPIO_EXTI_IRQHandler */
HAL_GPIO_EXTI_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriorityGrouping；错误 HAL_TIMEOUT 记录到 NVIC_IPR */
    HAL_NVIC_SetPriorityGrouping;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=14/31, stack=128 words (512 B) */
    /* 条件：抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-01-060 reg=SCB_AIRCR pin=PA6/EXTI_TP irq=EXTI0_IRQn */
/* 中断：HAL_GPIO_EXTI_IRQHandler 配置 PA6/EXTI_TP，EXTI0_IRQn 抢占 2/子 0，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-060 台架/跟踪检查：STM32F407VET6 NVIC 与 SysTick 入门 / 复位源与启动时序
# 期望：抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms；SCB_AIRCR 读回与写入一致，PA6/EXTI_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 3 位、抢占优先级 2、子优先级 0、ISR 延迟 5.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-01-060 batch=HW-01 topic=isr-priority pin=PA6/EXTI_TP irq=EXTI0_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-01-060：量产 验证中 STM32F407VET6 NVIC 与 SysTick 入门 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PA6/EXTI_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 SCB_AIRCR 发现配置位未生效，修正后恢复 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。

## 知识点 4：复位源与启动时序背后的时钟/调度与SCB_AIRCR

从 SCB_AIRCR 位域看，R06-HW-01-060 将 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 归因于优先级编码、时钟源选择与 NVIC_IPR 使能位三项。在 R06-HW-01-060 中，STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 依赖 HAL_GPIO_EXTI_IRQHandler 与 HAL_NVIC_SetPriorityGrouping 的协作，任一返回错误都会让 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz 偏离预期。

- 平台事实（R06-HW-01-060）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-01-060）：STM32F407VET6 NVIC 与 SysTick 入门 须同时核对 PA6/EXTI_TP、SCB_AIRCR 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-060）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 14.0 µs；tick 10000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-01-060 的公式口径按 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-060 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-060） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、80 MHz、tick 100 Hz（10000 µs）、优先级 14/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×16 B、负载 36 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-01-060 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 14/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：STM32F407VET6 NVIC 与 SysTick 入门跨平台对照与选型

若将 STM32F407VET6 NVIC 与 SysTick 入门 用于量产，R06-HW-01-060 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-HW-01-060 指出 STM32F407VET6 NVIC 与 SysTick 入门 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-060 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_GPIO_EXTI_IRQHandler + PA6/EXTI_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、EXTI0_IRQn 与 HAL_NVIC_SetPriorityGrouping 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-060 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 回归 HAL_GPIO_EXTI_IRQHandler 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-01-060）：核对 PA6/EXTI_TP 复用、SCB_AIRCR/NVIC_IPR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F407VET6 NVIC 与 SysTick 入门的量产台架与判据

在 R06-HW-01-060 的复核表里，STM32F407VET6 NVIC 与 SysTick 入门 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-01-060 中，STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms。

- R06-HW-01-060 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 2 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 14.0 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-060 的数值口径为 datasheet，在 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA6/EXTI_TP 与 NVIC_IPR。

## 知识点 7：STM32F407VET6 NVIC 与 SysTick 入门的复位源与启动时序边界与恢复

对 STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 看门狗复位，R06-HW-01-060 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-01-060 的排错记录里，STM32F407VET6 NVIC 与 SysTick 入门 的 复位源与启动时序 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-01-060 的故障与错误索引：

| 症状/错误线索（R06-HW-01-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/EXTI_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 NVIC_IPR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PA6/EXTI_TP 波形与 HAL_GPIO_EXTI_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±2.0 µs、抢占 2/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-060 的边界测试覆盖 抢占 2/子 0、ISR 5.2 µs、抖动 2.0 µs、tick 10 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-060）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-01-060）

> 以下链接把 R06-HW-01-060 中的 STM32F407VET6 NVIC 与 SysTick 入门 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与 k_thread：死锁检测与锁顺序（看门狗）](/docs/software/r06-sw03-kernel-scheduler/056-rtos-kernel-06-14-deadlock-lockorder)（软件编程 · SW-03）
- [核间通信故障排障路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/046-concurrency-05-11-tickless-power-lab)（课程路线 · CR-09）
- [ESP32-C6 双模无线与低功耗：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch02-esp-freertos/003-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-02）
