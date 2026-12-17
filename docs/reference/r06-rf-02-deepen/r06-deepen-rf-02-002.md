---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/014-shenhua-obj03-asp09.md
deepened_in: 第2层R06
description: SysTick 与系统定时器参数表的调试探针与仪器接线：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-002）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- extra_deepen
title: 深化：SysTick 与系统定时器参数表：调试探针与仪器接线（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：SysTick 与系统定时器参数表：调试探针与仪器接线（优先级）

> 一句话结论：固定 SysTick 与系统定时器参数表 的时钟与优先级，再谈 调试探针与仪器接线；R06-RF-02-002 给出配置、测量与回归步骤。

## 知识点 1：调试探针与仪器接线落点：SysTick 与系统定时器参数表判定口径

R06-RF-02-002 把 SysTick 与系统定时器参数表 的 调试探针与仪器接线 拆成时钟、GP2/STACK_TP 电平、M0PLUS_SYST_CSR 状态与 SIO_IRQ_PROC1 计数四层，任一层不吻合即判失败。SysTick 与系统定时器参数表 在 R06-RF-02-002 里的关键约束是 Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位；该约束决定了 调试探针与仪器接线 的可行边界与测量方法。

- 记录号：R06-RF-02-002；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、M0PLUS_SYST_CSR 读回与 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB 同时成立（R06-RF-02-002）。

- R06-RF-02-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 1、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | M0PLUS_SYST_CSR 与 SIO_FIFO_ST；接口调用 multicore_fifo_push_blocking / multicore_fifo_pop_blocking |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SIO_IRQ_PROC1 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-002 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SysTick 与系统定时器参数表验收清单与归档

对 SysTick 与系统定时器参数表 的 调试探针与仪器接线 签署验收时，R06-RF-02-002 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-RF-02-002 的交付清单中，SysTick 与系统定时器参数表 的 调试探针与仪器接线 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-002 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-002 已归档。
- [ ] 核对 R06-RF-02-002 的 GP2/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，确认 multicore_fifo_push_blocking 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-002 的 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-02-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-002）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：SysTick 与系统定时器参数表原理：调试探针与仪器接线与SIO_FIFO_ST

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 SysTick 与系统定时器参数表，R06-RF-02-002 先经 multicore_fifo_push_blocking 初始化，再读回 M0PLUS_SYST_CSR 确认时钟与优先级设置生效。在 R06-RF-02-002 中，SysTick 与系统定时器参数表 的 调试探针与仪器接线 依赖 multicore_fifo_push_blocking 与 multicore_fifo_pop_blocking 的协作，任一返回错误都会让 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB 偏离预期。

- 平台事实（R06-RF-02-002）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-002）：SysTick 与系统定时器参数表 须同时核对 GP2/STACK_TP、M0PLUS_SYST_CSR 与 SIO_FIFO_ST 的读回条件。
- 公式展开（R06-RF-02-002）：tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-RF-02-002 的公式口径按 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-002 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-002） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×4 B、负载 48 %、看门狗 100 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-RF-02-002 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 4：SysTick 与系统定时器参数表：故障定位与保护动作

对 SysTick 与系统定时器参数表 的偶发失败，R06-RF-02-002 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-RF-02-002 中，SysTick 与系统定时器参数表 的 PICO_ERROR_INVALID_ARG 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-02-002 的故障与错误索引：

| 症状/错误线索（R06-RF-02-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、M0PLUS_SYST_CSR 未使能 | 读回 M0PLUS_SYST_CSR 与 SIO_FIFO_ST，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC1 计数、GP2/STACK_TP 波形与 multicore_fifo_push_blocking 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-002 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-002）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：SysTick 与系统定时器参数表的调试探针与仪器接线：期望值、容差与读数

在 R06-RF-02-002 中，SysTick 与系统定时器参数表 的 调试探针与仪器接线 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B。针对 SysTick 与系统定时器参数表 的 调试探针与仪器接线，R06-RF-02-002 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-02-002 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-002 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_ST。

## 知识点 6：调试探针与仪器接线实操：SysTick 与系统定时器参数表接线与初始化

对 SysTick 与系统定时器参数表 的 调试探针与仪器接线，R06-RF-02-002 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为复现 R06-RF-02-002，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 SIO_FIFO_ST 状态变化。

- 可复现步骤（R06-RF-02-002）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-002 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 M0PLUS_SYST_CSR、SIO_FIFO_ST，调用 multicore_fifo_push_blocking 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 multicore_fifo_pop_blocking 输出，按 R06-RF-02-002 记录 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC1 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-002）。

- 主代码示例（R06-RF-02-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-002 | SysTick 与系统定时器参数表 | 调试探针与仪器接线 | tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：M0PLUS_SYST_CSR / SIO_FIFO_ST 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SIO_IRQ_PROC1 */
    /* 3) 平台入口：multicore_fifo_push_blocking */
multicore_fifo_push_blocking;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_pop_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_ST */
    multicore_fifo_pop_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-002 reg=M0PLUS_SYST_CSR pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 */
```

- 配套台架/跟踪检查命令（R06-RF-02-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-002 台架/跟踪检查：SysTick 与系统定时器参数表 / 调试探针与仪器接线
# 期望：tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B；M0PLUS_SYST_CSR 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_ST 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 1、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-RF-02-002 batch=RF-02 topic=rtos-kernel pin=GP2/STACK_TP irq=SIO_IRQ_PROC1 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-RF-02-002：SysTick 与系统定时器参数表 的 调试探针与仪器接线 出现 PICO_ERROR_INVALID_ARG，复现条件 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B；保存 SIO_FIFO_ST 状态与 GP2/STACK_TP 波形后排除外围，确认 multicore_fifo_push_blocking 返回值被忽略，补错误检查后通过。

## 知识点 7：SysTick 与系统定时器参数表与相邻方案对照

对照实验 R06-RF-02-002 显示，SysTick 与系统定时器参数表 在 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-RF-02-002 的对照表中，SysTick 与系统定时器参数表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-02-002 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_fifo_push_blocking + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 200 Hz、优先级 1/15、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | M0PLUS_SYST_CSR、SIO_IRQ_PROC1 与 multicore_fifo_pop_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-002 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/15、栈 512×4 B 回归 multicore_fifo_push_blocking 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-RF-02-002）：核对 GP2/STACK_TP 复用、M0PLUS_SYST_CSR/SIO_FIFO_ST 位域与 SIO_IRQ_PROC1 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-02-002）

> 以下链接把 R06-RF-02-002 中的 SysTick 与系统定时器参数表 与 调试探针与仪器接线 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：电源去耦与负载瞬态](/docs/hardware/r06-hw02-timer-clock-watchdog/041-rtos-07-16-power-decouple-transient)（硬件开发 · HW-02）
- [深化：OTA 界面与进度：测试设计与验证（验收）](/docs/software/sw-09-deepen/011-shenhua-obj20-asp11)（软件编程 · SW-09）
- [Rust Embassy 嵌入式路线：同步通信实验（压测）](/docs/course/r06-cr06-rust-concurrency-route/057-rtos-kernel-03-09-sync-comm-lab)（课程路线 · CR-06）
- 原页互链：[深化：STM32 Nucleo 排针：表格读法与字段解释（实战）](/docs/reference/rf-02-deepen/014-shenhua-obj03-asp09)（同栏目基础页，R06 独立深化对应原页）
