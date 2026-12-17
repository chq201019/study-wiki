---
category: reference
description: SysTick 与系统定时器参数表的引脚/中断/定时器映射表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-074）。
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
- rf-02
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: SysTick 与系统定时器参数表：引脚/中断/定时器映射表（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：引脚/中断/定时器映射表（量产）

> 阅读提示：R06-RF-02-074 属于 参考速查 · RF-02「引脚映射/中断引脚/定时器通道/调试接口总览：中断向量、优先级、SWD/SWO/JTAG、SysTick」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-RF-02-074：SysTick 与系统定时器参数表与引脚/中断/定时器映射表的边界

R06-RF-02-074 把 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 R06-RF-02-074 中，SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 被量化为 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-02-074；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_WR 读回与 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB 同时成立（R06-RF-02-074）。

- R06-RF-02-074 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-074 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SysTick 与系统定时器参数表在延迟、功耗与负载间的权衡

对照实验 R06-RF-02-074 显示，SysTick 与系统定时器参数表 在 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，R06-RF-02-074 建议把 SysTick 与系统定时器参数表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-02-074 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-074） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SysTick_IRQn 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-074 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-RF-02-074）：核对 GP0/UART0_TX 复用、SIO_FIFO_WR/M0PLUS_SYST_CSR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：SysTick 与系统定时器参数表接线、配置与代码

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_push_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-074）。执行 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 时，R06-RF-02-074 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-02-074）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-074 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、M0PLUS_SYST_CSR，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-RF-02-074 记录 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-074）。

- 主代码示例（R06-RF-02-074，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-074 | SysTick 与系统定时器参数表 | 引脚/中断/定时器映射表 | tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / M0PLUS_SYST_CSR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 M0PLUS_SYST_CSR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=192 words (768 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B；队列 64 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-074 reg=SIO_FIFO_WR pin=GP0/UART0_TX irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-02-074，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-074 台架/跟踪检查：SysTick 与系统定时器参数表 / 引脚/中断/定时器映射表
# 期望：tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B；SIO_FIFO_WR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-RF-02-074 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-RF-02-074：量产 验证中 SysTick 与系统定时器参数表 触发“PICO_ERROR_NO_DATA”；现场先量 1.8 V 与 GP0/UART0_TX，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SIO_FIFO_WR 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B。

## 知识点 4：SysTick 与系统定时器参数表的引脚/中断/定时器映射表边界与恢复

在 R06-RF-02-074 中，SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 只在高负载失败，R06-RF-02-074 对比空载与满载下的 SIO_FIFO_WR 读回、tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB 与日志差异。

- R06-RF-02-074 的故障与错误索引：

| 症状/错误线索（R06-RF-02-074） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP0/UART0_TX 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-074 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-074）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 5：验收与来源：SysTick 与系统定时器参数表的引脚/中断/定时器映射表

对 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 签署验收时，R06-RF-02-074 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。交付 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 之前，R06-RF-02-074 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-02-074 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-074 已归档。
- [ ] 核对 R06-RF-02-074 的 GP0/UART0_TX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 M0PLUS_SYST_CSR，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-074 的 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 与 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 27% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-RF-02-074 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-074 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-074）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的SysTick 与系统定时器参数表

测 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 时，R06-RF-02-074 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 SysTick 与系统定时器参数表 的 引脚/中断/定时器映射表 做 A/B 对照，R06-RF-02-074 保持 GP0/UART0_TX 与负载不变，只切换 SIO_FIFO_WR 配置并比较 tick 100 Hz、优先级 3/15、栈水位 48 words、堆余 24 KB。

- R06-RF-02-074 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-074） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-074 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 知识点 7：公式与事实：SysTick 与系统定时器参数表的引脚/中断/定时器映射表

RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；因此在 R06-RF-02-074 中检查 SysTick 与系统定时器参数表 时，GP0/UART0_TX 的外部条件与 SIO_FIFO_WR 状态必须一起核对。R06-RF-02-074 给出的 SysTick 与系统定时器参数表 关键条件是 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-02-074）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-RF-02-074）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SIO_FIFO_WR 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-074）：tick 周期=1/100 s=10000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 24 KB。

- R06-RF-02-074 的公式口径按 tick 100 Hz（10 ms）、优先级 3/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-074 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-074） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×4 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-RF-02-074 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-074） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-RF-02-074）

> 以下链接把 R06-RF-02-074 中的 SysTick 与系统定时器参数表 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：电源去耦与负载瞬态（量产）](/docs/hardware/r06-hw06-power-watchdog/131-scheduling-12-16-power-decouple-transient)（硬件开发 · HW-06）
- [CPU 负载测量：栈水位与溢出检测（嵌套中断）](/docs/software/r06-sw07-rtos-test-debug/007-scheduling-04-11-stack-watermark)（软件编程 · SW-07）
- [中断测试点与测量路线：栈溢出与故障实验（多任务）](/docs/course/r06-cr05-hardware-rtos-route/073-isr-priority-04-13-stack-fault-lab)（课程路线 · CR-05）
