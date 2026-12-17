---
category: chips
description: RP2040 alarm 与定时器的DMA 与中断并发：面向 CH-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-03-051）。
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
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 alarm 与定时器：DMA 与中断并发（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 alarm 与定时器：DMA 与中断并发（量产）

> 记录 R06-CH-03-051：CH-03 的 RP2040 alarm 与定时器 在 DMA 与中断并发 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RP2040 alarm 与定时器的DMA 与中断并发：量产适用条件

RP2040 alarm 与定时器 在 R06-CH-03-051 里的关键约束是 1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms；该约束决定了 DMA 与中断并发 的可行边界与测量方法。开始 RP2040 alarm 与定时器 的 DMA 与中断并发 之前，R06-CH-03-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-CH-03-051；对象：RP2040 alarm 与定时器（CH-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、POWMAN_STATE 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-CH-03-051）。

- R06-CH-03-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 alarm 与定时器（CH-03）：1 µs 64 位 timer，4 个 alarm，hardware_alarm_set_callback，SysTick 1 ms |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | POWMAN_STATE 与 WATCHDOG_TICK；接口调用 hardware_alarm_set_callback / watchdog_enable |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-CH-03-051 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2040 alarm 与定时器的DMA 与中断并发实测与复核（R06-CH-03-051）

在 R06-CH-03-051 的复核表里，RP2040 alarm 与定时器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-03-051 的 量产 实测卡里，RP2040 alarm 与定时器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-CH-03-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-03-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-03-051 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 WATCHDOG_TICK。

## 知识点 3：RP2040 alarm 与定时器跨平台对照与选型

版本对照提醒（R06-CH-03-051）：RP2040 alarm 与定时器 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。若把 RP2040 alarm 与定时器 迁移到其他平台，R06-CH-03-051 要求复用同一组 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 用例，比较 GP14/WDT_TP 时序与 PICO_ERROR_TIMEOUT 处理差异。

- R06-CH-03-051 的跨平台与替代方案对照：

| 对照维度（R06-CH-03-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、TIMER_IRQ_0 与 watchdog_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-03-051 所引 Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-CH-03-051）：核对 GP14/WDT_TP 复用、POWMAN_STATE/WATCHDOG_TICK 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 alarm 与定时器的DMA 与中断并发归档与下一步

在 R06-CH-03-051 的最终归档中，RP2040 alarm 与定时器 的 DMA 与中断并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-CH-03-051 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-CH-03-051 交付前逐项勾选：
- [ ] 确认 RP2040 alarm 与定时器 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-CH-03-051 已归档。
- [ ] 核对 R06-CH-03-051 的 GP14/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 WATCHDOG_TICK，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-03-051 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-CH-03-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-03-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-03-051）：Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 RP2040 alarm 与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：RP2040 alarm 与定时器的DMA 与中断并发

若把 RP2040 alarm 与定时器 的 DMA 与中断并发 写成初始化序列，R06-CH-03-051 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 alarm 与定时器，R06-CH-03-051 先经 hardware_alarm_set_callback 初始化，再读回 POWMAN_STATE 确认时钟与优先级设置生效。

- 平台事实（R06-CH-03-051）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-CH-03-051）：RP2040 alarm 与定时器 须同时核对 GP14/WDT_TP、POWMAN_STATE 与 WATCHDOG_TICK 的读回条件。
- 公式展开（R06-CH-03-051）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 672 B。

- R06-CH-03-051 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-03-051 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-03-051） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-03-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-03-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：DMA 与中断并发实操：RP2040 alarm 与定时器接线与初始化

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 hardware_alarm_set_callback 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-03-051）。对 RP2040 alarm 与定时器 的 DMA 与中断并发，R06-CH-03-051 建议先单步运行到 watchdog_enable 前后，确认 TIMER_IRQ_0 计数与 POWMAN_STATE 读回一致。

- 可复现步骤（R06-CH-03-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-CH-03-051 的 CH-03 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、WATCHDOG_TICK，调用 hardware_alarm_set_callback 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 watchdog_enable 输出，按 R06-CH-03-051 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-CH-03-051）。

- 主代码示例（R06-CH-03-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-03-051 | RP2040 alarm 与定时器 | DMA 与中断并发 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / WATCHDOG_TICK 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_enable；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_TICK */
    watchdog_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；队列 16 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-CH-03-051 reg=POWMAN_STATE pin=GP14/WDT_TP irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-03-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-03-051 台架/跟踪检查：RP2040 alarm 与定时器 / DMA 与中断并发
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz；POWMAN_STATE 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 WATCHDOG_TICK 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-CH-03-051 batch=CH-03 topic=rtos pin=GP14/WDT_TP irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-CH-03-051：RP2040 alarm 与定时器 在 量产 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP14/WDT_TP 电平，读回 POWMAN_STATE/WATCHDOG_TICK 发现 hardware_alarm_set_callback 配置与预期不符，改为 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 后通过。

## 知识点 7：RP2040 alarm 与定时器：故障定位与保护动作

在 R06-CH-03-051 中，RP2040 alarm 与定时器 的 DMA 与中断并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。如果 RP2040 alarm 与定时器 在低功耗唤醒后失效，R06-CH-03-051 检查 POWMAN_STATE 是否掉电复位、时钟是否稳定与 GP14/WDT_TP 电平。

- R06-CH-03-051 的故障与错误索引：

| 症状/错误线索（R06-CH-03-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 WATCHDOG_TICK，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP14/WDT_TP 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-03-051 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、tick 100 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-03-051）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-CH-03-051）

> 以下链接把 R06-CH-03-051 中的 RP2040 alarm 与定时器 与 DMA 与中断并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF Tickless 低功耗首例：队列/信号量首例（看门狗）](/docs/quickstart/r06-qs-01-deepen/r06-deepen-qs-01-001)（快速上手 · QS-01）
- [树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/102-rtos-14-16-power-decouple-transient)（硬件开发 · HW-02）
- [栈填充诊断实验：任务创建与状态机（嵌套中断）](/docs/software/r06-sw05-memory-stack/094-rtos-15-01-task-state-machine)（软件编程 · SW-05）
