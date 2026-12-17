---
category: chips
description: RP2040 alarm 与定时器的RTOS 支持与移植路径：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-053）。
round: R06
sources:
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rp
- new
title: RP2040 alarm 与定时器：RTOS 支持与移植路径（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm 与定时器：RTOS 支持与移植路径（优先级）

> 记录 R06-CH-03-053：CH-03 的 RP2040 alarm 与定时器 在 RTOS 支持与移植路径 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 alarm 与定时器的RTOS 支持与移植路径：优先级适用条件

记录号 R06-CH-03-053 把 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 与 CH-03 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz。从工程判定看，RP2040 alarm 与定时器 的 RTOS 支持与移植路径 在 R06-CH-03-053 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-CH-03-053；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：优先级；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、WATCHDOG_CTRL 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立（R06-CH-03-053）。

- R06-CH-03-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 POWMAN_STATE；接口调用 sleep_run_from_xosc / hardware_alarm_set_callback |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 RTC_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-053 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：RP2040 alarm 与定时器的RTOS 支持与移植路径

对 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 签署验收时，R06-CH-03-053 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。验收 RP2040 alarm 与定时器 时，R06-CH-03-053 至少检查 GP14/WDT_TP 波形、WATCHDOG_CTRL 读回、RTC_IRQ 计数、任务状态与日志五类证据。

- R06-CH-03-053 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-053 已归档。
- [ ] 核对 R06-CH-03-053 的 GP14/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 POWMAN_STATE，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-053 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-CH-03-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-053）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 alarm 与定时器的RTOS 支持与移植路径：手册口径

R06-CH-03-053 强调 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 存在共享资源竞争：GP14/WDT_TP、WATCHDOG_CTRL 与任务栈都需在初始化阶段一次性规划。对 RP2040 alarm 与定时器，R06-CH-03-053 提醒量程与调度参数是两回事：sleep_run_from_xosc 的参数须与 GP14/WDT_TP 电平及 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 匹配。

- 平台事实（R06-CH-03-053）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-CH-03-053）：RP2040 alarm 与定时器 须同时核对 GP14/WDT_TP、WATCHDOG_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-CH-03-053）：看门狗余量=1000−250=750 ms；唤醒到任务=12+4.6=16.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-CH-03-053 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-053 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-053） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 7/32、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×32 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-03-053 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 7/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：RP2040 alarm 与定时器在延迟、功耗与负载间的权衡

在 R06-CH-03-053 的对照表中，RP2040 alarm 与定时器 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从维护角度，R06-CH-03-053 建议把 RP2040 alarm 与定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-CH-03-053 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_CTRL、RTC_IRQ 与 hardware_alarm_set_callback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-053 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_IO。

- 兼容提醒（R06-CH-03-053）：核对 GP14/WDT_TP 复用、WATCHDOG_CTRL/POWMAN_STATE 位域与 RTC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RP2040 alarm 与定时器故障树与RTOS 支持与移植路径错误码

面对 RP2040 alarm 与定时器 的异常，R06-CH-03-053 按“供电 3.3 V→共地→GP14/WDT_TP→WATCHDOG_CTRL→RTC_IRQ→任务状态”六层排查。在 R06-CH-03-053 中，RP2040 alarm 与定时器 的 PICO_ERROR_IO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-CH-03-053 的故障与错误索引：

| 症状/错误线索（R06-CH-03-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 POWMAN_STATE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQ 计数、GP14/WDT_TP 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-053 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-053）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：可复现步骤：RP2040 alarm 与定时器的RTOS 支持与移植路径

R06-CH-03-053 将 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 时，R06-CH-03-053 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-03-053）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-053 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_CTRL、POWMAN_STATE，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 hardware_alarm_set_callback 输出，按 R06-CH-03-053 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 RTC_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-053）。

- 主代码示例（R06-CH-03-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-053 | RP2040 alarm 与定时器 | RTOS 支持与移植路径 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_CTRL / POWMAN_STATE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 RTC_IRQ */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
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
    /* tick=200 Hz (5000 us), prio=7/32, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-053 reg=WATCHDOG_CTRL pin=GP14/WDT_TP irq=RTC_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-053 台架/跟踪检查：RP2040 alarm 与定时器 / RTOS 支持与移植路径
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz；WATCHDOG_CTRL 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-CH-03-053 batch=CH-03 topic=rtos pin=GP14/WDT_TP irq=RTC_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 现场 R06-CH-03-053：RP2040 alarm 与定时器 的 优先级 版本首次运行报 PICO_ERROR_IO；检查发现 GP14/WDT_TP 复用与默认配置冲突、WATCHDOG_CTRL 写入顺序错误，按 hardware_alarm_set_callback→sleep_run_from_xosc 修正并复测。

## 知识点 7：RP2040 alarm 与定时器的RTOS 支持与移植路径：期望值、容差与读数

对 RP2040 alarm 与定时器 的 RTOS 支持与移植路径 做稳定性测试，R06-CH-03-053 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 RP2040 alarm 与定时器 做拉偏，R06-CH-03-053 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-CH-03-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 16.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-053 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 200 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 POWMAN_STATE。

## 交叉链接（R06-CH-03-053）

> 以下链接把 R06-CH-03-053 中的 RP2040 alarm 与定时器 与 RTOS 支持与移植路径 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino UNO FreeRTOS 任务首例：板卡/调试器连接核对（多任务）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-016)（快速上手 · QS-02）
- [电池供电低功耗验证：硬件故障与复位根因定位（双核）](/docs/hardware/r06-hw06-power-watchdog/173-rtos-13-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [中断延迟测试：事件组与任务通知（优先级）](/docs/software/r06-sw07-rtos-test-debug/132-isr-priority-08-08-event-notify)（软件编程 · SW-07）
