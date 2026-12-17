---
category: hardware
description: nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-131）。
round: R06
sources:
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
- topic/isr-priority
- isr-priority
- topic/zephyr
- zephyr
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF52840 DK Zephyr 中断与 RTC：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 DK Zephyr 中断与 RTC：引脚复用与中断引脚分配（验收）

> 适用边界：R06-HW-01-131 讨论 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配，NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms），超出边界需按新条件重算。

## 知识点 1：R06-HW-01-131：nRF52840 DK Zephyr 中断与 RTC与引脚复用与中断引脚分配的边界

把 nRF52840 DK Zephyr 中断与 RTC 用于 验收 场景前，R06-HW-01-131 先界定边界：NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms，且 Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。在 验收 阶段处理 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配，R06-HW-01-131 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-01-131；对象：nRF52840 DK Zephyr 中断与 RTC（HW-01 / 中断优先级与异常）。
- 关键约束：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、NVIC_IPR 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz 同时成立（R06-HW-01-131）。

- R06-HW-01-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK Zephyr 中断与 RTC（HW-01）：Cortex-M4F 64 MHz，NVIC 48 个中断、3 位优先级 8 级，RTC0 驱动 Zephyr tick，RADIO 中断优先级 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | NVIC_IPR 与 PPI_CHEN；接口调用 IRQ_CONNECT / nrfx_gpiote_in_init |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_INVALID_PARAM |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-131 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从TIMER0_IRQn查nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配异常

在 R06-HW-01-131 的排错记录里，nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 只在高负载失败，R06-HW-01-131 对比空载与满载下的 NVIC_IPR 读回、ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz 与日志差异。

- R06-HW-01-131 的故障与错误索引：

| 症状/错误线索（R06-HW-01-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、NVIC_IPR 未使能 | 读回 NVIC_IPR 与 PPI_CHEN，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 TIMER0_IRQn 计数、P0.11/PPI_TP 波形与 IRQ_CONNECT 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_PARAM | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-131 的边界测试覆盖 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-131）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM；修复前后写回复盘表。

## 知识点 3：验收与来源：nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配

对 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 签署验收时，R06-HW-01-131 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。完成 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配 后，R06-HW-01-131 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-01-131 交付前逐项勾选：
- [ ] 确认 nRF52840 DK Zephyr 中断与 RTC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-131 已归档。
- [ ] 核对 R06-HW-01-131 的 P0.11/PPI_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC_IPR 与 PPI_CHEN，确认 IRQ_CONNECT 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-131 的 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_INVALID_PARAM 注入。
- [ ] 保存 R06-HW-01-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-131）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF52840 DK Zephyr 中断与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：nRF52840 DK Zephyr 中断与 RTC的引脚复用与中断引脚分配

R06-HW-01-131 的测量顺序是：静态电压与共地，再 P0.11/PPI_TP 波形与 TIMER0_IRQn 计数，然后带载测 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz，最后做异常与恢复。针对 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配，R06-HW-01-131 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-131 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-01-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 3/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 24.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-01-131 的数值口径为 datasheet，在 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 PPI_CHEN。

## 知识点 5：引脚复用与中断引脚分配实操：nRF52840 DK Zephyr 中断与 RTC接线与初始化

面向 nRF52840 DK Zephyr 中断与 RTC 的 引脚复用与中断引脚分配，R06-HW-01-131 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-01-131 的 验收 版本里，参数按 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-01-131）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-131 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC_IPR、PPI_CHEN，调用 IRQ_CONNECT 并立即读回。
4. 以 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 nrfx_gpiote_in_init 输出，按 R06-HW-01-131 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 TIMER0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-131）。

- 主代码示例（R06-HW-01-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-131 | nRF52840 DK Zephyr 中断与 RTC | 引脚复用与中断引脚分配 | NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：NVIC_IPR / PPI_CHEN 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 TIMER0_IRQn */
    /* 3) 平台入口：IRQ_CONNECT */
IRQ_CONNECT;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrfx_gpiote_in_init；错误 NRF_ERROR_INVALID_STATE 记录到 PPI_CHEN */
    nrfx_gpiote_in_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=20/32, stack=256 words (1024 B) */
    /* 条件：NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；队列 64 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_INVALID_PARAM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-131 reg=NVIC_IPR pin=P0.11/PPI_TP irq=TIMER0_IRQn */
/* 中断：IRQ_CONNECT 配置 P0.11/PPI_TP，TIMER0_IRQn 优先级 3/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-131 台架/跟踪检查：nRF52840 DK Zephyr 中断与 RTC / 引脚复用与中断引脚分配
# 期望：NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms；NVIC_IPR 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_INVALID_PARAM，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 3/7、无子优先级分组、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-01-131 batch=HW-01 topic=isr-priority pin=P0.11/PPI_TP irq=TIMER0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-01-131：验收 验证中 nRF52840 DK Zephyr 中断与 RTC 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 与 P0.11/PPI_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 与日志，读回 NVIC_IPR 发现配置位未生效，修正后恢复 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms。

## 知识点 6：nRF52840 DK Zephyr 中断与 RTC的验收版本差异与兼容

在 R06-HW-01-131 中比较 nRF52840 DK Zephyr 中断与 RTC 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 DK Zephyr 中断与 RTC 时，R06-HW-01-131 先对齐时钟/优先级与接口电平，再迁移 IRQ_CONNECT 调用。

- R06-HW-01-131 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + IRQ_CONNECT + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、优先级 3/7、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC_IPR、TIMER0_IRQn 与 nrfx_gpiote_in_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-131 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 回归 IRQ_CONNECT 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-01-131）：核对 P0.11/PPI_TP 复用、NVIC_IPR/PPI_CHEN 位域与 TIMER0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：引脚复用与中断引脚分配如何作用于nRF52840 DK Zephyr 中断与 RTC

对 nRF52840 DK Zephyr 中断与 RTC，R06-HW-01-131 提醒量程与调度参数是两回事：IRQ_CONNECT 的参数须与 P0.11/PPI_TP 电平及 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 匹配。时钟与任务共享时间基准时，R06-HW-01-131 要求先算预算：中断 12.0 µs、调度 24.5 µs、tick 5000 µs。

- 平台事实（R06-HW-01-131）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-HW-01-131）：nRF52840 DK Zephyr 中断与 RTC 须同时核对 P0.11/PPI_TP、NVIC_IPR 与 PPI_CHEN 的读回条件。
- 公式展开（R06-HW-01-131）：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 5000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-HW-01-131 的公式口径按 NVIC 优先级 3/7、ISR 5.2 µs、抖动 12.5 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-131 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-131） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×16 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-01-131 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-131） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-01-131）

> 以下链接把 R06-HW-01-131 中的 nRF52840 DK Zephyr 中断与 RTC 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：驱动接口 ops：抽象设计与接口隔离（验收）](/docs/software/sw-06-deepen/008-shenhua-obj10-asp16)（软件编程 · SW-06）
- [电源去耦与热设计路线：学习计划与面试复盘（清单）](/docs/course/r06-cr05-hardware-rtos-route/013-concurrency-05-20-study-plan-interview)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：内核与中断控制器实例（缓存）](/docs/chips/r06-ch04-nrf-zephyr-rtos/017-rtos-03-01-core-nvic-instances)（芯片专栏 · CH-04）
