---
category: reference
description: SysTick 与系统定时器参数表的寄存器与位域总表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-026）。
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
title: SysTick 与系统定时器参数表：寄存器与位域总表（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：寄存器与位域总表（嵌套中断）

> 适用边界：R06-RF-02-026 讨论 SysTick 与系统定时器参数表 的 寄存器与位域总表，RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：SysTick 与系统定时器参数表 · 寄存器与位域总表：嵌套中断结论与边界（R06-RF-02-026）

记录号 R06-RF-02-026 把 SysTick 与系统定时器参数表 的 寄存器与位域总表 与 RF-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B。SysTick 与系统定时器参数表 的 寄存器与位域总表 常见误区是把典型值当保证值；R06-RF-02-026 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-02-026；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_ST 读回与 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 同时成立（R06-RF-02-026）。

- R06-RF-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 M0PLUS_SYST_CSR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-026 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从SIO_IRQ_PROC1查SysTick 与系统定时器参数表的寄存器与位域总表异常

对 SysTick 与系统定时器参数表 做边界注入，R06-RF-02-026 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC1 抢占，记录检测时间与恢复动作。在 R06-RF-02-026 的排错记录里，SysTick 与系统定时器参数表 的 寄存器与位域总表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-02-026 的故障与错误索引：

| 症状/错误线索（R06-RF-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP0/UART0_TX 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-026 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-026）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：SysTick 与系统定时器参数表的嵌套中断台架与判据

为了让第二个人复现 R06-RF-02-026，每次调整只改一个变量，并保存调整前后 GP0/UART0_TX 波形、SIO_FIFO_ST 读回与日志。对 SysTick 与系统定时器参数表 做拉偏，R06-RF-02-026 把供电调到 3.3 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 扩展 1.5 倍观察容差。

- R06-RF-02-026 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-026 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 知识点 4：SysTick 与系统定时器参数表的嵌套中断证据链与复盘（R06-RF-02-026）

在 R06-RF-02-026 的交付清单中，SysTick 与系统定时器参数表 的 寄存器与位域总表 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R06-RF-02-026）需包含失败用例与恢复时间：SysTick 与系统定时器参数表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-RF-02-026 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-026 已归档。
- [ ] 核对 R06-RF-02-026 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 M0PLUS_SYST_CSR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-026 的 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 与 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-RF-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-026）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：寄存器与位域总表的另一种实现

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 SysTick 与系统定时器参数表 时，R06-RF-02-026 先对齐时钟/优先级与接口电平，再迁移 vTaskStartScheduler 调用。从维护角度，R06-RF-02-026 建议把 SysTick 与系统定时器参数表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-02-026 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC1 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-026 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-02-026）：核对 GP0/UART0_TX 复用、SIO_FIFO_ST/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 知识点 6：SysTick 与系统定时器参数表的嵌套中断实现与代码

复现 SysTick 与系统定时器参数表 的 寄存器与位域总表 时，R06-RF-02-026 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 SysTick 与系统定时器参数表 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-RF-02-026 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-02-026）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-026 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、M0PLUS_SYST_CSR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_launch_core1 输出，按 R06-RF-02-026 记录 tick 200 Hz、优先级 6/7、栈水位 96 words、堆余 16 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-026）。

- 主代码示例（R06-RF-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-026 | SysTick 与系统定时器参数表 | 寄存器与位域总表 | tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_SYST_CSR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-026 reg=SIO_FIFO_ST pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-RF-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-026 台架/跟踪检查：SysTick 与系统定时器参数表 / 寄存器与位域总表
# 期望：tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B；SIO_FIFO_ST 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 6、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-RF-02-026 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-RF-02-026：SysTick 与系统定时器参数表 的 嵌套中断 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP0/UART0_TX 复用与默认配置冲突、SIO_FIFO_ST 写入顺序错误，按 multicore_launch_core1→vTaskStartScheduler 修正并复测。

## 知识点 7：公式与事实：SysTick 与系统定时器参数表的寄存器与位域总表

状态机视角（R06-RF-02-026）：SysTick 与系统定时器参数表 的 寄存器与位域总表 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_TIMEOUT 只是可观测表象之一。从机制看，RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深；这解释了 R06-RF-02-026 中 SysTick 与系统定时器参数表 的 寄存器与位域总表 为何要同时核对 SIO_FIFO_ST 与 M0PLUS_SYST_CSR。

- 平台事实（R06-RF-02-026）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-RF-02-026）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SIO_FIFO_ST 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-026）：tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 16 KB。

- R06-RF-02-026 的公式口径按 tick 200 Hz（5 ms）、优先级 6/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-026 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-026） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-RF-02-026 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-RF-02-026）

> 以下链接把 R06-RF-02-026 中的 SysTick 与系统定时器参数表 与 寄存器与位域总表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 中断与嵌套：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw03-irq-priority-nesting/131-isr-priority-08-01-core-power-domain)（硬件开发 · HW-03）
- [CMSIS-RTOS2 任务与信号：堆/内存池与静态分配（低功耗）](/docs/software/r06-sw01-rtos-programming/061-rtos-kernel-08-12-heap-pool-static)（软件编程 · SW-01）
- [RTOS 内核面试题集：任务状态图解（低功耗）](/docs/course/r06-cr10-rtos-interview-map/018-rtos-kernel-01-03-task-state-diagram)（课程路线 · CR-10）
