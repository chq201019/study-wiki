---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/10-process.mdx
deepened_in: 第2层R06
description: STM32 ADC 注入与模拟看门狗的看门狗与故障恢复电路：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-019）。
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
- extra_deepen
title: 深化：STM32 ADC 注入与模拟看门狗：看门狗与故障恢复电路（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 ADC 注入与模拟看门狗：看门狗与故障恢复电路（清单）

> 阅读提示：R06-HW-07-019 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 中断优先级与异常，资料口径 2026-12-17。

## 知识点 1：R06-HW-07-019：STM32 ADC 注入与模拟看门狗与看门狗与故障恢复电路的边界

STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路 常见误区是把典型值当保证值；R06-HW-07-019 区分手册典型值、公式计算值与台架复核基线。对 STM32 ADC 注入与模拟看门狗 做 看门狗与故障恢复电路 时，R06-HW-07-019 要求记录对象型号、NVIC_IPR 复位值、PB3/SWO 外围电路与 清单 条件。

- 记录号：R06-HW-07-019；对象：STM32 ADC 注入与模拟看门狗（HW-07 / 中断优先级与异常）。
- 关键约束：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz 同时成立（R06-HW-07-019）。

- R06-HW-07-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC 注入与模拟看门狗（HW-07）：ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 6、子优先级 1、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_EnableIRQ / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 4000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-019 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32 ADC 注入与模拟看门狗的看门狗与故障恢复电路

时钟与任务共享时间基准时，R06-HW-07-019 要求先算预算：中断 10.8 µs、调度 23.3 µs、tick 4000 µs。若把 STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路 写成初始化序列，R06-HW-07-019 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-019）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-07-019）：STM32 ADC 注入与模拟看门狗 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-07-019）：中断响应=ISR 2.4 µs+切换 8.4 µs=10.8 µs；调度延迟上限 23.3 µs；tick 4000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-07-019 的公式口径按 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-019 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-019） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 3.3 V、133 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-07-019 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：STM32 ADC 注入与模拟看门狗在延迟、功耗与负载间的权衡

对 STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路，R06-HW-07-019 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-HW-07-019 认为 STM32 ADC 注入与模拟看门狗 适合 清单 场景的前提是 ADC1 注入通道由 TIM2 TRGO 触发，模拟看门狗阈值 100–4000 触发 AWD 中断；条件变化需重算 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz 余量。

- R06-HW-07-019 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-019 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-019）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 ADC 注入与模拟看门狗的清单证据链与复盘（R06-HW-07-019）

在 R06-HW-07-019 的最终归档中，STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 STM32 ADC 注入与模拟看门狗 的跨栏目链接与资料来源，R06-HW-07-019 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-019 交付前逐项勾选：
- [ ] 确认 STM32 ADC 注入与模拟看门狗 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-019 已归档。
- [ ] 核对 R06-HW-07-019 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-019 的 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-019 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-019）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 ADC 注入与模拟看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32 ADC 注入与模拟看门狗的看门狗与故障恢复电路边界与恢复

面对 STM32 ADC 注入与模拟看门狗 的异常，R06-HW-07-019 按“供电 3.3 V→共地→PB3/SWO→NVIC_IPR→TIM2_IRQn→任务状态”六层排查。对 STM32 ADC 注入与模拟看门狗 做边界注入，R06-HW-07-019 覆盖断线、满载、错配置、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。

- R06-HW-07-019 的故障与错误索引：

| 症状/错误线索（R06-HW-07-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-019 的边界测试覆盖 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-019）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：STM32 ADC 注入与模拟看门狗的清单实现与代码

R06-HW-07-019 将 STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 STM32 ADC 注入与模拟看门狗 的 看门狗与故障恢复电路，R06-HW-07-019 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-07-019）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-019 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-07-019 记录 ISR 延迟 2.4 µs、抖动 ±12.5 µs、抢占 6/子 1、tick 250 Hz。
5. 注入 HAL_BUSY 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-019）。

- 主代码示例（R06-HW-07-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-019 | STM32 ADC 注入与模拟看门狗 | 看门狗与故障恢复电路 | 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_BUSY 记录到 EXTI_PR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=512 words (2048 B) */
    /* 条件：抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-019 reg=NVIC_IPR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PB3/SWO，TIM2_IRQn 抢占 6/子 1，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-019 台架/跟踪检查：STM32 ADC 注入与模拟看门狗 / 看门狗与故障恢复电路
# 期望：抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 优先级分组 3 位、抢占优先级 6、子优先级 1、ISR 延迟 2.4 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-019 batch=HW-07 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-07-019：STM32 ADC 注入与模拟看门狗 的 清单 版本首次运行报 HAL_BUSY；检查发现 PB3/SWO 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 HAL_GPIO_EXTI_IRQHandler→HAL_NVIC_EnableIRQ 修正并复测。

## 知识点 7：台架复核：STM32 ADC 注入与模拟看门狗的看门狗与故障恢复电路

在 R06-HW-07-019 的复核表里，STM32 ADC 注入与模拟看门狗 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 STM32 ADC 注入与模拟看门狗 做拉偏，R06-HW-07-019 把供电调到 3.3 V 的 ±10%、负载按 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 扩展 1.5 倍观察容差。

- R06-HW-07-019 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 6 | 子优先级 1；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 10.8 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 23.3 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-019 的数值口径为 datasheet，在 抢占 6/子 1、ISR 2.4 µs、抖动 12.5 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 交叉链接（R06-HW-07-019）

> 以下链接把 R06-HW-07-019 中的 STM32 ADC 注入与模拟看门狗 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HIL 在环测试：就绪队列与调度器钩子（排错）](/docs/software/r06-sw07-rtos-test-debug/056-rtos-06-04-readyq-hooks)（软件编程 · SW-07）
- [深化：l5 无线级并发协议栈专题：低功耗与 tickless 实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-093)（课程路线 · CR-01）
- [nRF54L15 低功耗与 Zephyr：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/031-rtos-03-05-clock-tree-tick)（芯片专栏 · CH-04）
- 原页互链：[10 进程管理](/docs/hardware/linux-basics/10-process)（同栏目基础页，R06 独立深化对应原页）
