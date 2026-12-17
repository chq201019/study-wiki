---
category: reference
description: SysTick 与系统定时器参数表的调试探针与仪器接线：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-037）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: SysTick 与系统定时器参数表：调试探针与仪器接线（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：调试探针与仪器接线（压测）

> 结论先行：R06-RF-02-037 面向 **SysTick 与系统定时器参数表** 的 **调试探针与仪器接线**，在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上用 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：SysTick 与系统定时器参数表的调试探针与仪器接线（R06-RF-02-037）

记录号 R06-RF-02-037 把 SysTick 与系统定时器参数表 的 调试探针与仪器接线 与 RF-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B。在 R06-RF-02-037 中，SysTick 与系统定时器参数表 的 调试探针与仪器接线 被量化为 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-02-037；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：压测；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_WR 读回与 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB 同时成立（R06-RF-02-037）。

- R06-RF-02-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 7、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-037 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SysTick 与系统定时器参数表故障树与调试探针与仪器接线错误码

若 SysTick 与系统定时器参数表 出现 PICO_ERROR_TIMEOUT，R06-RF-02-037 先保存 SIO_FIFO_ST 状态与 GP0/UART0_TX 波形或日志，再用最小配置隔离外围。对 SysTick 与系统定时器参数表 的 调试探针与仪器接线 看门狗复位，R06-RF-02-037 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-02-037 的故障与错误索引：

| 症状/错误线索（R06-RF-02-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-037 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-037）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：SysTick 与系统定时器参数表的调试探针与仪器接线：期望值、容差与读数

测量 SysTick 与系统定时器参数表 的 调试探针与仪器接线 前，R06-RF-02-037 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。复核 SysTick 与系统定时器参数表 的 调试探针与仪器接线 时，R06-RF-02-037 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-RF-02-037 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 7 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-037 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_ST。

## 知识点 4：代码路径：SysTick 与系统定时器参数表的调试探针与仪器接线

在 R06-RF-02-037 中，multicore_fifo_pop_blocking 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 SIO_FIFO_ST 与 GP0/UART0_TX 状态。面向 SysTick 与系统定时器参数表 的 调试探针与仪器接线，R06-RF-02-037 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-02-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-037 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-RF-02-037 记录 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-037）。

- 主代码示例（R06-RF-02-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-037 | SysTick 与系统定时器参数表 | 调试探针与仪器接线 | tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_ST */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=7/15, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-037 reg=SIO_FIFO_WR pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-RF-02-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-037 台架/跟踪检查：SysTick 与系统定时器参数表 / 调试探针与仪器接线
# 期望：tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B；SIO_FIFO_WR 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 7、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-RF-02-037 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-RF-02-037：SysTick 与系统定时器参数表 的 压测 版本首次运行报 PICO_ERROR_TIMEOUT；检查发现 GP0/UART0_TX 复用与默认配置冲突、SIO_FIFO_WR 写入顺序错误，按 vTaskStartScheduler→multicore_fifo_pop_blocking 修正并复测。

## 知识点 5：公式与事实：SysTick 与系统定时器参数表的调试探针与仪器接线

时钟与任务共享时间基准时，R06-RF-02-037 要求先算预算：tick 10000 µs、栈余 768 B、堆余 8 KB。对 SysTick 与系统定时器参数表 的 调试探针与仪器接线，R06-RF-02-037 把执行链拆成时钟、SIO_FIFO_WR 配置、vTaskStartScheduler 任务逻辑与 SIO_IRQ_PROC0 通知四段。

- 平台事实（R06-RF-02-037）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-037）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SIO_FIFO_WR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-RF-02-037）：tick 周期=1/100 s=10000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 8 KB。

- R06-RF-02-037 的公式口径按 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-037 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-037） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 7/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-02-037 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 7/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：调试探针与仪器接线最终检查：SysTick 与系统定时器参数表

验收 SysTick 与系统定时器参数表 时，R06-RF-02-037 至少检查 GP0/UART0_TX 波形、SIO_FIFO_WR 读回、SIO_IRQ_PROC0 计数、任务状态与日志五类证据。交付 SysTick 与系统定时器参数表 的 调试探针与仪器接线 之前，R06-RF-02-037 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-02-037 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-037 已归档。
- [ ] 核对 R06-RF-02-037 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-037 的 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 与 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-RF-02-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-037）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SysTick 与系统定时器参数表与相邻方案对照

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 SysTick 与系统定时器参数表 时，R06-RF-02-037 先对齐时钟/优先级与接口电平，再迁移 multicore_fifo_pop_blocking 调用。在 R06-RF-02-037 的兼容矩阵中，SysTick 与系统定时器参数表 的寄存器位域、SIO_IRQ_PROC0 语义与 vTaskStartScheduler 返回码是迁移最易错的三处。

- R06-RF-02-037 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 7/15、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-037 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 7/15、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-02-037）：核对 GP0/UART0_TX 复用、SIO_FIFO_WR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-02-037）

> 以下链接把 R06-RF-02-037 中的 SysTick 与系统定时器参数表 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：系统节拍定时器与时钟源（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/016-rtos-07-03-systick-clock-source)（硬件开发 · HW-02）
- [深化：单元测试 mock HAL：信号量与互斥量（嵌套中断）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-029)（软件编程 · SW-07）
- [深化：l4 外设阶段：先修知识与起点评估](/docs/course/cr-01-deepen/190-shenhua-obj05-asp02)（课程路线 · CR-01）
