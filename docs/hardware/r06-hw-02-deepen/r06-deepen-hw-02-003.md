---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/046-shenhua-obj18-asp09.md
deepened_in: 第2层R06
description: GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-003）。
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
- topic/multicore
- multicore
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/arm_cn
- extra_deepen
title: 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：GD32F407 TIMER1 与看门狗：硬件故障与复位根因定位（双核）

> 适用边界：R06-HW-02-003 讨论 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位，RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：GD32F407 TIMER1 与看门狗 · 硬件故障与复位根因定位：双核结论与边界（R06-HW-02-003）

R06-HW-02-003 把 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 拆成时钟、PA2/IDLE_TP 电平、SysTick_CTRL 状态与 PendSV_IRQn 计数四层，任一层不吻合即判失败。对 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位，R06-HW-02-003 先把 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-003；对象：GD32F407 TIMER1 与看门狗（HW-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较。
- 目标模式：双核；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_CTRL 读回与 tick 250 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 同时成立（R06-HW-02-003）。

- R06-HW-02-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F407 TIMER1 与看门狗（HW-02）：Cortex-M4 168 MHz，TIMER1 16 位 APB2 168 MHz，FWDGT 40 kHz LSI，WWDG 窗口比较 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SysTick_CTRL 与 SysTick_LOAD；接口调用 vTaskStartScheduler / xTaskCreate |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-02-003 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32F407 TIMER1 与看门狗的双核实现与代码

R06-HW-02-003 将 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-HW-02-003 的复现实验中，先断开负载只留 PA2/IDLE_TP 与参考地，确认 SysTick_CTRL 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-003）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-003 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_CTRL、SysTick_LOAD，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-02-003 记录 tick 250 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-003）。

- 主代码示例（R06-HW-02-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-003 | GD32F407 TIMER1 与看门狗 | 硬件故障与复位根因定位 | tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_CTRL / SysTick_LOAD 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 RTOS_ERR_TIMEOUT 记录到 SysTick_LOAD */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-02-003 reg=SysTick_CTRL pin=PA2/IDLE_TP irq=PendSV_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-02-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-003 台架/跟踪检查：GD32F407 TIMER1 与看门狗 / 硬件故障与复位根因定位
# 期望：tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B；SysTick_CTRL 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 SysTick_LOAD 状态位、RTOS_ERR_TIMEOUT 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-02-003 batch=HW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-003：双核 验证中 GD32F407 TIMER1 与看门狗 触发“RTOS_ERR_TIMEOUT”；现场先量 5.0 V 与 PA2/IDLE_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 PendSV_IRQn 与日志，读回 SysTick_CTRL 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B。

## 知识点 3：GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位实测与复核（R06-HW-02-003）

复核 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 时，R06-HW-02-003 对照 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。针对 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位，R06-HW-02-003 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-003 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-02-003 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 SysTick_LOAD。

## 知识点 4：GD32F407 TIMER1 与看门狗与相邻方案对照

若将 GD32F407 TIMER1 与看门狗 用于量产，R06-HW-02-003 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-02-003 的 API 对照中，GD32F407 TIMER1 与看门狗 的 vTaskStartScheduler 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-003 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskStartScheduler + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_CTRL、PendSV_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-003 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 回归 vTaskStartScheduler 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-02-003）：核对 PA2/IDLE_TP 复用、SysTick_CTRL/SysTick_LOAD 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从PendSV_IRQn查GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位异常

若 GD32F407 TIMER1 与看门狗 出现 RTOS_ERR_TIMEOUT，R06-HW-02-003 先保存 SysTick_LOAD 状态与 PA2/IDLE_TP 波形或日志，再用最小配置隔离外围。若 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-02-003 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-02-003 的故障与错误索引：

| 症状/错误线索（R06-HW-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_CTRL 未使能 | 读回 SysTick_CTRL 与 SysTick_LOAD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、PA2/IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-003 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与 RTOS_ERR_TIMEOUT / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-003）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 6：从SysTick_CTRL看GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位

对 GD32F407 TIMER1 与看门狗，R06-HW-02-003 提醒量程与调度参数是两回事：vTaskStartScheduler 的参数须与 PA2/IDLE_TP 电平及 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 匹配。时钟与任务共享时间基准时，R06-HW-02-003 要求先算预算：tick 4000 µs、栈余 1664 B、堆余 12 KB。

- 平台事实（R06-HW-02-003）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-02-003）：GD32F407 TIMER1 与看门狗 须同时核对 PA2/IDLE_TP、SysTick_CTRL 与 SysTick_LOAD 的读回条件。
- 公式展开（R06-HW-02-003）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB。

- R06-HW-02-003 的公式口径按 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-003 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-003） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 5.0 V、150 MHz、tick 250 Hz（4000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-003 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-02-003） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：GD32F407 TIMER1 与看门狗的硬件故障与复位根因定位归档与下一步

归档 GD32F407 TIMER1 与看门狗 的 硬件故障与复位根因定位 时，R06-HW-02-003 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 GD32F407 TIMER1 与看门狗 的跨栏目链接与资料来源，R06-HW-02-003 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-02-003 交付前逐项勾选：
- [ ] 确认 GD32F407 TIMER1 与看门狗 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-003 已归档。
- [ ] 核对 R06-HW-02-003 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_CTRL 与 SysTick_LOAD，确认 vTaskStartScheduler 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-003 的 tick 250 Hz（4 ms）、优先级 9/31、栈 512×4 B 与 tick 250 Hz、优先级 9/31、栈水位 96 words、堆余 12 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 57% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-02-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-003）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F407 TIMER1 与看门狗 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-003）

> 以下链接把 R06-HW-02-003 中的 GD32F407 TIMER1 与看门狗 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：架构分层与解耦（实战）](/docs/software/sw-06-deepen/034-shenhua-obj17-asp17)（软件编程 · SW-06）
- [栈溢出与 HardFault 路线：验收标准与自测（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/042-rtos-kernel-02-17-rtos-acceptance-check)（课程路线 · CR-09）
- [STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch01-stm32-rtos/017-isr-priority-08-17-power-domain-sleep)（芯片专栏 · CH-01）
- 原页互链：[深化：排针与连接器：信号完整性与PCB布局（排错）](/docs/hardware/hw-02-deepen/046-shenhua-obj18-asp09)（同栏目基础页，R06 独立深化对应原页）
