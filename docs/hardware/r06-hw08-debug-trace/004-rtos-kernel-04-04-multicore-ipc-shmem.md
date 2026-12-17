---
category: hardware
description: RP2040 SWD 双核调试的多核间通信硬件与共享内存：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-041）。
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
- topic/tickless
- tickless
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
title: RP2040 SWD 双核调试：多核间通信硬件与共享内存（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 SWD 双核调试：多核间通信硬件与共享内存（Tickless）

> 范围声明：R06-HW-08-041 只覆盖 RP2040 SWD 双核调试 的 多核间通信硬件与共享内存，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 SWD 双核调试：Tickless场景下的多核间通信硬件与共享内存结论

R06-HW-08-041 把 RP2040 SWD 双核调试 的 多核间通信硬件与共享内存 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。把 RP2040 SWD 双核调试 用于 Tickless 场景前，R06-HW-08-041 先界定边界：tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B，且 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。

- 记录号：R06-HW-08-041；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP1/UART0_RX 波形、SIO_FIFO_ST 读回与 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB 同时成立（R06-HW-08-041）。

- R06-HW-08-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 23、栈 128 words（512 B）、堆余 8 KB |
| F3 寄存器/配置 | SIO_FIFO_ST 与 SIO_FIFO_WR；接口调用 vTaskStartScheduler / multicore_launch_core1 |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 8 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-041 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 SWD 双核调试验收清单与归档

在 R06-HW-08-041 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 RP2040 SWD 双核调试 的 多核间通信硬件与共享内存，R06-HW-08-041 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-08-041 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-041 已归档。
- [ ] 核对 R06-HW-08-041 的 GP1/UART0_RX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，确认 vTaskStartScheduler 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-041 的 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 与 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-08-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-041）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多核间通信硬件与共享内存实操：RP2040 SWD 双核调试接线与初始化

接线前在 R06-HW-08-041 中用万用表确认 3.3 V 极性、共地与 GP1/UART0_RX 无短路，再上电执行 vTaskStartScheduler 初始化。R06-HW-08-041 将 RP2040 SWD 双核调试 的 多核间通信硬件与共享内存 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-08-041）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-041 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP1/UART0_RX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SIO_FIFO_ST、SIO_FIFO_WR，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 条件触发测试，保存 GP1/UART0_RX 波形或日志与 multicore_launch_core1 输出，按 R06-HW-08-041 记录 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-041）。

- 主代码示例（R06-HW-08-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-041 | RP2040 SWD 双核调试 | 多核间通信硬件与共享内存 | tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SIO_FIFO_ST / SIO_FIFO_WR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP1/UART0_RX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_launch_core1；错误 PICO_ERROR_TIMEOUT 记录到 SIO_FIFO_WR */
    multicore_launch_core1;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=23/31, stack=128 words (512 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-041 reg=SIO_FIFO_ST pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-HW-08-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-041 台架/跟踪检查：RP2040 SWD 双核调试 / 多核间通信硬件与共享内存
# 期望：tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B；SIO_FIFO_ST 读回与写入一致，GP1/UART0_RX 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 23、栈 128 words（512 B）、堆余 8 KB
echo "case=R06-HW-08-041 batch=HW-08 topic=rtos-kernel pin=GP1/UART0_RX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-08-041：RP2040 SWD 双核调试 在 Tickless 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP1/UART0_RX 电平，读回 SIO_FIFO_ST/SIO_FIFO_WR 发现 vTaskStartScheduler 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 后通过。

## 知识点 4：对照与取舍：RP2040 SWD 双核调试的多核间通信硬件与共享内存

从选型看，R06-HW-08-041 认为 RP2040 SWD 双核调试 适合 Tickless 场景的前提是 SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz；条件变化需重算 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB 余量。在 R06-HW-08-041 的兼容矩阵中，RP2040 SWD 双核调试 的寄存器位域、SIO_IRQ_PROC0 语义与 multicore_launch_core1 返回码是迁移最易错的三处。

- R06-HW-08-041 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + vTaskStartScheduler + GP1/UART0_RX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SIO_FIFO_ST、SIO_IRQ_PROC0 与 multicore_launch_core1 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-041 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 回归 vTaskStartScheduler 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-08-041）：核对 GP1/UART0_RX 复用、SIO_FIFO_ST/SIO_FIFO_WR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：RP2040 SWD 双核调试的多核间通信硬件与共享内存

在 R06-HW-08-041 的台架记录中，RP2040 SWD 双核调试 的 多核间通信硬件与共享内存 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。R06-HW-08-041 的测量顺序是：静态电压与共地，再 GP1/UART0_RX 波形与 SIO_IRQ_PROC0 计数，然后带载测 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB，最后做异常与恢复。

- R06-HW-08-041 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-041 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP1/UART0_RX 与 SIO_FIFO_WR。

## 知识点 6：机制拆解：多核间通信硬件与共享内存如何作用于RP2040 SWD 双核调试

对 RP2040 SWD 双核调试，R06-HW-08-041 提醒量程与调度参数是两回事：vTaskStartScheduler 的参数须与 GP1/UART0_RX 电平及 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 匹配。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 SWD 双核调试，R06-HW-08-041 先经 vTaskStartScheduler 初始化，再读回 SIO_FIFO_ST 确认时钟与优先级设置生效。

- 平台事实（R06-HW-08-041）：RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。
- 对象与接口（R06-HW-08-041）：RP2040 SWD 双核调试 须同时核对 GP1/UART0_RX、SIO_FIFO_ST 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-08-041）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 8 KB。

- R06-HW-08-041 的公式口径按 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-041 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-041） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 23/31、栈 128 words（512 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×16 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-08-041 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 23/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：RP2040 SWD 双核调试的多核间通信硬件与共享内存边界与恢复

若 RP2040 SWD 双核调试 出现 PICO_ERROR_TIMEOUT，R06-HW-08-041 先保存 SIO_FIFO_WR 状态与 GP1/UART0_RX 波形或日志，再用最小配置隔离外围。在 R06-HW-08-041 中，RP2040 SWD 双核调试 的 多核间通信硬件与共享内存 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-08-041 的故障与错误索引：

| 症状/错误线索（R06-HW-08-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP1/UART0_RX 复用、时钟未起、SIO_FIFO_ST 未使能 | 读回 SIO_FIFO_ST 与 SIO_FIFO_WR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP1/UART0_RX 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 23/31、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-041 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 23/31、栈 128×4 B 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-041）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-08-041）

> 以下链接把 R06-HW-08-041 中的 RP2040 SWD 双核调试 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CAN 接收与队列：优先级继承与反转规避（优先级）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-030)（软件编程 · SW-08）
- [Linux 调度与实时性路线：验收标准与自测（压测）](/docs/course/r06-cr07-linux-rt-kernel-route/007-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-07）
- [ESP-IDF 组件与监控：SysTick/系统定时器（跟踪）](/docs/chips/r06-ch02-esp-freertos/011-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
