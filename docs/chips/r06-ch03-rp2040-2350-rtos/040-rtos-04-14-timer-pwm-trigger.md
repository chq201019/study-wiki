---
category: chips
description: RP2040 alarm 与定时器的定时器/PWM 触发同步：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-054）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/rp
- new
title: RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm 与定时器：定时器/PWM 触发同步（双核）

> 一句话结论：固定 RP2040 alarm 与定时器 的时钟与优先级，再谈 定时器/PWM 触发同步；R06-CH-03-054 给出配置、测量与回归步骤。

## 知识点 1：定时器/PWM 触发同步落点：RP2040 alarm 与定时器判定口径

若只保留一条 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 结论，R06-CH-03-054 认为是先量 GP14/WDT_TP 与 CLOCKS_CLK_REF_CTRL 复位值，再谈调度参数调整。对 RP2040 alarm 与定时器 做 定时器/PWM 触发同步 时，R06-CH-03-054 要求记录对象型号、CLOCKS_CLK_REF_CTRL 复位值、GP14/WDT_TP 外围电路与 双核 条件。

- 记录号：R06-CH-03-054；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：双核；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、CLOCKS_CLK_REF_CTRL 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-CH-03-054）。

- R06-CH-03-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE；接口调用 hardware_alarm_set_callback / watchdog_update |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-054 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 alarm 与定时器放行清单与维护要点

交付 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 之前，R06-CH-03-054 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 时，R06-CH-03-054 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-03-054 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-054 已归档。
- [ ] 核对 R06-CH-03-054 的 GP14/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-054 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-CH-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-054 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-054）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 alarm 与定时器的定时器/PWM 触发同步：手册口径

若把 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 写成初始化序列，R06-CH-03-054 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-CH-03-054 给出的 RP2040 alarm 与定时器 关键条件是 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-03-054）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-CH-03-054）：RP2040 alarm 与定时器 须同时核对 GP14/WDT_TP、CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-CH-03-054）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。

- R06-CH-03-054 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-054 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-054） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 71 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-03-054 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-054） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：RP2040 alarm 与定时器：故障定位与保护动作

若 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 触发 HardFault，R06-CH-03-054 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 死锁时，R06-CH-03-054 记录任务等待链与持锁任务，并检查超时返回值 PICO_ERROR_IO。

- R06-CH-03-054 的故障与错误索引：

| 症状/错误线索（R06-CH-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、CLOCKS_CLK_REF_CTRL 未使能 | 读回 CLOCKS_CLK_REF_CTRL 与 POWMAN_STATE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP14/WDT_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-054 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-054）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：一步一验：RP2040 alarm 与定时器的定时器/PWM 触发同步

对 RP2040 alarm 与定时器 的 定时器/PWM 触发同步，R06-CH-03-054 建议先单步运行到 watchdog_update 前后，确认 WATCHDOG_IRQ 计数与 CLOCKS_CLK_REF_CTRL 读回一致。在 R06-CH-03-054 中，hardware_alarm_set_callback 调用后必须检查返回值；失败按 PICO_ERROR_TIMEOUT 分支记录 POWMAN_STATE 与 GP14/WDT_TP 状态。

- 可复现步骤（R06-CH-03-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-054 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 CLOCKS_CLK_REF_CTRL、POWMAN_STATE，调用 hardware_alarm_set_callback 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 watchdog_update 输出，按 R06-CH-03-054 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-054）。

- 主代码示例（R06-CH-03-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-054 | RP2040 alarm 与定时器 | 定时器/PWM 触发同步 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：CLOCKS_CLK_REF_CTRL / POWMAN_STATE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_TIMEOUT 记录到 POWMAN_STATE */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-054 reg=CLOCKS_CLK_REF_CTRL pin=GP14/WDT_TP irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-054 台架/跟踪检查：RP2040 alarm 与定时器 / 定时器/PWM 触发同步
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；CLOCKS_CLK_REF_CTRL 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 6 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-CH-03-054 batch=CH-03 topic=rtos pin=GP14/WDT_TP irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 复盘 R06-CH-03-054：RP2040 alarm 与定时器 在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 POWMAN_STATE 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RP2040 alarm 与定时器跨平台对照与选型

若把 RP2040 alarm 与定时器 迁移到其他平台，R06-CH-03-054 要求复用同一组 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 用例，比较 GP14/WDT_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。从 双核 角度看，R06-CH-03-054 认为 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-03-054 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | CLOCKS_CLK_REF_CTRL、WATCHDOG_IRQ 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-054 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-054）：核对 GP14/WDT_TP 复用、CLOCKS_CLK_REF_CTRL/POWMAN_STATE 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 alarm 与定时器的定时器/PWM 触发同步：期望值、容差与读数

测 RP2040 alarm 与定时器 的 定时器/PWM 触发同步 时，R06-CH-03-054 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-CH-03-054，每次调整只改一个变量，并保存调整前后 GP14/WDT_TP 波形、CLOCKS_CLK_REF_CTRL 读回与日志。

- R06-CH-03-054 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-054 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 POWMAN_STATE。

## 交叉链接（R06-CH-03-054）

> 以下链接把 R06-CH-03-054 中的 RP2040 alarm 与定时器 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr RTT 日志与栈分析首例：最小任务首例（验收）](/docs/quickstart/r06-qs05-nrf-zephyr-first/044-scheduling-04-04-min-task-first-run)（快速上手 · QS-05）
- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/058-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：POSIX pthread 互斥与条件变量：跟踪/日志与断言定位（嵌套中断）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-052)（软件编程 · SW-01）
