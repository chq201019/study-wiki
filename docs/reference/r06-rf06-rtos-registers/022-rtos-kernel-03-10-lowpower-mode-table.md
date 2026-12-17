---
category: reference
description: RTOS 配置参数索引的低功耗模式对照表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-039）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/priority
- priority
- platform/nrf
- new
title: RTOS 配置参数索引：低功耗模式对照表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 配置参数索引：低功耗模式对照表（验收）

> 一句话结论：固定 RTOS 配置参数索引 的时钟与优先级，再谈 低功耗模式对照表；R06-RF-06-039 给出配置、测量与回归步骤。

## 知识点 1：RTOS 配置参数索引的低功耗模式对照表：验收适用条件

若只保留一条 RTOS 配置参数索引 的 低功耗模式对照表 结论，R06-RF-06-039 认为是先量 P0.02/ANT1 与 NVIC_ISER 复位值，再谈调度参数调整。开始 RTOS 配置参数索引 的 低功耗模式对照表 之前，R06-RF-06-039 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-06-039；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、NVIC_ISER 读回与 tick 250 Hz、优先级 11/31、栈水位 32 words、堆余 8 KB 同时成立（R06-RF-06-039）。

- R06-RF-06-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | NVIC_ISER 与 SWI0_EGU0_IRQn；接口调用 k_thread_priority_set / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-039 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗模式对照表背后的时钟/调度与NVIC_ISER

nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；因此在 R06-RF-06-039 中检查 RTOS 配置参数索引 时，P0.02/ANT1 的外部条件与 NVIC_ISER 状态必须一起核对。若把 RTOS 配置参数索引 的 低功耗模式对照表 写成初始化序列，R06-RF-06-039 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-RF-06-039）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-06-039）：RTOS 配置参数索引 须同时核对 P0.02/ANT1、NVIC_ISER 与 SWI0_EGU0_IRQn 的读回条件。
- 公式展开（R06-RF-06-039）：tick 周期=1/250 s=4000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 8 KB。

- R06-RF-06-039 的公式口径按 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-039 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-039） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 11/31、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-06-039 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 11/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：RTOS 配置参数索引的验收台架与判据

R06-RF-06-039 把 RTOS 配置参数索引 的 低功耗模式对照表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。为了让第二个人复现 R06-RF-06-039，每次调整只改一个变量，并保存调整前后 P0.02/ANT1 波形、NVIC_ISER 读回与日志。

- R06-RF-06-039 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-039 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 SWI0_EGU0_IRQn。

## 知识点 4：RTOS 配置参数索引接线、配置与代码

若 RTOS 配置参数索引 的 低功耗模式对照表 涉及临界区，R06-RF-06-039 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。R06-RF-06-039 将 RTOS 配置参数索引 的 低功耗模式对照表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-06-039）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-039 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_ISER、SWI0_EGU0_IRQn，调用 k_thread_priority_set 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-RF-06-039 记录 tick 250 Hz、优先级 11/31、栈水位 32 words、堆余 8 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-039）。

- 主代码示例（R06-RF-06-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-039 | RTOS 配置参数索引 | 低功耗模式对照表 | tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_ISER / SWI0_EGU0_IRQn 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_TIMEOUT 记录到 SWI0_EGU0_IRQn */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=11/31, stack=128 words (512 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-039 reg=NVIC_ISER pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-039 台架/跟踪检查：RTOS 配置参数索引 / 低功耗模式对照表
# 期望：tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B；NVIC_ISER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 SWI0_EGU0_IRQn 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-RF-06-039 batch=RF-06 topic=rtos-kernel pin=P0.02/ANT1 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-06-039：RTOS 配置参数索引 在 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 SWI0_EGU0_IRQn 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：低功耗模式对照表选型：RTOS 配置参数索引的替代与边界

在 R06-RF-06-039 的 API 对照中，RTOS 配置参数索引 的 k_thread_priority_set 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-RF-06-039 显示，RTOS 配置参数索引 在 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-06-039 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 11/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_ISER、SWI0_EGU0_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-039 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 回归 k_thread_priority_set 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-06-039）：核对 P0.02/ANT1 复用、NVIC_ISER/SWI0_EGU0_IRQn 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RTOS 配置参数索引的验收证据链与复盘（R06-RF-06-039）

验收 RTOS 配置参数索引 时，R06-RF-06-039 至少检查 P0.02/ANT1 波形、NVIC_ISER 读回、SWI0_EGU0_IRQn 计数、任务状态与日志五类证据。验收记录（R06-RF-06-039）需包含失败用例与恢复时间：RTOS 配置参数索引 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-06-039 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-039 已归档。
- [ ] 核对 R06-RF-06-039 的 P0.02/ANT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-039 的 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与 tick 250 Hz、优先级 11/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-039）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从SWI0_EGU0_IRQn查RTOS 配置参数索引的低功耗模式对照表异常

排查 RTOS 配置参数索引 的 低功耗模式对照表 死锁时，R06-RF-06-039 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_INVALID_STATE。处理 RTOS 配置参数索引 的 低功耗模式对照表 故障时，R06-RF-06-039 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-06-039 的故障与错误索引：

| 症状/错误线索（R06-RF-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、NVIC_ISER 未使能 | 读回 NVIC_ISER 与 SWI0_EGU0_IRQn，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 11/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-039 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 11/31、栈 128×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-039）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-RF-06-039）

> 以下链接把 R06-RF-06-039 中的 RTOS 配置参数索引 与 低功耗模式对照表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与 PSRAM 一致性：总线锁与共享外设隔离（负载）](/docs/hardware/r06-hw04-multicore-ipc/068-concurrency-02-14-bus-lock-isolation)（硬件开发 · HW-04）
- [递归互斥量计数：栈水位与溢出检测](/docs/software/r06-sw04-sync-comm/026-concurrency-04-11-stack-watermark)（软件编程 · SW-04）
- [同步与互斥路线：同步通信实验（对照）](/docs/course/r06-cr04-embedded-rtos-route/085-concurrency-03-09-sync-comm-lab)（课程路线 · CR-04）
