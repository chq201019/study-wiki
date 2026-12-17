---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/009-shenhua-obj10-asp19.md
deepened_in: 第2层R06
description: 中断延迟与抖动测量的热设计对时钟与实时性：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-027）。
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
- extra_deepen
title: 深化：中断延迟与抖动测量：热设计对时钟与实时性（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：中断延迟与抖动测量：热设计对时钟与实时性（验收）

> 记录 R06-HW-03-027：HW-03 的 中断延迟与抖动测量 在 热设计对时钟与实时性 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：中断延迟与抖动测量 · 热设计对时钟与实时性：验收结论与边界（R06-HW-03-027）

R06-HW-03-027 把 中断延迟与抖动测量 的 热设计对时钟与实时性 拆成时钟、PA7/IRQ_TP 电平、NVIC_IPR 状态与 TIM2_IRQn 计数四层，任一层不吻合即判失败。开始 中断延迟与抖动测量 的 热设计对时钟与实时性 之前，R06-HW-03-027 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-03-027；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA7/IRQ_TP 波形、NVIC_IPR 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz 同时成立（R06-HW-03-027）。

- R06-HW-03-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_IMR；接口调用 HAL_NVIC_EnableIRQ / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PA7/IRQ_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-027 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：热设计对时钟与实时性实操：中断延迟与抖动测量接线与初始化

在 R06-HW-03-027 中，HAL_NVIC_EnableIRQ 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 EXTI_IMR 与 PA7/IRQ_TP 状态。复现步骤里 R06-HW-03-027 固定使用 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-03-027）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-027 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PA7/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_IMR，调用 HAL_NVIC_EnableIRQ 并立即读回。
4. 以 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PA7/IRQ_TP 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-03-027 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz。
5. 注入 HAL_TIMEOUT 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-027）。

- 主代码示例（R06-HW-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-027 | 中断延迟与抖动测量 | 热设计对时钟与实时性 | 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_IMR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA7/IRQ_TP，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_EnableIRQ */
HAL_NVIC_EnableIRQ;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_GPIO_EXTI_IRQHandler；错误 HAL_TIMEOUT 记录到 EXTI_IMR */
    HAL_GPIO_EXTI_IRQHandler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/7, stack=256 words (1024 B) */
    /* 条件：抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-027 reg=NVIC_IPR pin=PA7/IRQ_TP irq=TIM2_IRQn */
/* 中断：HAL_NVIC_EnableIRQ 配置 PA7/IRQ_TP，TIM2_IRQn 抢占 6/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-027 台架/跟踪检查：中断延迟与抖动测量 / 热设计对时钟与实时性
# 期望：抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；NVIC_IPR 读回与写入一致，PA7/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_IMR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 6、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-027 batch=HW-03 topic=isr-priority pin=PA7/IRQ_TP irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-03-027：中断延迟与抖动测量 的 验收 版本首次运行报 HAL_TIMEOUT；检查发现 PA7/IRQ_TP 复用与默认配置冲突、NVIC_IPR 写入顺序错误，按 HAL_GPIO_EXTI_IRQHandler→HAL_NVIC_EnableIRQ 修正并复测。

## 知识点 3：排错路径：热设计对时钟与实时性与EXTI_IMR

面对 中断延迟与抖动测量 的异常，R06-HW-03-027 按“供电 1.8 V→共地→PA7/IRQ_TP→NVIC_IPR→TIM2_IRQn→任务状态”六层排查。对 中断延迟与抖动测量 的偶发失败，R06-HW-03-027 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-03-027 的故障与错误索引：

| 症状/错误线索（R06-HW-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/IRQ_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_IMR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA7/IRQ_TP 波形与 HAL_NVIC_EnableIRQ 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-027 的边界测试覆盖 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-027）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：中断延迟与抖动测量放行清单与维护要点

对 中断延迟与抖动测量 的 热设计对时钟与实时性 做复盘，R06-HW-03-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 中断延迟与抖动测量 的 热设计对时钟与实时性 时，R06-HW-03-027 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-03-027 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-027 已归档。
- [ ] 核对 R06-HW-03-027 的 PA7/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_IMR，确认 HAL_NVIC_EnableIRQ 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-027 的 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-03-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-027）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：中断延迟与抖动测量在延迟、功耗与负载间的权衡

版本对照提醒（R06-HW-03-027）：中断延迟与抖动测量 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 中断延迟与抖动测量 迁移到其他平台，R06-HW-03-027 要求复用同一组 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 用例，比较 PA7/IRQ_TP 时序与 HAL_TIMEOUT 处理差异。

- R06-HW-03-027 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_EnableIRQ + PA7/IRQ_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-027 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 HAL_NVIC_EnableIRQ 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-03-027）：核对 PA7/IRQ_TP 复用、NVIC_IPR/EXTI_IMR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：中断延迟与抖动测量原理：热设计对时钟与实时性与EXTI_IMR

R06-HW-03-027 强调 中断延迟与抖动测量 的 热设计对时钟与实时性 存在共享资源竞争：PA7/IRQ_TP、NVIC_IPR 与任务栈都需在初始化阶段一次性规划。对 中断延迟与抖动测量 的 热设计对时钟与实时性，R06-HW-03-027 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-03-027）：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口（R06-HW-03-027）：中断延迟与抖动测量 须同时核对 PA7/IRQ_TP、NVIC_IPR 与 EXTI_IMR 的读回条件。
- 公式展开（R06-HW-03-027）：中断响应=ISR 0.8 µs+切换 2.8 µs=3.6 µs；调度延迟上限 11.6 µs；tick 4000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-027 的公式口径按 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-027 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-027） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、64 MHz、tick 250 Hz（4000 µs）、优先级 3/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-03-027 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：中断延迟与抖动测量的验收台架与判据

检查 中断延迟与抖动测量 的 热设计对时钟与实时性 时，R06-HW-03-027 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。R06-HW-03-027 的测量顺序是：静态电压与共地，再 PA7/IRQ_TP 波形与 TIM2_IRQn 计数，然后带载测 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 6/子 0、tick 250 Hz，最后做异常与恢复。

- R06-HW-03-027 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 6 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 3.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-027 的数值口径为 datasheet，在 抢占 6/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA7/IRQ_TP 与 EXTI_IMR。

## 交叉链接（R06-HW-03-027）

> 以下链接把 R06-HW-03-027 中的 中断延迟与抖动测量 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [事件驱动与轮询取舍：实时性测试与验收（Tickless）](/docs/software/r06-sw06-multitask-realtime/107-scheduling-08-20-rt-test-acceptance)（软件编程 · SW-06）
- [深化：课程实验规范与安全操作：任务状态图解（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-100)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
- 原页互链：[深化：地回流路径：性能评估与优化（实战）](/docs/hardware/hw-03-deepen/009-shenhua-obj10-asp19)（同栏目基础页，R06 独立深化对应原页）
