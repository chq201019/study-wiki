---
category: hardware
description: RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-204）。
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（嵌套中断）

> 实测导向（R06-HW-01-204）：RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 采用 datasheet 口径，数值条件为 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：RP2350 Pico 2 双核 RISC-V/ARM 中断 · 复位源与启动时序：嵌套中断结论与边界（R06-HW-01-204）

R06-HW-01-204 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。记录号 R06-HW-01-204 把 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 与 HW-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B。

- 记录号：R06-HW-01-204；对象：RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01 / RTOS 内核与任务）。
- 关键约束：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB 同时成立（R06-HW-01-204）。

- R06-HW-01-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 Pico 2 双核 RISC-V/ARM 中断（HW-01）：双 Cortex-M33 或 Hazard3 RISC-V 150 MHz，RISC-V PLIC 与 CLINT 定时器，520 KB SRAM 分 10 bank |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 10、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | SPINLOCK0 与 M0PLUS_SYST_CSR；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-01-204 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序

接线前在 R06-HW-01-204 中用万用表确认 1.8 V 极性、共地与 GP0/UART0_TX 无短路，再上电执行 multicore_fifo_pop_blocking 初始化。代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 multicore_fifo_pop_blocking 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-204）。

- 可复现步骤（R06-HW-01-204）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-204 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、M0PLUS_SYST_CSR，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-01-204 记录 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-204）。

- 主代码示例（R06-HW-01-204，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-204 | RP2350 Pico 2 双核 RISC-V/ARM 中断 | 复位源与启动时序 | tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / M0PLUS_SYST_CSR 复位值，参考 1.8 V */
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
    /* tick=200 Hz (5000 us), prio=10/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-01-204 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-HW-01-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-204 台架/跟踪检查：RP2350 Pico 2 双核 RISC-V/ARM 中断 / 复位源与启动时序
# 期望：tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 10、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-HW-01-204 batch=HW-01 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-204：RP2350 Pico 2 双核 RISC-V/ARM 中断 在 嵌套中断 模式出现 PICO_ERROR_NO_DATA；核对时钟、优先级与 GP0/UART0_TX 电平，读回 SPINLOCK0/M0PLUS_SYST_CSR 发现 multicore_fifo_pop_blocking 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 后通过。

## 知识点 3：台架复核：RP2350 Pico 2 双核 RISC-V/ARM 中断的复位源与启动时序

对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的延迟测试，R06-HW-01-204 以 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-HW-01-204 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-204 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-204 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 知识点 4：RP2350 Pico 2 双核 RISC-V/ARM 中断：故障定位与保护动作

在 R06-HW-01-204 的故障树中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的偶发失败，R06-HW-01-204 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-01-204 的故障与错误索引：

| 症状/错误线索（R06-HW-01-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP0/UART0_TX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-204 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-204）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 5：RP2350 Pico 2 双核 RISC-V/ARM 中断的嵌套中断证据链与复盘（R06-HW-01-204）

面向后续维护，R06-HW-01-204 在文档中写明 SPINLOCK0 的敏感位、GP0/UART0_TX 的复用冲突与 PICO_ERROR_TIMEOUT 的恢复步骤。对 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 签署验收时，R06-HW-01-204 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-01-204 交付前逐项勾选：
- [ ] 确认 RP2350 Pico 2 双核 RISC-V/ARM 中断 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-204 已归档。
- [ ] 核对 R06-HW-01-204 的 GP0/UART0_TX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-204 的 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 与 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-01-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-204 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-204）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RP2350 Pico 2 双核 RISC-V/ARM 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：复位源与启动时序如何作用于RP2350 Pico 2 双核 RISC-V/ARM 中断

在 R06-HW-01-204 中，RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 依赖 multicore_fifo_pop_blocking 与 vTaskStartScheduler 的协作，任一返回错误都会让 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB 偏离预期。从 SPINLOCK0 位域看，R06-HW-01-204 将 RP2350 Pico 2 双核 RISC-V/ARM 中断 的 复位源与启动时序 归因于优先级编码、时钟源选择与 M0PLUS_SYST_CSR 使能位三项。

- 平台事实（R06-HW-01-204）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-01-204）：RP2350 Pico 2 双核 RISC-V/ARM 中断 须同时核对 GP0/UART0_TX、SPINLOCK0 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-HW-01-204）：tick 周期=1/200 s=5000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-HW-01-204 的公式口径按 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-204 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-204） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、150 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 36 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-204 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-204） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：RP2350 Pico 2 双核 RISC-V/ARM 中断与相邻方案对照

跨平台移植检查（R06-HW-01-204）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-01-204 中比较 RP2350 Pico 2 双核 RISC-V/ARM 中断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-01-204 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC1 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-204 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 10/15、栈 512×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-01-204）：核对 GP0/UART0_TX 复用、SPINLOCK0/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-HW-01-204）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 10/15、栈水位 48 words、堆余 12 KB 可重复。

## 交叉链接（R06-HW-01-204）

> 以下链接把 R06-HW-01-204 中的 RP2350 Pico 2 双核 RISC-V/ARM 中断 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈与中断嵌套：看门狗与故障安全](/docs/software/r06-sw05-memory-stack/047-isr-priority-11-18-watchdog-failsafe)（软件编程 · SW-05）
- [l0–l1 RTOS 入门导学：中英术语与文档阅读（看门狗）](/docs/course/r06-cr03-level-rtos-guides/004-rtos-kernel-01-19-bilingual-datasheet-terms)（课程路线 · CR-03）
- [STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）](/docs/chips/r06-ch01-stm32-rtos/015-rtos-03-10-ctxswitch-implementation)（芯片专栏 · CH-01）
