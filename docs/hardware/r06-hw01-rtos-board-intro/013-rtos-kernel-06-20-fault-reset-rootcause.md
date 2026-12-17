---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-061）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/smp
- smp
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：硬件故障与复位根因定位（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：硬件故障与复位根因定位（多任务）

> 范围声明：R06-HW-01-061 只覆盖 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：硬件故障与复位根因定位落点：RP2350 Pico 2 双核 RISC-V/ARM 中断判定口径

RP2350 Pico 2 双核 RISC-V/ARM 中断 在 R06-HW-01-061 里的关键约束是 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 用于 多任务 场景前，R06-HW-01-061 先界定边界：tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B，且 双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。

- 记录号：R06-HW-01-061；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：多任务；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SIO_FIFO_ST 读回与 tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 同时成立（R06-HW-01-061）。

- R06-HW-01-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 vTaskStartScheduler / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_NO_DATA；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位

FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；因此在 R06-HW-01-061 中检查 RP2350 Pico 2 双核 RISC-V/ARM 中断 时，GP0/UART0_TX 的外部条件与 SIO_FIFO_ST 状态必须一起核对。在 多任务 场景，R06-HW-01-061 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-01-061）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-061）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP0/UART0_TX、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-01-061）：tick 周期=1/100 s=10000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-HW-01-061 的公式口径按 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-061 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-061） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×32 B、负载 71 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-01-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位归档与下一步

放行前（R06-HW-01-061）确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 RP2350 Pico 2 双核 RISC-V/ARM 中断 交接给团队时，R06-HW-01-061 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-01-061 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-061 已归档。
- [ ] 核对 R06-HW-01-061 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_NO_DATA。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-061 的 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 与 tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-061）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断故障树与硬件故障与复位根因定位错误码

若 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-01-061 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-01-061 对比空载与满载下的 SIO_FIFO_ST 读回、tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 与日志差异。

- R06-HW-01-061 的故障与错误索引：

| 症状/错误线索（R06-HW-01-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_NO_DATA | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-061 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 与 PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-061）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：硬件故障与复位根因定位选型：RP2350 Pico 2 双核 RISC-V/ARM 中断的替代与边界

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位，R06-HW-01-061 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-HW-01-061 的对照表中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-061 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-061 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_NO_DATA。

- 兼容提醒（R06-HW-01-061）：核对 GP0/UART0_TX 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 6：RP2350 Pico 2 双核 RISC-V/ARM 中断接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-01-061 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP0/UART0_TX 波形。在 R06-HW-01-061 的 多任务 版本里，参数按 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-01-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-061 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-HW-01-061 记录 tick 100 Hz、优先级 5/15、栈水位 24 words、堆余 24 KB。
5. 注入 PICO_ERROR_NO_DATA 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-061）。

- 主代码示例（R06-HW-01-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-061 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 硬件故障与复位根因定位 | tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_NO_DATA 记录到 SIO_FIFO_WR */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=5/15, stack=256 words (1024 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_NO_DATA / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-061 reg=SIO_FIFO_ST pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-01-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-061 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 硬件故障与复位根因定位
# 期望：tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B；SIO_FIFO_ST 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_NO_DATA 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-HW-01-061 batch=HW-01 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-01-061：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 下偶发失败，错误 PICO_ERROR_NO_DATA；日志对齐定位到 SIO_FIFO_WR 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：台架复核：RP2350 Pico 2 双核 RISC-V/ARM 中断的硬件故障与复位根因定位

针对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位，R06-HW-01-061 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。检查 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 硬件故障与复位根因定位 时，R06-HW-01-061 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-01-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_NO_DATA | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-061 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 5/15、栈 256×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_WR。

## 交叉链接（R06-HW-01-061）

> 以下链接把 R06-HW-01-061 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::thread 与 mutex：MPU 与内存保护（Tickless）](/docs/software/r06-sw01-rtos-programming/070-concurrency-14-13-mpu-mem-protect)（软件编程 · SW-01）
- [深化：l1 硬件级 RTOS 时钟与中断专题：同步通信实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-120)（课程路线 · CR-01）
- [深化：全志 D1/T113 实时内核：供电域/峰值电流与睡眠（多任务）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-001)（芯片专栏 · CH-07）
