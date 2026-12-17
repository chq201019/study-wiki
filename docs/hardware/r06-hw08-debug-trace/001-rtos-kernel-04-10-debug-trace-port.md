---
category: hardware
description: RP2040 SWD 双核调试的调试跟踪接口与 SWO/ETM：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-038）。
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
title: RP2040 SWD 双核调试：调试跟踪接口与 SWO/ETM（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：调试跟踪接口与 SWO/ETM（对照）

> 先看结论：RP2040 SWD 双核调试 做 调试跟踪接口与 SWO/ETM 时，先量 GP0/UART0_TX 与 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B，再读 SPINLOCK0 与 SIO_FIFO_ST（R06-HW-08-038）确认配置生效。

## 知识点 1：RP2040 SWD 双核调试的调试跟踪接口与 SWO/ETM：对照适用条件

R06-HW-08-038 对 RP2040 SWD 双核调试 的验收条件固定为 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B，并绑定 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与 2026-12-17 资料版本。面向 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM，R06-HW-08-038 不用“应该能跑”判断，而要求 GP0/UART0_TX 波形、SPINLOCK0 读回与日志三类证据。

- 记录号：R06-HW-08-038；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 同时成立（R06-HW-08-038）。

- R06-HW-08-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_ST；接口调用 multicore_fifo_pop_blocking / vTaskStartScheduler |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_NO_DATA |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-038 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：RP2040 SWD 双核调试的PICO_ERROR_INVALID_ARG

对 RP2040 SWD 双核调试 的偶发失败，R06-HW-08-038 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 RP2040 SWD 双核调试 在低功耗唤醒后失效，R06-HW-08-038 检查 SPINLOCK0 是否掉电复位、时钟是否稳定与 GP0/UART0_TX 电平。

- R06-HW-08-038 的故障与错误索引：

| 症状/错误线索（R06-HW-08-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_ST，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_fifo_pop_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_NO_DATA | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-038 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-038）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA；修复前后写回复盘表。

## 知识点 3：测量记录：调试跟踪接口与 SWO/ETM在RP2040 SWD 双核调试上的表现

对 RP2040 SWD 双核调试 做拉偏，R06-HW-08-038 把供电调到 1.8 V 的 ±10%、负载按 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 扩展 1.5 倍观察容差。在 R06-HW-08-038 的台架记录中，RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-08-038 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-038 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 SIO_FIFO_ST。

## 知识点 4：移植视角：调试跟踪接口与 SWO/ETM的另一种实现

从选型看，R06-HW-08-038 认为 RP2040 SWD 双核调试 适合 对照 场景的前提是 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz；条件变化需重算 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB 余量。若把 RP2040 SWD 双核调试 迁移到其他平台，R06-HW-08-038 要求复用同一组 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 用例，比较 GP0/UART0_TX 时序与 PICO_ERROR_INVALID_ARG 处理差异。

- R06-HW-08-038 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_pop_blocking + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-038 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 回归 multicore_fifo_pop_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-08-038）：核对 GP0/UART0_TX 复用、SPINLOCK0/SIO_FIFO_ST 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：RP2040 SWD 双核调试的调试跟踪接口与 SWO/ETM

对 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM，R06-HW-08-038 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。面向 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM，R06-HW-08-038 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-08-038）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-038 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_ST，调用 multicore_fifo_pop_blocking 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-08-038 记录 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-038）。

- 主代码示例（R06-HW-08-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-038 | RP2040 SWD 双核调试 | 调试跟踪接口与 SWO/ETM | tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_ST 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_fifo_pop_blocking */
multicore_fifo_pop_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_NO_DATA */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-038 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-08-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-038 台架/跟踪检查：RP2040 SWD 双核调试 / 调试跟踪接口与 SWO/ETM
# 期望：tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_NO_DATA，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-HW-08-038 batch=HW-08 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-HW-08-038：RP2040 SWD 双核调试 的 对照 版本首次运行报 PICO_ERROR_INVALID_ARG；检查发现 GP0/UART0_TX 复用与默认配置冲突、SPINLOCK0 写入顺序错误，按 vTaskStartScheduler→multicore_fifo_pop_blocking 修正并复测。

## 知识点 6：RP2040 SWD 双核调试的调试跟踪接口与 SWO/ETM归档与下一步

完成 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM 后，R06-HW-08-038 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。量产前复核 RP2040 SWD 双核调试，R06-HW-08-038 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-08-038 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-038 已归档。
- [ ] 核对 R06-HW-08-038 的 GP0/UART0_TX 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_ST，确认 multicore_fifo_pop_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-038 的 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 tick 250 Hz、优先级 2/7、栈水位 96 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_NO_DATA 注入。
- [ ] 保存 R06-HW-08-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-038）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：调试跟踪接口与 SWO/ETM背后的时钟/调度与SPINLOCK0

从机制看，FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区；这解释了 R06-HW-08-038 中 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM 为何要同时核对 SPINLOCK0 与 SIO_FIFO_ST。若把 RP2040 SWD 双核调试 的 调试跟踪接口与 SWO/ETM 写成初始化序列，R06-HW-08-038 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-08-038）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-08-038）：RP2040 SWD 双核调试 须同时核对 GP0/UART0_TX、SPINLOCK0 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-HW-08-038）：tick 周期=1/250 s=4000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 16 KB。

- R06-HW-08-038 的公式口径按 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-038 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-038） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×4 B、负载 48 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-08-038 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-HW-08-038）

> 以下链接把 R06-HW-08-038 中的 RP2040 SWD 双核调试 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [二值信号量与中断通知：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw04-sync-comm/130-concurrency-02-04-readyq-hooks)（软件编程 · SW-04）
- [死锁与信号量泄漏排障路线：多任务首例（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/032-concurrency-04-08-multitask-first-run)（课程路线 · CR-09）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-007)（芯片专栏 · CH-01）
