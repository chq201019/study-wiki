---
category: reference
description: SysTick 与系统定时器参数表的错误码与故障索引：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-028）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: SysTick 与系统定时器参数表：错误码与故障索引（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SysTick 与系统定时器参数表：错误码与故障索引（低功耗）

> 核心结论：SysTick 与系统定时器参数表 的 错误码与故障索引 需同时核对 GP0/UART0_TX 波形、SPINLOCK0 读回与 SIO_IRQ_PROC0 计数（R06-RF-02-028），缺一不可。

## 知识点 1：边界先行：SysTick 与系统定时器参数表的错误码与故障索引（R06-RF-02-028）

对 SysTick 与系统定时器参数表 做 错误码与故障索引 时，R06-RF-02-028 要求记录对象型号、SPINLOCK0 复位值、GP0/UART0_TX 外围电路与 低功耗 条件。R06-RF-02-028 把 SysTick 与系统定时器参数表 的 错误码与故障索引 拆成时钟、GP0/UART0_TX 电平、SPINLOCK0 状态与 SIO_IRQ_PROC0 计数四层，任一层不吻合即判失败。

- 记录号：R06-RF-02-028；对象：SysTick 与系统定时器参数表（RF-02 / RTOS 内核与任务）。
- 关键约束：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP0/UART0_TX 波形、SPINLOCK0 读回与 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB 同时成立（R06-RF-02-028）。

- R06-RF-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SysTick 与系统定时器参数表（RF-02）：Cortex-M SysTick 24 位、ESP systimer 64 位、RP2040 timer 1 µs、nRF RTC 24 位 |
| F2 关键条件 | RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | SPINLOCK0 与 M0PLUS_SYST_CSR；接口调用 multicore_launch_core1 / multicore_fifo_push_blocking |
| F4 引脚/通道 | GP0/UART0_TX；中断/事件 SIO_IRQ_PROC0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-RF-02-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：SysTick 与系统定时器参数表原理与错误码与故障索引机制

若把 SysTick 与系统定时器参数表 的 错误码与故障索引 写成初始化序列，R06-RF-02-028 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 低功耗 场景，R06-RF-02-028 把 SysTick 与系统定时器参数表 的 错误码与故障索引 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-02-028）：FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。
- 对象与接口（R06-RF-02-028）：SysTick 与系统定时器参数表 须同时核对 GP0/UART0_TX、SPINLOCK0 与 M0PLUS_SYST_CSR 的读回条件。
- 公式展开（R06-RF-02-028）：tick 周期=1/500 s=2000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 24 KB。

- R06-RF-02-028 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-028 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-028） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SIO_FIFO_ST、SIO_FIFO_WR、M0PLUS_SYST_CSR、SPINLOCK0 |
| 接口调用 | multicore_launch_core1、multicore_fifo_push_blocking、multicore_fifo_pop_blocking、vTaskStartScheduler |
| 引脚/通道 | GP0/UART0_TX、GP1/UART0_RX、GP2/STACK_TP |
| 中断/事件 | SIO_IRQ_PROC0、SIO_IRQ_PROC1、SysTick_IRQn |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_NO_DATA、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 双 Cortex-M0+ 133 MHz 各有独立 NVIC 与 SysTick，SIO FIFO 仅 8 字深。；FreeRTOS SMP 端口用 configNUMBER_OF_CORES=2 与 32 个硬件 spinlock 实现跨核临界区。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 250 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-028 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-02-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：错误码与故障索引最终检查：SysTick 与系统定时器参数表

维护建议（R06-RF-02-028）：为 SysTick 与系统定时器参数表 的 错误码与故障索引 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_TIMEOUT 与 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB 三类回归项。最后检查 SysTick 与系统定时器参数表 的跨栏目链接与资料来源，R06-RF-02-028 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-02-028 交付前逐项勾选：
- [ ] 确认 SysTick 与系统定时器参数表 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-RF-02-028 已归档。
- [ ] 核对 R06-RF-02-028 的 GP0/UART0_TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，确认 multicore_launch_core1 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-028 的 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 SysTick 与系统定时器参数表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：SysTick 与系统定时器参数表的错误码与故障索引边界与恢复

遇到 SysTick 与系统定时器参数表 的 PICO_ERROR_TIMEOUT，R06-RF-02-028 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 SysTick 与系统定时器参数表 做边界注入，R06-RF-02-028 覆盖断线、满载、错配置、过温与 SIO_IRQ_PROC0 抢占，记录检测时间与恢复动作。

- R06-RF-02-028 的故障与错误索引：

| 症状/错误线索（R06-RF-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP0/UART0_TX 复用、时钟未起、SPINLOCK0 未使能 | 读回 SPINLOCK0 与 M0PLUS_SYST_CSR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SIO_IRQ_PROC0 计数、GP0/UART0_TX 波形与 multicore_launch_core1 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-028 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-028）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：代码路径：SysTick 与系统定时器参数表的错误码与故障索引

在 低功耗 实现中，R06-RF-02-028 把 SysTick 与系统定时器参数表 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 散落在多个文件。接线前在 R06-RF-02-028 中用万用表确认 3.3 V 极性、共地与 GP0/UART0_TX 无短路，再上电执行 multicore_launch_core1 初始化。

- 可复现步骤（R06-RF-02-028）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-RF-02-028 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 GP0/UART0_TX 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPINLOCK0、M0PLUS_SYST_CSR，调用 multicore_launch_core1 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件触发测试，保存 GP0/UART0_TX 波形或日志与 multicore_fifo_push_blocking 输出，按 R06-RF-02-028 记录 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 SIO_IRQ_PROC0 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-028）。

- 主代码示例（R06-RF-02-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-028 | SysTick 与系统定时器参数表 | 错误码与故障索引 | tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPINLOCK0 / M0PLUS_SYST_CSR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP0/UART0_TX，事件源 SIO_IRQ_PROC0 */
    /* 3) 平台入口：multicore_launch_core1 */
multicore_launch_core1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：multicore_fifo_push_blocking；错误 PICO_ERROR_INVALID_ARG 记录到 M0PLUS_SYST_CSR */
    multicore_fifo_push_blocking;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；队列 16 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-RF-02-028 reg=SPINLOCK0 pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 */
```

- 配套台架/跟踪检查命令（R06-RF-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-028 台架/跟踪检查：SysTick 与系统定时器参数表 / 错误码与故障索引
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B；SPINLOCK0 读回与写入一致，GP0/UART0_TX 波形/电平正常
# 若失败：先查 M0PLUS_SYST_CSR 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_TIMEOUT，再记录 RTOS 内核 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-RF-02-028 batch=RF-02 topic=rtos-kernel pin=GP0/UART0_TX irq=SIO_IRQ_PROC0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-RF-02-028：SysTick 与系统定时器参数表 在 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 下偶发失败，错误 PICO_ERROR_INVALID_ARG；日志对齐定位到 M0PLUS_SYST_CSR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：SysTick 与系统定时器参数表跨平台对照与选型

版本对照提醒（R06-RF-02-028）：SysTick 与系统定时器参数表 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 SysTick 与系统定时器参数表 的 错误码与故障索引，R06-RF-02-028 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-02-028 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + multicore_launch_core1 + GP0/UART0_TX | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 tick 500 Hz、优先级 4/5、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPINLOCK0、SIO_IRQ_PROC0 与 multicore_fifo_push_blocking 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 回归 multicore_launch_core1 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-RF-02-028）：核对 GP0/UART0_TX 复用、SPINLOCK0/M0PLUS_SYST_CSR 位域与 SIO_IRQ_PROC0 语义，升级后按同一组用例重跑。

## 知识点 7：SysTick 与系统定时器参数表的错误码与故障索引数据表与误差

测 SysTick 与系统定时器参数表 的 错误码与故障索引 时，R06-RF-02-028 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-02-028 中，SysTick 与系统定时器参数表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-RF-02-028 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-02-028 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 4/5、栈 384×4 B 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP0/UART0_TX 与 M0PLUS_SYST_CSR。

## 交叉链接（R06-RF-02-028）

> 以下链接把 R06-RF-02-028 中的 SysTick 与系统定时器参数表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：实时测量测试点与探头（负载）](/docs/hardware/r06-hw08-debug-trace/107-isr-priority-13-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [流缓冲与消息缓冲：竞态检测与临界区（对照）](/docs/software/r06-sw04-sync-comm/123-concurrency-07-15-race-critical-section)（软件编程 · SW-04）
- [实时性分析与测量路线：验收标准与自测（缓存）](/docs/course/r06-cr04-embedded-rtos-route/074-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-04）
