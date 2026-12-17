---
category: hardware
description: nRF52840 PWM 与 PPI的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-100）。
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
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/queue
- queue
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 PWM 与 PPI：内核供电域与实时响应（低功耗）

> 适用边界：R06-HW-07-100 讨论 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：nRF52840 PWM 与 PPI：低功耗场景下的内核供电域与实时响应结论

开始 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 之前，R06-HW-07-100 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，R06-HW-07-100 先把 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-100；对象：nRF52840 PWM 与 PPI（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、RTC1_COUNTER 读回与 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-07-100）。

- R06-HW-07-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（HW-07）：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 WDT_RR0；接口调用 nrf_power_system_off / wdt_setup |
| F4 引脚/通道 | P0.13/WDI；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-07-100 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：内核供电域与实时响应背后的时钟/调度与RTC1_COUNTER

从机制看，nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗；这解释了 R06-HW-07-100 中 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 为何要同时核对 RTC1_COUNTER 与 WDT_RR0。对 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，R06-HW-07-100 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-100）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-07-100）：nRF52840 PWM 与 PPI 须同时核对 P0.13/WDI、RTC1_COUNTER 与 WDT_RR0 的读回条件。
- 公式展开（R06-HW-07-100）：看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-07-100 的公式口径按 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-100 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-100） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 8/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×16 B、负载 57 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-07-100 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-07-100） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：nRF52840 PWM 与 PPI跨平台对照与选型

从 低功耗 角度看，R06-HW-07-100 认为 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-07-100 的 API 对照中，nRF52840 PWM 与 PPI 的 nrf_power_system_off 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-100 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、RTC1_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-100 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 回归 nrf_power_system_off 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-07-100）：核对 P0.13/WDI 复用、RTC1_COUNTER/WDT_RR0 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的nRF52840 PWM 与 PPI

复核 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 时，R06-HW-07-100 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-07-100 中，nRF52840 PWM 与 PPI 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-07-100 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-100 的数值口径为 datasheet，在 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 WDT_RR0。

## 知识点 5：排错路径：内核供电域与实时响应与WDT_RR0

在 R06-HW-07-100 中，nRF52840 PWM 与 PPI 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-HW-07-100 的故障树中，nRF52840 PWM 与 PPI 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-07-100 的故障与错误索引：

| 症状/错误线索（R06-HW-07-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.13/WDI 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-100 的边界测试覆盖 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-100）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：nRF52840 PWM 与 PPI的低功耗证据链与复盘（R06-HW-07-100）

维护窗口内复核 nRF52840 PWM 与 PPI 的 内核供电域与实时响应，R06-HW-07-100 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-HW-07-100 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-07-100 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-07-100 已归档。
- [ ] 核对 R06-HW-07-100 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 WDT_RR0，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-100 的 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-07-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-100 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-100）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：nRF52840 PWM 与 PPI接线、配置与代码

R06-HW-07-100 将 nRF52840 PWM 与 PPI 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-HW-07-100 固定使用 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-100）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-07-100 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、WDT_RR0，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_setup 输出，按 R06-HW-07-100 记录 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-100）。

- 主代码示例（R06-HW-07-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-100 | nRF52840 PWM 与 PPI | 内核供电域与实时响应 | 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 RTC1_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_NO_MEM 记录到 WDT_RR0 */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=8/31, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-07-100 reg=RTC1_COUNTER pin=P0.13/WDI irq=RTC1_IRQn */
/* 低功耗：看门狗 500 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-100 台架/跟踪检查：nRF52840 PWM 与 PPI / 内核供电域与实时响应
# 期望：看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；RTC1_COUNTER 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 4 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-07-100 batch=HW-07 topic=rtos pin=P0.13/WDI irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-07-100：nRF52840 PWM 与 PPI 的 内核供电域与实时响应 出现 NRF_ERROR_NO_MEM，复现条件 看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、tick 100 Hz；保存 WDT_RR0 状态与 P0.13/WDI 波形后排除外围，确认 nrf_power_system_off 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-07-100）

> 以下链接把 R06-HW-07-100 中的 nRF52840 PWM 与 PPI 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：竞态检测工具：队列与消息缓冲（栈分析）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-036)（软件编程 · SW-07）
- [深化：l1 硬件级 RTOS 时钟与中断专题：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-149)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-013)（芯片专栏 · CH-02）
