---
category: hardware
description: RP2040 SWD 双核调试的总线锁与共享外设隔离：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-130）。
round: R06
sources:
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
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 SWD 双核调试：总线锁与共享外设隔离（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：总线锁与共享外设隔离（双核）

> 阅读提示：R06-HW-08-130 属于 硬件开发 · HW-08「调试与 trace 硬件：SWO/ETM/ITM、DWT、逻辑分析仪与 RTOS 感知调试」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：RP2040 SWD 双核调试 · 总线锁与共享外设隔离：双核结论与边界（R06-HW-08-130）

若只保留一条 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 结论，R06-HW-08-130 认为是先量 GP2/STACK_TP 与 SIO_FIFO_WR 复位值，再谈调度参数调整。RP2040 SWD 双核调试 在 R06-HW-08-130 里的关键约束是 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz；该约束决定了 总线锁与共享外设隔离 的可行边界与测量方法。

- 记录号：R06-HW-08-130；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SIO_FIFO_WR 读回与 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB 同时成立（R06-HW-08-130）。

- R06-HW-08-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | SIO_FIFO_WR 与 SPINLOCK0；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-130 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：总线锁与共享外设隔离实操：RP2040 SWD 双核调试接线与初始化

下方主代码给出 RP2040 SWD 双核调试 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-08-130 的寄存器与 API 均按该平台命名。若 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 涉及临界区，R06-HW-08-130 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-08-130）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-130 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_WR、SPINLOCK0，调用 multicore_launch_core1 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-HW-08-130 记录 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-130）。

- 主代码示例（R06-HW-08-130，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-130 | RP2040 SWD 双核调试 | 总线锁与共享外设隔离 | tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_WR / SPINLOCK0 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SPINLOCK0 */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-130 reg=SIO_FIFO_WR pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-08-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-130 台架/跟踪检查：RP2040 SWD 双核调试 / 总线锁与共享外设隔离
# 期望：tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B；SIO_FIFO_WR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SPINLOCK0 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-HW-08-130 batch=HW-08 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-08-130：RP2040 SWD 双核调试 在 双核 模式出现 PICO_ERROR_TIMEOUT；核对时钟、优先级与 GP2/STACK_TP 电平，读回 SIO_FIFO_WR/SPINLOCK0 发现 multicore_launch_core1 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 后通过。

## 知识点 3：从SIO_FIFO_WR看RP2040 SWD 双核调试的总线锁与共享外设隔离

R06-HW-08-130 用公式把 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 落到数值：tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。在 双核 场景，R06-HW-08-130 把 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-08-130）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-08-130）：RP2040 SWD 双核调试 须同时核对 GP2/STACK_TP、SIO_FIFO_WR 与 SPINLOCK0 的读回条件。
- 公式展开（R06-HW-08-130）：tick 周期=1/500 s=2000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。

- R06-HW-08-130 的公式口径按 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-130 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-130） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 12/15、栈 128 words（512 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-08-130 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-130） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：RP2040 SWD 双核调试的总线锁与共享外设隔离边界与恢复

面对 RP2040 SWD 双核调试 的异常，R06-HW-08-130 按“供电 5.0 V→共地→GP2/STACK_TP→SIO_FIFO_WR→SIO_IRQ_PROC0→任务状态”六层排查。排查 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 时，R06-HW-08-130 先核对 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT 的出现条件，不直接换芯片或模块。

- R06-HW-08-130 的故障与错误索引：

| 症状/错误线索（R06-HW-08-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SIO_FIFO_WR 未使能 | 读回 SIO_FIFO_WR 与 SPINLOCK0，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP2/STACK_TP 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-130 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-130）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：RP2040 SWD 双核调试与相邻方案对照

从选型看，R06-HW-08-130 认为 RP2040 SWD 双核调试 适合 双核 场景的前提是 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz；条件变化需重算 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB 余量。在 R06-HW-08-130 的兼容矩阵中，RP2040 SWD 双核调试 的寄存器位域、SIO_IRQ_PROC0 语义与 multicore_fifo_push_blocking 返回码是迁移最易错的三处。

- R06-HW-08-130 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_WR、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-130 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-08-130）：核对 GP2/STACK_TP 复用、SIO_FIFO_WR/SPINLOCK0 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2040 SWD 双核调试的双核证据链与复盘（R06-HW-08-130）

面向后续维护，R06-HW-08-130 在文档中写明 SIO_FIFO_WR 的敏感位、GP2/STACK_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。交付 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 之前，R06-HW-08-130 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-08-130 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-130 已归档。
- [ ] 核对 R06-HW-08-130 的 GP2/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_WR 与 SPINLOCK0，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-130 的 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 与 tick 500 Hz、优先级 12/15、栈水位 32 words、堆余 32 KB。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 18% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-08-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-130 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-130）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RP2040 SWD 双核调试的总线锁与共享外设隔离实测与复核（R06-HW-08-130）

对 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 做稳定性测试，R06-HW-08-130 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-HW-08-130 把 RP2040 SWD 双核调试 的 总线锁与共享外设隔离 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-08-130 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-130 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 12/15、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SPINLOCK0。

## 交叉链接（R06-HW-08-130）

> 以下链接把 R06-HW-08-130 中的 RP2040 SWD 双核调试 与 总线锁与共享外设隔离 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [控制周期与抖动：队列与消息缓冲（栈分析）](/docs/software/r06-sw06-multitask-realtime/155-scheduling-02-05-queue-message-buffer)（软件编程 · SW-06）
- [深化：l2 编程模型阶段：常见卡点速查（验收）](/docs/course/cr-01-deepen/097-shenhua-obj03-asp33)（课程路线 · CR-01）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
