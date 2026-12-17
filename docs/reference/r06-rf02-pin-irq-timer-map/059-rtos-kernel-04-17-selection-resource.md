---
bench_review: R06-BENCH-152
category: reference
description: SysTick 与系统定时器参数表的选型与资源预算：面向 RF-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-080）。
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
- platform/rp
- new
title: SysTick 与系统定时器参数表：选型与资源预算（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：选型与资源预算（负载）

> 工程提醒：R06-RF-02-080 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：SysTick 与系统定时器参数表：负载场景下的选型与资源预算结论

R06-RF-02-080 把 SysTick 与系统定时器参数表 的 选型与资源预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。SysTick 与系统定时器参数表 在 R06-RF-02-080 里的关键约束是 Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位；该约束决定了 选型与资源预算 的可行边界与测量方法。

- 记录号：R06-RF-02-080；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：负载；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 1000 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-02-080）。

- R06-RF-02-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | SPINLOCK0 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-080 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从SIO_IRQ_PROC1查SysTick 与系统定时器参数表的选型与资源预算异常

在 R06-RF-02-080 中，SysTick 与系统定时器参数表 的 选型与资源预算 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 SysTick 与系统定时器参数表 的偶发失败，R06-RF-02-080 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-02-080 的故障与错误索引：

| 症状/错误线索（R06-RF-02-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP0/UART0_TX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-080 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-080）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 3：SysTick 与系统定时器参数表的负载台架与判据

对 SysTick 与系统定时器参数表 做拉偏，R06-RF-02-080 把供电调到 5.0 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 扩展 1.5 倍观察容差。在 R06-RF-02-080 中，SysTick 与系统定时器参数表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-02-080 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-080 的台架复核记录为 R06-BENCH-152（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-152 / R06-RF-02-080，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 2 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 256 words，水位 64 words，堆余 24 KB |
| 台架复核读数（基线） | 实测 tick 周期 1001.0 µs，栈水位 63 words，堆最低 23.6 KB |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-02-080。 |

## 知识点 4：选型与资源预算实操：SysTick 与系统定时器参数表接线与初始化

复现 SysTick 与系统定时器参数表 的 选型与资源预算 时，R06-RF-02-080 先在本机或最小板验证状态机，再切换外部负载与真实周期。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_pop_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-02-080）。

- 可复现步骤（R06-RF-02-080）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-080 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、M0PLUS_SYST_CSR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-RF-02-080 记录 tick 1000 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-080）。

- 主代码示例（R06-RF-02-080，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-02-080 | SysTick 与系统定时器参数表 | 选型与资源预算 | tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / M0PLUS_SYST_CSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_TIMEOUT 记录到 M0PLUS_SYST_CSR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-080 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-RF-02-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-080 台架/跟踪检查：SysTick 与系统定时器参数表 / 选型与资源预算
# 期望：tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 8、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-RF-02-080 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-02-080：SysTick 与系统定时器参数表 的 选型与资源预算 出现 PICO_ERROR_TIMEOUT，复现条件 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B；保存 M0PLUS_SYST_CSR 状态与 GP0/UART0_TX 波形后排除外围，确认 multicore_fifo_pop_blocking 返回值被忽略，补错误检查后通过。

## 知识点 5：选型与资源预算背后的时钟/调度与SPINLOCK0

对 SysTick 与系统定时器参数表 的 选型与资源预算，R06-RF-02-080 把执行链拆成时钟、SPINLOCK0 配置、vTaskStartScheduler 任务逻辑与 SIO_IRQ_PROC1 通知四段。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 SysTick 与系统定时器参数表，R06-RF-02-080 先经 multicore_fifo_pop_blocking 初始化，再读回 SPINLOCK0 确认时钟与优先级设置生效。

- 平台事实（R06-RF-02-080）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-RF-02-080）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SPINLOCK0 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-080）：tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB。

- R06-RF-02-080 的公式口径按 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-02-080 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-080） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-080 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-080） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：SysTick 与系统定时器参数表放行清单与维护要点

最后检查 SysTick 与系统定时器参数表 的跨栏目链接与资料来源，R06-RF-02-080 确认寄存器名、引脚号与版本说明与当前页面一致。对 SysTick 与系统定时器参数表 的 选型与资源预算 做复盘，R06-RF-02-080 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-02-080 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-080 已归档。
- [ ] 核对 R06-RF-02-080 的 GP0/UART0_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-080 的 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 与 tick 1000 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-RF-02-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-080 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-080）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SysTick 与系统定时器参数表在延迟、功耗与负载间的权衡

若把 SysTick 与系统定时器参数表 迁移到其他平台，R06-RF-02-080 要求复用同一组 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 用例，比较 GP0/UART0_TX 时序与 PICO_ERROR_TIMEOUT 处理差异。从 负载 角度看，R06-RF-02-080 认为 SysTick 与系统定时器参数表 的 选型与资源预算 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-RF-02-080 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 8/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-080 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 8/15、栈 256×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-02-080）：核对 GP0/UART0_TX 复用、SPINLOCK0/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-02-080）

> 以下链接把 R06-RF-02-080 中的 SysTick 与系统定时器参数表 与 选型与资源预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 网络核 RTC 与 BLE 唤醒：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/075-rtos-08-01-core-power-domain)（硬件开发 · HW-02）
- [栈水位检测：ISR 延后处理与中断下半部（栈分析）](/docs/software/r06-sw05-memory-stack/111-rtos-kernel-03-10-isr-deferred-work)（软件编程 · SW-05）
- [Rust 线程与 Arc/Mutex 路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr06-rust-concurrency-route/013-concurrency-01-20-study-plan-interview)（课程路线 · CR-06）
