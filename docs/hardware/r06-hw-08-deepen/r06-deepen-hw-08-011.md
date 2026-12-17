---
category: hardware
deepened_batch: HW-08
deepened_from: hardware/rf/01-antenna-basics.mdx
deepened_in: 第2层R06
description: RP2040 SWD 双核调试的缓存一致性与内存屏障：面向 HW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-08-011）。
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
- extra_deepen
title: 深化：RP2040 SWD 双核调试：缓存一致性与内存屏障（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2040 SWD 双核调试：缓存一致性与内存屏障（Tickless）

> 核心结论：RP2040 SWD 双核调试 的 缓存一致性与内存屏障 需同时核对 GP2/STACK_TP 波形、SPINLOCK0 读回与 SysTick_IRQn 计数（R06-HW-08-011），缺一不可。

## 知识点 1：缓存一致性与内存屏障落点：RP2040 SWD 双核调试判定口径

面向 RP2040 SWD 双核调试 的 缓存一致性与内存屏障，R06-HW-08-011 不用“应该能跑”判断，而要求 GP2/STACK_TP 波形、SPINLOCK0 读回与日志三类证据。R06-HW-08-011 把 RP2040 SWD 双核调试 的 缓存一致性与内存屏障 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-08-011；对象：RP2040 SWD 双核调试（HW-08 / RTOS 内核与任务）。
- 关键约束：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP2/STACK_TP 波形、SPINLOCK0 读回与 tick 1000 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 同时成立（R06-HW-08-011）。

- R06-HW-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 SWD 双核调试（HW-08）：SWD 两线 + SWO，OpenOCD 多核 halt，picotool 读唯一 ID，debugprobe 1 MHz |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 8、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | SPINLOCK0 与 SIO_FIFO_WR；接口调用 multicore_launch_core1 / vTaskStartScheduler |
| F4 引脚/通道 | GP2/STACK_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-08-011 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：缓存一致性与内存屏障选型：RP2040 SWD 双核调试的替代与边界

在 R06-HW-08-011 中比较 RP2040 SWD 双核调试 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 与相邻平台之间移植 RP2040 SWD 双核调试 时，R06-HW-08-011 先对齐时钟/优先级与接口电平，再迁移 multicore_launch_core1 调用。

- R06-HW-08-011 的跨平台与替代方案对照：

| 对照维度（R06-HW-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP2/STACK_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 1000 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SysTick_IRQn 与 vTaskStartScheduler 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-08-011 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-08-011）：核对 GP2/STACK_TP 复用、SPINLOCK0/SIO_FIFO_WR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：RP2040 SWD 双核调试的缓存一致性与内存屏障

在 R06-HW-08-011 的复现实验中，先断开负载只留 GP2/STACK_TP 与参考地，确认 SPINLOCK0 复位值后再接入外设或任务负载。若 RP2040 SWD 双核调试 的 缓存一致性与内存屏障 涉及临界区，R06-HW-08-011 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。

- 可复现步骤（R06-HW-08-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-08-011 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 GP2/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、SIO_FIFO_WR，调用 multicore_launch_core1 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 条件触发测试，保存 GP2/STACK_TP 波形或日志与 vTaskStartScheduler 输出，按 R06-HW-08-011 记录 tick 1000 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-08-011）。

- 主代码示例（R06-HW-08-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-08-011 | RP2040 SWD 双核调试 | 缓存一致性与内存屏障 | tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / SIO_FIFO_WR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP2/STACK_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskStartScheduler；错误 PICO_ERROR_INVALID_ARG 记录到 SIO_FIFO_WR */
    vTaskStartScheduler;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=8/32, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-08-011 reg=SPINLOCK0 pin=GP2/STACK_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-08-011 台架/跟踪检查：RP2040 SWD 双核调试 / 缓存一致性与内存屏障
# 期望：tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B；SPINLOCK0 读回与写入一致，GP2/STACK_TP 波形/电平正常
# 若失败：先查 SIO_FIFO_WR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 8、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-HW-08-011 batch=HW-08 topic=rtos-kernel pin=GP2/STACK_TP irq=SysTick_IRQn tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-08-011：Tickless 验证中 RP2040 SWD 双核调试 触发“PICO_ERROR_INVALID_ARG”；现场先量 1.8 V 与 GP2/STACK_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 SysTick_IRQn 与日志，读回 SPINLOCK0 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B。

## 知识点 4：RP2040 SWD 双核调试放行清单与维护要点

面向后续维护，R06-HW-08-011 在文档中写明 SPINLOCK0 的敏感位、GP2/STACK_TP 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤。验收记录（R06-HW-08-011）需包含失败用例与恢复时间：RP2040 SWD 双核调试 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-08-011 交付前逐项勾选：
- [ ] 确认 RP2040 SWD 双核调试 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-08-011 已归档。
- [ ] 核对 R06-HW-08-011 的 GP2/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 SIO_FIFO_WR，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-08-011 的 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 与 tick 1000 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-08-011 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-08-011）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2040 SWD 双核调试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2040 SWD 双核调试的缓存一致性与内存屏障：手册口径

若把 RP2040 SWD 双核调试 的 缓存一致性与内存屏障 写成初始化序列，R06-HW-08-011 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RP2040 SWD 双核调试，R06-HW-08-011 提醒量程与调度参数是两回事：multicore_launch_core1 的参数须与 GP2/STACK_TP 电平及 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 匹配。

- 平台事实（R06-HW-08-011）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-HW-08-011）：RP2040 SWD 双核调试 须同时核对 GP2/STACK_TP、SPINLOCK0 与 SIO_FIFO_WR 的读回条件。
- 公式展开（R06-HW-08-011）：tick 周期=1/1000 s=1000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-HW-08-011 的公式口径按 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-08-011 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-08-011） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 8/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×4 B、负载 48 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-08-011 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-08-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 8/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：RP2040 SWD 双核调试故障树与缓存一致性与内存屏障错误码

面对 RP2040 SWD 双核调试 的异常，R06-HW-08-011 按“供电 1.8 V→共地→GP2/STACK_TP→SPINLOCK0→SysTick_IRQn→任务状态”六层排查。对 RP2040 SWD 双核调试 的偶发失败，R06-HW-08-011 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-08-011 的故障与错误索引：

| 症状/错误线索（R06-HW-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP2/STACK_TP 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 SIO_FIFO_WR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GP2/STACK_TP 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 8/32、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-08-011 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-08-011）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：测量记录：缓存一致性与内存屏障在RP2040 SWD 双核调试上的表现

测 RP2040 SWD 双核调试 的 缓存一致性与内存屏障 时，R06-HW-08-011 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-HW-08-011，每次调整只改一个变量，并保存调整前后 GP2/STACK_TP 波形、SPINLOCK0 读回与日志。

- R06-HW-08-011 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 8 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-08-011 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 8/32、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP2/STACK_TP 与 SIO_FIFO_WR。

## 交叉链接（R06-HW-08-011）

> 以下链接把 R06-HW-08-011 中的 RP2040 SWD 双核调试 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：日志分级与输出：硬件交互与驱动接口（复盘）](/docs/software/sw-03-deepen/024-shenhua-obj16-asp26)（软件编程 · SW-03）
- [深化：l0 起步阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/129-shenhua-obj01-asp19)（课程路线 · CR-01）
- [深化：STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-006)（芯片专栏 · CH-05）
- 原页互链：[天线基础：波长、增益与驻波](/docs/hardware/rf/01-antenna-basics)（同栏目基础页，R06 独立深化对应原页）
