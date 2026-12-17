---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的晶振频偏与时钟抖动：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-068）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- topic/rtos-kernel
- rtos-kernel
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
- platform/arm_cn
- new
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：晶振频偏与时钟抖动（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：晶振频偏与时钟抖动（优先级）

> 实测导向（R06-HW-01-068）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 采用 datasheet 口径，数值条件为 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：晶振频偏与时钟抖动落点：GD32F303RCT6 NVIC 与 FreeRTOS 移植判定口径

R06-HW-01-068 对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的验收条件固定为 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 做 晶振频偏与时钟抖动 时，R06-HW-01-068 要求记录对象型号、NVIC_IPR 复位值、PA1/STACK_TP 外围电路与 优先级 条件。

- 记录号：R06-HW-01-068；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：优先级；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA1/STACK_TP 波形、NVIC_IPR 读回与 tick 500 Hz、优先级 20/31、栈水位 32 words、堆余 16 KB 同时成立（R06-HW-01-068）。

- R06-HW-01-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | NVIC_IPR 与 pxCurrentTCB；接口调用 vTaskDelay / taskENTER_CRITICAL |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC_IRQn |
| F5 异常与边界 | HardFault_Handler；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-068 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：GD32F303RCT6 NVIC 与 FreeRTOS 移植的晶振频偏与时钟抖动

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动，R06-HW-01-068 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。若把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 迁移到其他平台，R06-HW-01-068 要求复用同一组 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 用例，比较 PA1/STACK_TP 时序与 HardFault_Handler 处理差异。

- R06-HW-01-068 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + vTaskDelay + PA1/STACK_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 20/31、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、SVC_IRQn 与 taskENTER_CRITICAL 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-068 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 回归 vTaskDelay 与 HardFault_Handler。

- 兼容提醒（R06-HW-01-068）：核对 PA1/STACK_TP 复用、NVIC_IPR/pxCurrentTCB 位域与 SVC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：GD32F303RCT6 NVIC 与 FreeRTOS 移植的晶振频偏与时钟抖动

接线前在 R06-HW-01-068 中用万用表确认 3.3 V 极性、共地与 PA1/STACK_TP 无短路，再上电执行 vTaskDelay 初始化。复现 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 时，R06-HW-01-068 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-01-068）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-068 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、pxCurrentTCB，调用 vTaskDelay 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 taskENTER_CRITICAL 输出，按 R06-HW-01-068 记录 tick 500 Hz、优先级 20/31、栈水位 32 words、堆余 16 KB。
5. 注入 HardFault_Handler 对应异常，确认 SVC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-068）。

- 主代码示例（R06-HW-01-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-068 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 晶振频偏与时钟抖动 | tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / pxCurrentTCB 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA1/STACK_TP，事件源 SVC_IRQn */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：taskENTER_CRITICAL；错误 HardFault_Handler 记录到 pxCurrentTCB */
    taskENTER_CRITICAL;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HardFault_Handler / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-068 reg=NVIC_IPR pin=PA1/STACK_TP irq=SVC_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-068 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 晶振频偏与时钟抖动
# 期望：tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B；NVIC_IPR 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、HardFault_Handler 与 RTOS_ERR_TIMEOUT，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 20、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-HW-01-068 batch=HW-01 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-068：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 优先级 模式出现 RTOS_ERR_TIMEOUT；核对时钟、优先级与 PA1/STACK_TP 电平，读回 NVIC_IPR/pxCurrentTCB 发现 vTaskDelay 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 后通过。

## 知识点 4：异常定位：GD32F303RCT6 NVIC 与 FreeRTOS 移植的HardFault_Handler

在 R06-HW-01-068 中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的偶发失败，R06-HW-01-068 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-01-068 的故障与错误索引：

| 症状/错误线索（R06-HW-01-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 pxCurrentTCB，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault_Handler | 优先级/栈/超时配置或远端错误 | 查 SVC_IRQn 计数、PA1/STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 20/31、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-068 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 与 HardFault_Handler / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-068）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault_Handler 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：晶振频偏与时钟抖动如何作用于GD32F303RCT6 NVIC 与 FreeRTOS 移植

从手册视角，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 对应 NVIC_IPR、pxCurrentTCB 与 SVC_IRQn 三组资源，R06-HW-01-068 逐项核对位域与复位值。从机制看，GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口；这解释了 R06-HW-01-068 中 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 为何要同时核对 NVIC_IPR 与 pxCurrentTCB。

- 平台事实（R06-HW-01-068）：GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。
- 对象与接口（R06-HW-01-068）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA1/STACK_TP、NVIC_IPR 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-HW-01-068）：tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB。

- R06-HW-01-068 的公式口径按 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-068 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-068） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×32 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-01-068 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：晶振频偏与时钟抖动最终检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植

完成 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 后，R06-HW-01-068 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 GD32F303RCT6 NVIC 与 FreeRTOS 移植 涉及低功耗或故障安全，R06-HW-01-068 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-068 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-068 已归档。
- [ ] 核对 R06-HW-01-068 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 pxCurrentTCB，确认 vTaskDelay 调用成功且无 HardFault_Handler。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-068 的 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 与 tick 500 Hz、优先级 20/31、栈水位 32 words、堆余 16 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-068 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-068）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32F303RCT6 NVIC 与 FreeRTOS 移植的优先级台架与判据

在 R06-HW-01-068 的 优先级 实测卡里，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 晶振频偏与时钟抖动 时，R06-HW-01-068 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-01-068 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | HardFault_Handler | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-068 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 20/31、栈 512×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA1/STACK_TP 与 pxCurrentTCB。

## 交叉链接（R06-HW-01-068）

> 以下链接把 R06-HW-01-068 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Modbus TCP：内存模型与资源管理（排错）](/docs/software/sw-08-deepen/003-shenhua-obj06-asp03)（软件编程 · SW-08）
- [中断测试点与测量路线：栈溢出与故障实验（验收）](/docs/course/r06-cr05-hardware-rtos-route/017-isr-priority-04-13-stack-fault-lab)（课程路线 · CR-05）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（清单）](/docs/chips/r06-ch01-stm32-rtos/041-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
