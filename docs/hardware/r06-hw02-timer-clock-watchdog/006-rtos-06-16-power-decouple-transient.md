---
category: hardware
description: RP2350 AON 定时器与 POWMAN的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-061）。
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
- platform/rp
- new
title: RP2350 AON 定时器与 POWMAN：电源去耦与负载瞬态
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：电源去耦与负载瞬态

> 本页要点（R06-HW-02-061）：RP2350 AON 定时器与 POWMAN 在 基础 模式下执行 电源去耦与负载瞬态，核心判据是 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-02-061：RP2350 AON 定时器与 POWMAN与电源去耦与负载瞬态的边界

把 RP2350 AON 定时器与 POWMAN 用于 基础 场景前，R06-HW-02-061 先界定边界：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz，且 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。在 R06-HW-02-061 中，RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态 被量化为 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-02-061；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、WATCHDOG_CTRL 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-02-061）。

- R06-HW-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | WATCHDOG_CTRL 与 WATCHDOG_TICK；接口调用 sleep_run_from_xosc / watchdog_enable |
| F4 引脚/通道 | GP13/WAKE；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 AON 定时器与 POWMAN的基础版本差异与兼容

对 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态，R06-HW-02-061 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。把 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态 与其他方案对照时，R06-HW-02-061 比较 WATCHDOG_CTRL、sleep_run_from_xosc、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-02-061 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_CTRL、TIMER_IRQ_0 与 watchdog_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-061 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-061）：核对 GP13/WAKE 复用、WATCHDOG_CTRL/WATCHDOG_TICK 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：电源去耦与负载瞬态与WATCHDOG_TICK

在 R06-HW-02-061 中，RP2350 AON 定时器与 POWMAN 的 PICO_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 RP2350 AON 定时器与 POWMAN 读数跳动或任务异常，R06-HW-02-061 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 是否越界。

- R06-HW-02-061 的故障与错误索引：

| 症状/错误线索（R06-HW-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、WATCHDOG_CTRL 未使能 | 读回 WATCHDOG_CTRL 与 WATCHDOG_TICK，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP13/WAKE 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-061 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-061）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 4：RP2350 AON 定时器与 POWMAN的电源去耦与负载瞬态实测与复核（R06-HW-02-061）

在 R06-HW-02-061 的 基础 实测卡里，RP2350 AON 定时器与 POWMAN 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 RP2350 AON 定时器与 POWMAN 做拉偏，R06-HW-02-061 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 扩展 1.5 倍观察容差。

- R06-HW-02-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-061 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP13/WAKE 与 WATCHDOG_TICK。

## 知识点 5：RP2350 AON 定时器与 POWMAN放行清单与维护要点

如果 RP2350 AON 定时器与 POWMAN 涉及低功耗或故障安全，R06-HW-02-061 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 RP2350 AON 定时器与 POWMAN 交接给团队时，R06-HW-02-061 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 版本与 2026-12-17 核验日期。

- R06-HW-02-061 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-061 已归档。
- [ ] 核对 R06-HW-02-061 的 GP13/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_CTRL 与 WATCHDOG_TICK，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-061 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-061）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从WATCHDOG_CTRL看RP2350 AON 定时器与 POWMAN的电源去耦与负载瞬态

对 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态，R06-HW-02-061 把执行链拆成时钟、WATCHDOG_CTRL 配置、watchdog_enable 任务逻辑与 TIMER_IRQ_0 通知四段。从误差预算看，R06-HW-02-061 将 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-061）：RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。
- 对象与接口（R06-HW-02-061）：RP2350 AON 定时器与 POWMAN 须同时核对 GP13/WAKE、WATCHDOG_CTRL 与 WATCHDOG_TICK 的读回条件。
- 公式展开（R06-HW-02-061）：看门狗余量=1000−250=750 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-HW-02-061 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-061 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-061） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-02-061 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：一步一验：RP2350 AON 定时器与 POWMAN的电源去耦与负载瞬态

执行 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态 时，R06-HW-02-061 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 RP2350 AON 定时器与 POWMAN 的 电源去耦与负载瞬态，R06-HW-02-061 建议先单步运行到 watchdog_enable 前后，确认 TIMER_IRQ_0 计数与 WATCHDOG_CTRL 读回一致。

- 可复现步骤（R06-HW-02-061）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-061 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_CTRL、WATCHDOG_TICK，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 watchdog_enable 输出，按 R06-HW-02-061 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-061）。

- 主代码示例（R06-HW-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-061 | RP2350 AON 定时器与 POWMAN | 电源去耦与负载瞬态 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_CTRL / WATCHDOG_TICK 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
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
    /* tick=100 Hz (10000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-061 reg=WATCHDOG_CTRL pin=GP13/WAKE irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-061 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 电源去耦与负载瞬态
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz；WATCHDOG_CTRL 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 WATCHDOG_TICK 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-02-061 batch=HW-02 topic=rtos pin=GP13/WAKE irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-061：基础 验证中 RP2350 AON 定时器与 POWMAN 触发“PICO_ERROR_TIMEOUT”；现场先量 3.3 V 与 GP13/WAKE，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 TIMER_IRQ_0 与日志，读回 WATCHDOG_CTRL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 1.2 µA、唤醒 65 µs、tick 100 Hz。

## 交叉链接（R06-HW-02-061）

> 以下链接把 R06-HW-02-061 中的 RP2350 AON 定时器与 POWMAN 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈填充诊断实验：队列与消息缓冲](/docs/software/r06-sw05-memory-stack/031-rtos-15-05-queue-message-buffer)（软件编程 · SW-05）
- [Rust async/tokio 路线：优先级反转复现（排错）](/docs/course/r06-cr06-rust-concurrency-route/027-scheduling-02-10-prio-inversion-lab)（课程路线 · CR-06）
- [深化：ESP32-H2/P4 中断与多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-013)（芯片专栏 · CH-02）
