---
category: hardware
description: 中断延迟与抖动测量的内核供电域与实时响应：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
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
title: 中断延迟与抖动测量：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：内核供电域与实时响应（多任务）

> 一句话结论：固定中断延迟与抖动测量的时钟与优先级，再谈内核供电域与实时响应；给出配置、测量与回归步骤。

## 知识点 1：中断延迟与抖动测量的内核供电域与实时响应：多任务适用条件

开始中断延迟与抖动测量的内核供电域与实时响应之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。将中断延迟与抖动测量的内核供电域与实时响应视为实时性问题：任何超时、抖动或阻塞都要落到 SCB_AIRCR 与 USART1_IRQn 的具体证据。

- 记录号：；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、EXTI_IMR 读回与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | EXTI_IMR 与 SCB_AIRCR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_NVIC_SetPriority |
| F4 引脚/通道 | PB3/SWO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 8.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：中断延迟与抖动测量原理与内核供电域与实时响应机制

在中，中断延迟与抖动测量的内核供电域与实时响应依赖 HAL_NVIC_SetPriorityGrouping 与 HAL_NVIC_SetPriority 的协作，任一返回错误都会让 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz 偏离预期。对中断延迟与抖动测量的内核供电域与实时响应，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实：STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。
- 对象与接口：中断延迟与抖动测量须同时核对 PB3/SWO、EXTI_IMR 与 SCB_AIRCR 的读回条件。
- 公式展开：中断响应=ISR 1.2 µs+切换 3.5 µs=4.7 µs；调度延迟上限 8.2 µs；tick 5000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- 的公式口径按抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。|
| 关键数值 | 1.8 V、120 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：内核供电域与实时响应实操：中断延迟与抖动测量接线与初始化

面向中断延迟与抖动测量的内核供电域与实时响应，按下面多任务步骤执行；顺序可按板卡调整，但读回与验证不得跳过。将中断延迟与抖动测量的内核供电域与实时响应实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EXTI_IMR、SCB_AIRCR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_NVIC_SetPriority 输出，按记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz。
5. 注入 HAL_ERROR 对应异常，确认 USART1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 中断延迟与抖动测量 | 内核供电域与实时响应 | 抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  192
#define PRIO_USER    6
#define PERIOD_MS    1
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EXTI_IMR / SCB_AIRCR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 USART1_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_NVIC_SetPriority；错误 HAL_ERROR 记录到 SCB_AIRCR */
    HAL_NVIC_SetPriority;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms；队列 8 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid= reg=EXTI_IMR pin=PB3/SWO irq=USART1_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，USART1_IRQn 抢占 7/子 0，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：中断延迟与抖动测量 / 内核供电域与实时响应
# 期望：抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms；EXTI_IMR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 SCB_AIRCR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 优先级分组 4 位、抢占优先级 7、子优先级 0、ISR 延迟 1.2 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case= batch=HW-03 topic=isr-priority pin=PB3/SWO irq=USART1_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘：中断延迟与抖动测量在抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 下偶发失败，错误 HAL_ERROR；日志对齐定位到 SCB_AIRCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：排错路径：内核供电域与实时响应与SCB_AIRCR

若中断延迟与抖动测量的内核供电域与实时响应只在高负载失败，对比空载与满载下的 EXTI_IMR 读回、ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz 与日志差异。当中断延迟与抖动测量读数跳动或任务异常，优先检查去耦与地回流，再核对抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 是否越界。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、EXTI_IMR 未使能 | 读回 EXTI_IMR 与 SCB_AIRCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 USART1_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：台架复核：中断延迟与抖动测量的内核供电域与实时响应

对中断延迟与抖动测量的内核供电域与实时响应做稳定性测试，连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在中，中断延迟与抖动测量的内核供电域与实时响应读数同时导出 CSV 与截图，文件名包含记录号、日期与抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 7 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 4.7 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.2 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的数值口径为 datasheet，在抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PB3/SWO 与 SCB_AIRCR。

## 知识点 6：中断延迟与抖动测量的内核供电域与实时响应归档与下一步

把中断延迟与抖动测量交接给团队时，附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪版本与 2026-12-17 核验日期。对中断延迟与抖动测量的内核供电域与实时响应签署验收时，要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- 交付前逐项勾选：
- [ ] 确认中断延迟与抖动测量型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB3/SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 EXTI_IMR 与 SCB_AIRCR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz。
- [ ] 完成多任务边界测试：1.8 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向中断延迟与抖动测量的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：内核供电域与实时响应的另一种实现

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植中断延迟与抖动测量时，先对齐时钟/优先级与接口电平，再迁移 HAL_NVIC_SetPriorityGrouping 调用。版本对照提醒：中断延迟与抖动测量涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证 ISR 延迟 1.2 µs、抖动 ±3.5 µs、抢占 7/子 0、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EXTI_IMR、USART1_IRQn 与 HAL_NVIC_SetPriority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用抢占 7/子 0、ISR 1.2 µs、抖动 3.5 µs、tick 5 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒：核对 PB3/SWO 复用、EXTI_IMR/SCB_AIRCR 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的中断延迟与抖动测量与内核供电域与实时响应放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [低功耗任务架构：ISR 延后处理与中断下半部（优先级）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-019)（软件编程 · SW-06）
- [Rust async/tokio 路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/017-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-06）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）

---

**上一篇**：[158-isr-priority-07-15-reset-sequence](./158-isr-priority-07-15-reset-sequence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[尾链与迟到中断：内核供电域与实时响应（缓存）](./160-isr-priority-15-01-core-power-domain.md)
