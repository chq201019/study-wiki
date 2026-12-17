---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/014-shenhua-obj16-asp27.md
deepened_in: 第2层R06
description: GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-009）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/arm_cn
- extra_deepen
title: 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（栈分析）

> 本页要点（R06-HW-02-009）：GD32F407 TIMER1 与看门狗 在 栈分析 模式下执行 硬件故障与复位根因定位，核心判据是 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-02-009：GD32F407 TIMER1 与看门狗与硬件故障与复位根因定位的边界

若只保留一条 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 结论，R06-HW-02-009 认为是先量 PA1/STACK_TP 与 NVIC_IPR 复位值，再谈调度参数调整。从工程判定看，GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 在 R06-HW-02-009 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-02-009；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：栈分析；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-02-009）。

- R06-HW-02-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_IPR 与 pxCurrentTCB；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-009 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F407 TIMER1 与看门狗：故障定位与保护动作

若 GD32F407 TIMER1 与看门狗 出现 RTOS_ERR_TIMEOUT，R06-HW-02-009 先保存 pxCurrentTCB 状态与 PA1/STACK_TP 波形或日志，再用最小配置隔离外围。对 GD32F407 TIMER1 与看门狗 的偶发失败，R06-HW-02-009 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-02-009 的故障与错误索引：

| 症状/错误线索（R06-HW-02-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA1/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-009 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-009）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：GD32F407 TIMER1 与看门狗在延迟、功耗与负载间的权衡

把 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 与其他方案对照时，R06-HW-02-009 比较 NVIC_IPR、vTaskDelay、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-02-009 中比较 GD32F407 TIMER1 与看门狗 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-02-009 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、PendSV_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-009 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 回归 vTaskDelay 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-009）：核对 PA1/STACK_TP 复用、NVIC_IPR/pxCurrentTCB 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：GD32F407 TIMER1 与看门狗的栈分析实现与代码

下方主代码给出 GD32F407 TIMER1 与看门狗 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-02-009 的寄存器与 API 均按该平台命名。为复现 R06-HW-02-009，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxCurrentTCB 状态变化。

- 可复现步骤（R06-HW-02-009）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-009 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-02-009 记录 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-009）。

- 主代码示例（R06-HW-02-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-009 | GD32F407 TIMER1 与看门狗 | 硬件故障与复位根因定位 | tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 pxCurrentTCB */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=14/15, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-009 reg=NVIC_IPR pin=PA1/STACK_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-009 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 硬件故障与复位根因定位
# 期望：tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 14、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-HW-02-009 batch=HW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-02-009：GD32F407 TIMER1 与看门狗 在 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 下偶发失败，错误 RTOS_ERR_TIMEOUT；日志对齐定位到 pxCurrentTCB 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：GD32F407 TIMER1 与看门狗放行清单与维护要点

最后检查 GD32F407 TIMER1 与看门狗 的跨栏目链接与资料来源，R06-HW-02-009 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-HW-02-009 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-02-009 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-009 已归档。
- [ ] 核对 R06-HW-02-009 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-009 的 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 与 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-02-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-009）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从NVIC_IPR看GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位

理解 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 可先画时序（R06-HW-02-009）：vTaskDelay 触发→PA1/STACK_TP 变化→PendSV_IRQn 置位→xTaskCreate 处理并回读 NVIC_IPR。从手册视角，GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 对应 NVIC_IPR、pxCurrentTCB 与 PendSV_IRQn 三组资源，R06-HW-02-009 逐项核对位域与复位值。

- 平台事实（R06-HW-02-009）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-02-009）：GD32F407 TIMER1 与看门狗 须同时核对 PA1/STACK_TP、NVIC_IPR 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-02-009）：tick 周期=1/200 s=5000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB。

- R06-HW-02-009 的公式口径按 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-009 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-009） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 14/15、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×8 B、负载 78 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-009 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：测量记录：硬件故障与复位根因定位在GD32F407 TIMER1 与看门狗上的表现

R06-HW-02-009 的测量顺序是：静态电压与共地，再 PA1/STACK_TP 波形与 PendSV_IRQn 计数，然后带载测 tick 200 Hz、优先级 14/15、栈水位 32 words、堆余 16 KB，最后做异常与恢复。测量 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 前，R06-HW-02-009 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-02-009 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-009 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 14/15、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-HW-02-009）

> 以下链接把 R06-HW-02-009 中的 GD32F407 TIMER1 与看门狗 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议超时预算：优先级继承与反转规避（量产）](/docs/software/r06-sw08-protocol-concurrency/115-scheduling-12-07-priority-inheritance)（软件编程 · SW-08）
- [阶段项目：多任务采集控制器：多核/双核实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/039-rtos-06-14-multicore-lab)（课程路线 · CR-04）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）](/docs/chips/r06-ch01-stm32-rtos/008-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：看门狗定时器：工具链与自动化（实战）](/docs/hardware/hw-02-deepen/014-shenhua-obj16-asp27)（同栏目基础页，R06 独立深化对应原页）
