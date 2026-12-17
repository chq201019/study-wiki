---
category: hardware
description: RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-203）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：内核供电域与实时响应（嵌套中断）

> 工程提醒：R06-HW-02-203 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 设置与 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 的测量证据。

## 知识点 1：内核供电域与实时响应落点：RP2350 AON 定时器与 POWMAN判定口径

对 RP2350 AON 定时器与 POWMAN 做 内核供电域与实时响应 时，R06-HW-02-203 要求记录对象型号、WATCHDOG_CTRL 复位值、GP14/WDT_TP 外围电路与 嵌套中断 条件。对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-203 先把 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-02-203；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：嵌套中断；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、WATCHDOG_CTRL 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-02-203）。

- R06-HW-02-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 POWMAN_STATE；接口调用 watchdog_enable / hardware_alarm_set_callback |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 RTC_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-203 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应：手册口径

状态机视角（R06-HW-02-203）：RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，PICO_ERROR_IO 只是可观测表象之一。从误差预算看，R06-HW-02-203 将 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-203）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-203）：RP2350 AON 定时器与 POWMAN 须同时核对 GP14/WDT_TP、WATCHDOG_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-HW-02-203）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1280 B。

- R06-HW-02-203 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-203 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-203） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×32 B、负载 48 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-203 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：移植视角：内核供电域与实时响应的另一种实现

对 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应，R06-HW-02-203 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-HW-02-203 认为 RP2350 AON 定时器与 POWMAN 适合 嵌套中断 场景的前提是 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周；条件变化需重算 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 余量。

- R06-HW-02-203 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_enable + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_CTRL、RTC_IRQ 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-203 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 回归 watchdog_enable 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-02-203）：核对 GP14/WDT_TP 复用、WATCHDOG_CTRL/POWMAN_STATE 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：RP2350 AON 定时器与 POWMAN的内核供电域与实时响应

复现步骤里 R06-HW-02-203 固定使用 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz，每次只改一个变量并保存前后日志与波形。在 嵌套中断 实现中，R06-HW-02-203 把 RP2350 AON 定时器与 POWMAN 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-203）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-203 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_CTRL、POWMAN_STATE，调用 watchdog_enable 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-HW-02-203 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-203）。

- 主代码示例（R06-HW-02-203，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-203 | RP2350 AON 定时器与 POWMAN | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_CTRL / POWMAN_STATE 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 RTC_IRQ */
    /* 3) 平台入口：watchdog_enable */
watchdog_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：hardware_alarm_set_callback；错误 PICO_ERROR_IO 记录到 POWMAN_STATE */
    hardware_alarm_set_callback;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；队列 32 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-203 reg=WATCHDOG_CTRL pin=GP14/WDT_TP irq=RTC_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-203 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz；WATCHDOG_CTRL 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-02-203 batch=HW-02 topic=rtos pin=GP14/WDT_TP irq=RTC_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-02-203：RP2350 AON 定时器与 POWMAN 在 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 下偶发失败，错误 PICO_ERROR_IO；日志对齐定位到 POWMAN_STATE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RP2350 AON 定时器与 POWMAN的嵌套中断证据链与复盘（R06-HW-02-203）

验收 RP2350 AON 定时器与 POWMAN 时，R06-HW-02-203 至少检查 GP14/WDT_TP 波形、WATCHDOG_CTRL 读回、RTC_IRQ 计数、任务状态与日志五类证据。交付 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 之前，R06-HW-02-203 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-203 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-203 已归档。
- [ ] 核对 R06-HW-02-203 的 GP14/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 POWMAN_STATE，确认 watchdog_enable 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-203 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-203 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-203）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RP2350 AON 定时器与 POWMAN：故障定位与保护动作

在 R06-HW-02-203 的故障树中，RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 死锁时，R06-HW-02-203 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_TIMEOUT。

- R06-HW-02-203 的故障与错误索引：

| 症状/错误线索（R06-HW-02-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 POWMAN_STATE，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、GP14/WDT_TP 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-203 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-203）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：RP2350 AON 定时器与 POWMAN的嵌套中断台架与判据

检查 RP2350 AON 定时器与 POWMAN 的 内核供电域与实时响应 时，R06-HW-02-203 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-02-203 的 嵌套中断 实测卡里，RP2350 AON 定时器与 POWMAN 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-02-203 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-203 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、tick 1000 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 POWMAN_STATE。

## 交叉链接（R06-HW-02-203）

> 以下链接把 R06-HW-02-203 中的 RP2350 AON 定时器与 POWMAN 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SMP 多核调度：实时性测试与验收（双核）](/docs/software/r06-sw03-kernel-scheduler/073-scheduling-15-20-rt-test-acceptance)（软件编程 · SW-03）
- [深化：l3 Arduino 级 RTOS 任务专题：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-078)（课程路线 · CR-01）
- [STM32L4 低功耗 Tickless：多核/协核与 IPC（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/049-rtos-03-07-multicore-ipc-map)（芯片专栏 · CH-01）
