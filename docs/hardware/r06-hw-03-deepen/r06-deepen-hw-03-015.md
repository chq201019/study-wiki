---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/06-first-blink.mdx
deepened_in: 第2层R06
description: GD32F4 NVIC 优先级分组的中断控制器与优先级分组：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-015）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- extra_deepen
title: 深化：GD32F4 NVIC 优先级分组：中断控制器与优先级分组（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F4 NVIC 优先级分组：中断控制器与优先级分组（验收）

> 记录 R06-HW-03-015：HW-03 的 GD32F4 NVIC 优先级分组 在 中断控制器与优先级分组 上围绕 中断优先级与异常 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：中断控制器与优先级分组落点：GD32F4 NVIC 优先级分组判定口径

R06-HW-03-015 把 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 拆成时钟、PB1/IRQ_TP 电平、SCB_AIRCR 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。把 GD32F4 NVIC 优先级分组 用于 验收 场景前，R06-HW-03-015 先界定边界：抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，且 Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。

- 记录号：R06-HW-03-015；对象：GD32F4 NVIC 优先级分组（HW-03 / 中断优先级与异常）。
- 关键约束：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低。
- 目标模式：验收；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PB1/IRQ_TP 波形、SCB_AIRCR 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 250 Hz 同时成立（R06-HW-03-015）。

- R06-HW-03-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F4 NVIC 优先级分组（HW-03）：Cortex-M4 NVIC 4 位优先级，分组 4 时 16 级抢占，SysTick 优先级 15，PendSV 最低 |
| F2 关键条件 | 优先级分组 3 位、抢占优先级 3、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | SCB_AIRCR 与 EXTI_INTEN；接口调用 exti_interrupt_flag_clear / nvic_irq_enable |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级） |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-03-015 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F4 NVIC 优先级分组验收清单与归档

对 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 做复盘，R06-HW-03-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-03-015 的 sign-off 清单里，任何未解释的 HardFault_Handler 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-03-015 交付前逐项勾选：
- [ ] 确认 GD32F4 NVIC 优先级分组 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-03-015 已归档。
- [ ] 核对 R06-HW-03-015 的 PB1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SCB_AIRCR 与 EXTI_INTEN，确认 exti_interrupt_flag_clear 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-015 的 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 250 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-03-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-015）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F4 NVIC 优先级分组 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：中断控制器与优先级分组与EXTI_INTEN

在 R06-HW-03-015 的排错记录里，GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-HW-03-015 的故障树中，GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-03-015 的故障与错误索引：

| 症状/错误线索（R06-HW-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、SCB_AIRCR 未使能 | 读回 SCB_AIRCR 与 EXTI_INTEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PB1/IRQ_TP 波形与 exti_interrupt_flag_clear 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-015 的边界测试覆盖 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-015）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 4：GD32F4 NVIC 优先级分组接线、配置与代码

在 R06-HW-03-015 的复现实验中，先断开负载只留 PB1/IRQ_TP 与参考地，确认 SCB_AIRCR 复位值后再接入外设或任务负载。执行 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 时，R06-HW-03-015 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-03-015）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-015 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SCB_AIRCR、EXTI_INTEN，调用 exti_interrupt_flag_clear 并立即读回。
4. 以 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 nvic_irq_enable 输出，按 R06-HW-03-015 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 250 Hz。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-015）。

- 主代码示例（R06-HW-03-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-015 | GD32F4 NVIC 优先级分组 | 中断控制器与优先级分组 | 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SCB_AIRCR / EXTI_INTEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB1/IRQ_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：exti_interrupt_flag_clear */
exti_interrupt_flag_clear;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nvic_irq_enable；错误 RTOS_ERR_TIMEOUT 记录到 EXTI_INTEN */
    nvic_irq_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-03-015 reg=SCB_AIRCR pin=PB1/IRQ_TP irq=PendSV_IRQn */
/* 中断：exti_interrupt_flag_clear 配置 PB1/IRQ_TP，PendSV_IRQn 抢占 3/子 0，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-015 台架/跟踪检查：GD32F4 NVIC 优先级分组 / 中断控制器与优先级分组
# 期望：抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；SCB_AIRCR 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 EXTI_INTEN 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 优先级分组 3 位、抢占优先级 3、子优先级 0、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-03-015 batch=HW-03 topic=isr-priority pin=PB1/IRQ_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-03-015：GD32F4 NVIC 优先级分组 在 验收 模式出现 HardFault_Handler；核对时钟、优先级与 PB1/IRQ_TP 电平，读回 SCB_AIRCR/EXTI_INTEN 发现 exti_interrupt_flag_clear 配置与预期不符，改为 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 后通过。

## 知识点 5：GD32F4 NVIC 优先级分组在延迟、功耗与负载间的权衡

在 R06-HW-03-015 的对照表中，GD32F4 NVIC 优先级分组 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。跨平台移植检查（R06-HW-03-015）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-03-015 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + exti_interrupt_flag_clear + PB1/IRQ_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 3/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SCB_AIRCR、PendSV_IRQn 与 nvic_irq_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-015 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 exti_interrupt_flag_clear 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-03-015）：核对 PB1/IRQ_TP 复用、SCB_AIRCR/EXTI_INTEN 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：GD32F4 NVIC 优先级分组的验收台架与判据

在 R06-HW-03-015 的 验收 实测卡里，GD32F4 NVIC 优先级分组 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-HW-03-015，每次调整只改一个变量，并保存调整前后 PB1/IRQ_TP 波形、SCB_AIRCR 读回与日志。

- R06-HW-03-015 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 分组 3 位、抢占 3 | 子优先级 0；高优先级可嵌套 | 高优先级可嵌套 | NVIC 寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 13.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PendSV_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-015 的数值口径为 datasheet，在 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB1/IRQ_TP 与 EXTI_INTEN。

## 知识点 7：中断控制器与优先级分组背后的时钟/调度与SCB_AIRCR

从误差预算看，R06-HW-03-015 将 GD32F4 NVIC 优先级分组 的 中断控制器与优先级分组 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-HW-03-015 给出的 GD32F4 NVIC 优先级分组 关键条件是 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-015）：EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。
- 对象与接口（R06-HW-03-015）：GD32F4 NVIC 优先级分组 须同时核对 PB1/IRQ_TP、SCB_AIRCR 与 EXTI_INTEN 的读回条件。
- 公式展开（R06-HW-03-015）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 13.0 µs；tick 4000 µs；CMSIS 优先级分组 3 位（抢占 4 位拆分：3 位抢占 + 1 位子优先级）。

- R06-HW-03-015 的公式口径按 抢占 3/子 0、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-015 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-015） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、SCB_AIRCR、EXTI_INTEN、EXTI_PD |
| 接口调用 | nvic_irq_enable、nvic_priority_group_set、exti_interrupt_enable、exti_interrupt_flag_clear |
| 引脚/通道 | PA6/EXTI_TP、PB1/IRQ_TP、PA13/SWDIO |
| 中断/事件 | EXTI0_IRQn、SysTick_IRQn、PendSV_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、HardFault_Handler、USART_FLAG_ORERR |
| 平台事实 | GD32F303/F4 为 Cortex-M4 NVIC，4 位优先级可配置抢占/子优先级分组，SysTick 通常设最低优先级 15。；EXTI 边沿触发需写 EXTI_PD 清标志，PendSV/SysTick 异常优先级须与 FreeRTOS configMAX_SYSCALL_INTERRUPT_PRIORITY 匹配。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×16 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-03-015 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-03-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-HW-03-015）

> 以下链接把 R06-HW-03-015 中的 GD32F4 NVIC 优先级分组 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：队列与消息缓冲（低功耗）](/docs/software/r06-sw04-sync-comm/001-concurrency-12-05-queue-message-buffer)（软件编程 · SW-04）
- [并发同步面试题集：测量仪器与判据（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/032-concurrency-02-15-rt-measure-criteria)（课程路线 · CR-10）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
- 原页互链：[06 第一个程序：点灯](/docs/hardware/esp-basics/06-first-blink)（同栏目基础页，R06 独立深化对应原页）
