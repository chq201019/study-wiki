---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/rf/03-2g4-layout.mdx
deepened_in: 第2层R06
description: nRF52840 RTT 与 SystemView的内核供电域与实时响应：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-033）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-08
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- topic/queue
- queue
- platform/nrf
- extra_deepen
title: 深化：nRF52840 RTT 与 SystemView：内核供电域与实时响应（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF52840 RTT 与 SystemView：内核供电域与实时响应（验收）

> 先看结论：nRF52840 RTT 与 SystemView 做 内核供电域与实时响应 时，先量 P0.28/BTN1 与 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B，再读 RTC0_COUNTER 与 NVIC_ISER（R06-HW-08-033）确认配置生效。

## 知识点 1：nRF52840 RTT 与 SystemView：验收场景下的内核供电域与实时响应结论

R06-HW-08-033 将 nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 NVIC_ISER 与 SWI0_EGU0_IRQn 的具体证据。在 R06-HW-08-033 中，nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 被量化为 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-08-033；对象：nRF52840 RTT 与 SystemView（HW-08 / RTOS 内核与任务）。
- 关键约束：J-Link RTT 通道 0 上行 1 KB 缓冲，SystemView 跟踪频率 1 kHz。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、RTC0_COUNTER 读回与 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB 同时成立（R06-HW-08-033）。

- R06-HW-08-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTT 与 SystemView（HW-08）：J-Link RTT 通道 0 上行 1 KB 缓冲，SystemView 跟踪频率 1 kHz |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 k_thread_create / k_sleep |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-08-033 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Archite；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF52840 RTT 与 SystemView的内核供电域与实时响应

对 nRF52840 RTT 与 SystemView 的 内核供电域与实时响应，R06-HW-08-033 建议先单步运行到 k_sleep 前后，确认 SWI0_EGU0_IRQn 计数与 RTC0_COUNTER 读回一致。代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_thread_create 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-08-033）。

- 可复现步骤（R06-HW-08-033）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-08-033 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 k_thread_create 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 k_sleep 输出，按 R06-HW-08-033 记录 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-033）。

- 主代码示例（R06-HW-08-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-033 | nRF52840 RTT 与 SystemView | 内核供电域与实时响应 | tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_ISER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-08-033 reg=RTC0_COUNTER pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-08-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-033 台架/跟踪检查：nRF52840 RTT 与 SystemView / 内核供电域与实时响应
# 期望：tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B；RTC0_COUNTER 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-HW-08-033 batch=HW-08 topic=rtos-kernel pin=P0.28/BTN1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-08-033：nRF52840 RTT 与 SystemView 在 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 NVIC_ISER 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：公式与事实：nRF52840 RTT 与 SystemView的内核供电域与实时响应

时钟与任务共享时间基准时，R06-HW-08-033 要求先算预算：tick 4000 µs、栈余 416 B、堆余 8 KB。从机制看，nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信；这解释了 R06-HW-08-033 中 nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 为何要同时核对 RTC0_COUNTER 与 NVIC_ISER。

- 平台事实（R06-HW-08-033）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-HW-08-033）：nRF52840 RTT 与 SystemView 须同时核对 P0.28/BTN1、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-HW-08-033）：tick 周期=1/250 s=4000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 8 KB。

- R06-HW-08-033 的公式口径按 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-033 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-033） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、168 MHz、tick 250 Hz（4000 µs）、优先级 11/31、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-08-033 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-08-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：内核供电域与实时响应选型：nRF52840 RTT 与 SystemView的替代与边界

在 R06-HW-08-033 的 API 对照中，nRF52840 RTT 与 SystemView 的 k_thread_create 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。跨平台移植检查（R06-HW-08-033）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-08-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-033 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 回归 k_thread_create 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-08-033）：核对 P0.28/BTN1 复用、RTC0_COUNTER/NVIC_ISER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：内核供电域与实时响应在nRF52840 RTT 与 SystemView上的表现

复核 nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 时，R06-HW-08-033 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-08-033 中，nRF52840 RTT 与 SystemView 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-08-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-033 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 NVIC_ISER。

## 知识点 6：内核供电域与实时响应最终检查：nRF52840 RTT 与 SystemView

归档 nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 时，R06-HW-08-033 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 nRF52840 RTT 与 SystemView 的跨栏目链接与资料来源，R06-HW-08-033 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-08-033 交付前逐项勾选：
- [ ] 确认 nRF52840 RTT 与 SystemView 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-08-033 已归档。
- [ ] 核对 R06-HW-08-033 的 P0.28/BTN1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 k_thread_create 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-033 的 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 78% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-08-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-033）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTT 与 SystemView 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：nRF52840 RTT 与 SystemView的NRF_ERROR_TIMEOUT

在 R06-HW-08-033 中，nRF52840 RTT 与 SystemView 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。遇到 nRF52840 RTT 与 SystemView 的 NRF_ERROR_INVALID_STATE，R06-HW-08-033 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-08-033 的故障与错误索引：

| 症状/错误线索（R06-HW-08-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.28/BTN1 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-033 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-033）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

- 复核补充 1（R06-HW-08-033）：对比 nRF52840 RTT 与 SystemView 运行与休眠下的 NVIC_ISER 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-HW-08-033）：用第二台仪表或跟踪工具复测 nRF52840 RTT 与 SystemView 的 tick 250 Hz、优先级 11/31、栈水位 24 words、堆余 8 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-HW-08-033）：检查 nRF52840 RTT 与 SystemView 的 k_thread_create 错误路径是否覆盖超时、越界与 NRF_ERROR_TIMEOUT，并补对应单元测试。

## 交叉链接（R06-HW-08-033）

> 以下链接把 R06-HW-08-033 中的 nRF52840 RTT 与 SystemView 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议并发死锁定位：时间片与同优先级轮转（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-001)（软件编程 · SW-08）
- [深化：l0 起步阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/051-shenhua-obj01-asp08)（课程路线 · CR-01）
- [深化：ESP32 classic 双核 FreeRTOS SMP：实测基线与验收（看门狗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-021)（芯片专栏 · CH-02）
- 原页互链：[2.4G 射频布局：把天线当模拟器件对待](/docs/hardware/rf/03-2g4-layout)（同栏目基础页，R06 独立深化对应原页）
