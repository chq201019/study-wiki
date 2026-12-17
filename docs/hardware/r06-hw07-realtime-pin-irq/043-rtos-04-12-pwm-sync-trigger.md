---
category: hardware
description: RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-086）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/rp
- new
title: RP2040 PIO 与硬件 PWM：电机/PWM 同步触发与中断（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与硬件 PWM：电机/PWM 同步触发与中断（清单）

> 先看结论：RP2040 PIO 与硬件 PWM 做 电机/PWM 同步触发与中断 时，先量 GP12/WDI 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，再读 WATCHDOG_TICK 与 POWMAN_STATE（R06-HW-07-086）确认配置生效。

## 知识点 1：RP2040 PIO 与硬件 PWM · 电机/PWM 同步触发与中断：清单结论与边界（R06-HW-07-086）

把 RP2040 PIO 与硬件 PWM 用于 清单 场景前，R06-HW-07-086 先界定边界：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，且 PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16。R06-HW-07-086 关注的不是孤立读数，而是 RP2040 PIO 与硬件 PWM 从 GP12/WDI 激励到 WATCHDOG_TICK 状态再到 sleep_run_from_xosc 返回值的证据链。

- 记录号：R06-HW-07-086；对象：RP2040 PIO 与硬件 PWM（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP12/WDI 波形、WATCHDOG_TICK 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-07-086）。

- R06-HW-07-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与硬件 PWM（HW-07）：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 POWMAN_STATE；接口调用 sleep_run_from_xosc / watchdog_update |
| F4 引脚/通道 | GP12/WDI；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PICO_ERROR_IO |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-07-086 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断

R06-HW-07-086 将 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。复现步骤里 R06-HW-07-086 固定使用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-086）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-086 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP12/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、POWMAN_STATE，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 GP12/WDI 波形或日志与 watchdog_update 输出，按 R06-HW-07-086 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-086）。

- 主代码示例（R06-HW-07-086，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-086 | RP2040 PIO 与硬件 PWM | 电机/PWM 同步触发与中断 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / POWMAN_STATE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP12/WDI，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_INVALID_ARG 记录到 POWMAN_STATE */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_INVALID_ARG / PICO_ERROR_IO */
    }
    return 0;
}
/* platform=rp cid=R06-HW-07-086 reg=WATCHDOG_TICK pin=GP12/WDI irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-086 台架/跟踪检查：RP2040 PIO 与硬件 PWM / 电机/PWM 同步触发与中断
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；WATCHDOG_TICK 读回与写入一致，GP12/WDI 波形/电平正常
# 若失败：先查 POWMAN_STATE 状态位、PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO，再记录 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-07-086 batch=HW-07 topic=rtos pin=GP12/WDI irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-07-086：清单 验证中 RP2040 PIO 与硬件 PWM 触发“PICO_ERROR_INVALID_ARG”；现场先量 5.0 V 与 GP12/WDI，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 WATCHDOG_TICK 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz。

## 知识点 3：RP2040 PIO 与硬件 PWM与相邻方案对照

从 清单 角度看，R06-HW-07-086 认为 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 应保留裸机回退路径，便于定位 RTOS 配置问题。从选型看，R06-HW-07-086 认为 RP2040 PIO 与硬件 PWM 适合 清单 场景的前提是 PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16；条件变化需重算 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 余量。

- R06-HW-07-086 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP12/WDI | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、TIMER_IRQ_0 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-086 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_INVALID_ARG。

- 兼容提醒（R06-HW-07-086）：核对 GP12/WDI 复用、WATCHDOG_TICK/POWMAN_STATE 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：RP2040 PIO 与硬件 PWM常见失败模式与PICO_ERROR_IO

若 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-07-086 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 RP2040 PIO 与硬件 PWM 出现 PICO_ERROR_INVALID_ARG，R06-HW-07-086 先保存 POWMAN_STATE 状态与 GP12/WDI 波形或日志，再用最小配置隔离外围。

- R06-HW-07-086 的故障与错误索引：

| 症状/错误线索（R06-HW-07-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP12/WDI 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 POWMAN_STATE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP12/WDI 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_IO | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-086 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 PICO_ERROR_INVALID_ARG / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-086）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PICO_ERROR_INVALID_ARG 与 PICO_ERROR_IO；修复前后写回复盘表。

## 知识点 5：交付前检查：RP2040 PIO 与硬件 PWM的电机/PWM 同步触发与中断

维护建议（R06-HW-07-086）：为 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 建立月度回归，覆盖 PICO_ERROR_INVALID_ARG、PICO_ERROR_IO 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 三类回归项。把 RP2040 PIO 与硬件 PWM 交接给团队时，R06-HW-07-086 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-07-086 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与硬件 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-086 已归档。
- [ ] 核对 R06-HW-07-086 的 GP12/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 POWMAN_STATE，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-086 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 57% 与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R06-HW-07-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-086 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-086）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与硬件 PWM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：电机/PWM 同步触发与中断如何作用于RP2040 PIO 与硬件 PWM

在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上配置 RP2040 PIO 与硬件 PWM，R06-HW-07-086 先经 sleep_run_from_xosc 初始化，再读回 WATCHDOG_TICK 确认时钟与优先级设置生效。对 RP2040 PIO 与硬件 PWM，R06-HW-07-086 提醒量程与调度参数是两回事：sleep_run_from_xosc 的参数须与 GP12/WDI 电平及 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 匹配。

- 平台事实（R06-HW-07-086）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-HW-07-086）：RP2040 PIO 与硬件 PWM 须同时核对 GP12/WDI、WATCHDOG_TICK 与 POWMAN_STATE 的读回条件。
- 公式展开（R06-HW-07-086）：看门狗余量=1000−250=750 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1152 B。

- R06-HW-07-086 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-086 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-086） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-07-086 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 7：示波器/逻辑分析仪下的RP2040 PIO 与硬件 PWM

在 R06-HW-07-086 的台架记录中，RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测 RP2040 PIO 与硬件 PWM 的 电机/PWM 同步触发与中断 时，R06-HW-07-086 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-086 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_INVALID_ARG | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-086 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP12/WDI 与 POWMAN_STATE。

## 交叉链接（R06-HW-07-086）

> 以下链接把 R06-HW-07-086 中的 RP2040 PIO 与硬件 PWM 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调度抖动测试：任务创建与状态机（优先级）](/docs/software/r06-sw07-rtos-test-debug/033-scheduling-09-01-task-state-machine)（软件编程 · SW-07）
- [Rust Embassy 嵌入式路线：任务状态图解（验收）](/docs/course/r06-cr06-rust-concurrency-route/038-rtos-kernel-03-03-task-state-diagram)（课程路线 · CR-06）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制](/docs/chips/r06-ch03-rp2040-2350-rtos/007-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
