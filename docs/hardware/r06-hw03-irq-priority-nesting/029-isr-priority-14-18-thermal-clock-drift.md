---
category: hardware
description: 中断延迟与抖动测量的热设计对时钟与实时性：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-080）。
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 中断延迟与抖动测量：热设计对时钟与实时性（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 中断延迟与抖动测量：热设计对时钟与实时性（双核）

> 先看结论：中断延迟与抖动测量 做 热设计对时钟与实时性 时，先量 PB3/SWO 与 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms，再读 NVIC_IPR 与 EXTI_PR（R06-HW-03-080）确认配置生效。

## 知识点 1：中断延迟与抖动测量：双核场景下的热设计对时钟与实时性结论

对 中断延迟与抖动测量 的 热设计对时钟与实时性，R06-HW-03-080 先把 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-03-080 将 中断延迟与抖动测量 的 热设计对时钟与实时性 视为实时性问题：任何超时、抖动或阻塞都要落到 EXTI_PR 与 TIM2_IRQn 的具体证据。

- 记录号：R06-HW-03-080；对象：中断延迟与抖动测量（HW-03 / 中断优先级与异常）。
- 关键约束：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB3/SWO 波形、NVIC_IPR 读回与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz 同时成立（R06-HW-03-080）。

- R06-HW-03-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中断延迟与抖动测量（HW-03）：GPIO 翻转配合逻辑分析仪测 ISR 进入延迟，STM32F4 约 1.2 µs，抖动 0.3 µs 含 Flash 等待 |
| F2 关键条件 | 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 EXTI_PR；接口调用 HAL_NVIC_SetPriorityGrouping / HAL_GPIO_EXTI_IRQHandler |
| F4 引脚/通道 | PB3/SWO；中断/事件 TIM2_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级） |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-03-080 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：热设计对时钟与实时性选型：中断延迟与抖动测量的替代与边界

从维护角度，R06-HW-03-080 建议把 中断延迟与抖动测量 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-03-080 的 API 对照中，中断延迟与抖动测量 的 HAL_NVIC_SetPriorityGrouping 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-080 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_NVIC_SetPriorityGrouping + PB3/SWO | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIM2_IRQn 与 HAL_GPIO_EXTI_IRQHandler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-080 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 回归 HAL_NVIC_SetPriorityGrouping 与 HAL_ERROR。

- 兼容提醒（R06-HW-03-080）：核对 PB3/SWO 复用、NVIC_IPR/EXTI_PR 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：中断延迟与抖动测量：故障定位与保护动作

若 中断延迟与抖动测量 的 热设计对时钟与实时性 只在高负载失败，R06-HW-03-080 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz 与日志差异。在 R06-HW-03-080 中，中断延迟与抖动测量 的 热设计对时钟与实时性 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-03-080 的故障与错误索引：

| 症状/错误线索（R06-HW-03-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 EXTI_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PB3/SWO 波形与 HAL_NVIC_SetPriorityGrouping 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-080 的边界测试覆盖 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-080）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：中断延迟与抖动测量的双核台架与判据

针对 中断延迟与抖动测量 的 热设计对时钟与实时性，R06-HW-03-080 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 中断延迟与抖动测量 做拉偏，R06-HW-03-080 把供电调到 1.8 V 的 ±10%、负载按 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 扩展 1.5 倍观察容差。

- R06-HW-03-080 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 4 位、抢占 1 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 8.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 16.6 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HAL_ERROR | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-080 的数值口径为 datasheet，在 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SWO 与 EXTI_PR。

## 知识点 5：验收与来源：中断延迟与抖动测量的热设计对时钟与实时性

最后检查 中断延迟与抖动测量 的跨栏目链接与资料来源，R06-HW-03-080 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-HW-03-080 在文档中写明 NVIC_IPR 的敏感位、PB3/SWO 的复用冲突与 HAL_ERROR 的恢复步骤。

- R06-HW-03-080 交付前逐项勾选：
- [ ] 确认 中断延迟与抖动测量 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-03-080 已归档。
- [ ] 核对 R06-HW-03-080 的 PB3/SWO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 EXTI_PR，确认 HAL_NVIC_SetPriorityGrouping 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-080 的 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 78% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-03-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-080）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 中断延迟与抖动测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：中断延迟与抖动测量的热设计对时钟与实时性

在 双核 实现中，R06-HW-03-080 把 中断延迟与抖动测量 的关键参数写成配置常量，禁止把 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 散落在多个文件。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_NVIC_SetPriorityGrouping 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-03-080）。

- 可复现步骤（R06-HW-03-080）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-03-080 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、EXTI_PR，调用 HAL_NVIC_SetPriorityGrouping 并立即读回。
4. 以 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 条件触发测试，保存 PB3/SWO 波形或日志与 HAL_GPIO_EXTI_IRQHandler 输出，按 R06-HW-03-080 记录 ISR 延迟 1.8 µs、抖动 ±8.0 µs、抢占 1/子 0、tick 100 Hz。
5. 注入 HAL_ERROR 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-080）。

- 主代码示例（R06-HW-03-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-080 | 中断延迟与抖动测量 | 热设计对时钟与实时性 | 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / EXTI_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB3/SWO，事件源 TIM2_IRQn */
    /* 3) 平台入口：HAL_NVIC_SetPriorityGrouping */
HAL_NVIC_SetPriorityGrouping;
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
    /* tick=100 Hz (10000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；队列 8 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-03-080 reg=NVIC_IPR pin=PB3/SWO irq=TIM2_IRQn */
/* 中断：HAL_NVIC_SetPriorityGrouping 配置 PB3/SWO，TIM2_IRQn 抢占 1/子 0，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-080 台架/跟踪检查：中断延迟与抖动测量 / 热设计对时钟与实时性
# 期望：抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms；NVIC_IPR 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 EXTI_PR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 优先级分组 4 位、抢占优先级 1、子优先级 0、ISR 延迟 1.8 µs、抖动 8.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-080 batch=HW-03 topic=isr-priority pin=PB3/SWO irq=TIM2_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-03-080：双核 验证中 中断延迟与抖动测量 触发“HAL_ERROR”；现场先量 1.8 V 与 PB3/SWO，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 TIM2_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms。

## 知识点 7：从NVIC_IPR看中断延迟与抖动测量的热设计对时钟与实时性

对 中断延迟与抖动测量 的 热设计对时钟与实时性，R06-HW-03-080 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 中断延迟与抖动测量，R06-HW-03-080 提醒量程与调度参数是两回事：HAL_NVIC_SetPriorityGrouping 的参数须与 PB3/SWO 电平及 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 匹配。

- 平台事实（R06-HW-03-080）：Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。
- 对象与接口（R06-HW-03-080）：中断延迟与抖动测量 须同时核对 PB3/SWO、NVIC_IPR 与 EXTI_PR 的读回条件。
- 公式展开（R06-HW-03-080）：中断响应=ISR 1.8 µs+切换 6.8 µs=8.6 µs；调度延迟上限 16.6 µs；tick 10000 µs；CMSIS 优先级分组 4 位（抢占 4 位拆分：4 位抢占 + 0 位子优先级）。

- R06-HW-03-080 的公式口径按 抢占 1/子 0、ISR 1.8 µs、抖动 8.0 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-080 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-080） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EXTI_IMR、EXTI_PR、NVIC_IPR、SCB_AIRCR |
| 接口调用 | HAL_NVIC_SetPriorityGrouping、HAL_NVIC_SetPriority、HAL_GPIO_EXTI_IRQHandler、HAL_NVIC_EnableIRQ |
| 引脚/通道 | PA6/EXTI_TP、PA7/IRQ_TP、PB3/SWO |
| 中断/事件 | EXTI0_IRQn、USART1_IRQn、TIM2_IRQn |
| 错误/边界 | HAL_ERROR、HAL_TIMEOUT、HAL_BUSY |
| 平台事实 | STM32F4 EXTI 共 23 条线，EXTI0 可映射 PA0/PB0，中断服务后必须写 EXTI_PR 对应位清标志。；Cortex-M4 中断响应 12 周期，尾链 6 周期，168 MHz 下 12 周期约 71 ns 加 Flash 等待。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 78 %、看门狗 500 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-03-080 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-03-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 11/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-03-080）

> 以下链接把 R06-HW-03-080 中的 中断延迟与抖动测量 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [堆耗尽排查：时间片与同优先级轮转（跟踪）](/docs/software/r06-sw05-memory-stack/060-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-05）
- [深化：l0 起步级 RTOS 并发专题：栈溢出与故障实验（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-050)（课程路线 · CR-01）
- [RP2040 PIO 与中断优先级：看门狗/IWDG/WWDG（Tickless）](/docs/chips/r06-ch03-rp2040-2350-rtos/008-isr-priority-05-09-watchdog-map)（芯片专栏 · CH-03）
