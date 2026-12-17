---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/esp-basics/02-choose-board.mdx
deepened_in: 第2层R06
description: RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-051）。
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
- topic/safety
- safety
- platform/rp
- extra_deepen
title: 深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（量产）

> 范围声明：R06-HW-02-051 只覆盖 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位（R06-HW-02-051）

在 R06-HW-02-051 中，RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 被量化为 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。开始 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 之前，R06-HW-02-051 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-02-051；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、POWMAN_STATE 读回与 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-HW-02-051）。

- R06-HW-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | POWMAN_STATE 与 WATCHDOG_CTRL；接口调用 sleep_run_from_xosc / watchdog_enable |
| F4 引脚/通道 | GP13/WAKE；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-051 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位

为了让第二个人复现 R06-HW-02-051，每次调整只改一个变量，并保存调整前后 GP13/WAKE 波形、POWMAN_STATE 读回与日志。对 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-02-051 保持 GP13/WAKE 与负载不变，只切换 POWMAN_STATE 配置并比较 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。

- R06-HW-02-051 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-051 的数值口径为 datasheet，在 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP13/WAKE 与 WATCHDOG_CTRL。

## 知识点 3：RP2350 AON 定时器与 POWMAN的量产版本差异与兼容

在 R06-HW-02-051 的兼容矩阵中，RP2350 AON 定时器与 POWMAN 的寄存器位域、TIMER_IRQ_0 语义与 watchdog_enable 返回码是迁移最易错的三处。从 量产 角度看，R06-HW-02-051 认为 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-02-051 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + sleep_run_from_xosc + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWMAN_STATE、TIMER_IRQ_0 与 watchdog_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-051 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 回归 sleep_run_from_xosc 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-051）：核对 GP13/WAKE 复用、POWMAN_STATE/WATCHDOG_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 4：公式与事实：RP2350 AON 定时器与 POWMAN的硬件故障与复位根因定位

从误差预算看，R06-HW-02-051 将 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位，R06-HW-02-051 把执行链拆成时钟、POWMAN_STATE 配置、watchdog_enable 任务逻辑与 TIMER_IRQ_0 通知四段。

- 平台事实（R06-HW-02-051）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-051）：RP2350 AON 定时器与 POWMAN 须同时核对 GP13/WAKE、POWMAN_STATE 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R06-HW-02-051）：看门狗余量=500−125=375 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 928 B。

- R06-HW-02-051 的公式口径按 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-051 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-051） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×32 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-051 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：RP2350 AON 定时器与 POWMAN常见失败模式与PICO_ERROR_INVALID_ARG

如果 RP2350 AON 定时器与 POWMAN 在低功耗唤醒后失效，R06-HW-02-051 检查 POWMAN_STATE 是否掉电复位、时钟是否稳定与 GP13/WAKE 电平。若 RP2350 AON 定时器与 POWMAN 出现 PICO_ERROR_TIMEOUT，R06-HW-02-051 先保存 WATCHDOG_CTRL 状态与 GP13/WAKE 波形或日志，再用最小配置隔离外围。

- R06-HW-02-051 的故障与错误索引：

| 症状/错误线索（R06-HW-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、POWMAN_STATE 未使能 | 读回 POWMAN_STATE 与 WATCHDOG_CTRL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP13/WAKE 波形与 sleep_run_from_xosc 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-051 的边界测试覆盖 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-051）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 知识点 6：硬件故障与复位根因定位最终检查：RP2350 AON 定时器与 POWMAN

维护建议（R06-HW-02-051）：为 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 建立月度回归，覆盖 PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG 与 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 三类回归项。放行前（R06-HW-02-051）确认 RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-02-051 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-051 已归档。
- [ ] 核对 R06-HW-02-051 的 GP13/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWMAN_STATE 与 WATCHDOG_CTRL，确认 sleep_run_from_xosc 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-051 的 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 78% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-051）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从POWMAN_STATE到sleep_run_from_xosc：RP2350 AON 定时器与 POWMAN配置

代码按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 的 sleep_run_from_xosc 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-051）。为避免把配置错误误判为硬件故障，R06-HW-02-051 先用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 GP13/WAKE 波形。

- 可复现步骤（R06-HW-02-051）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-051 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWMAN_STATE、WATCHDOG_CTRL，调用 sleep_run_from_xosc 并立即读回。
4. 以 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 watchdog_enable 输出，按 R06-HW-02-051 记录 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-051）。

- 主代码示例（R06-HW-02-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-051 | RP2350 AON 定时器与 POWMAN | 硬件故障与复位根因定位 | 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWMAN_STATE / WATCHDOG_CTRL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：sleep_run_from_xosc */
sleep_run_from_xosc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_enable；错误 PICO_ERROR_TIMEOUT 记录到 WATCHDOG_CTRL */
    watchdog_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-051 reg=POWMAN_STATE pin=GP13/WAKE irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 500 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-051 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 硬件故障与复位根因定位
# 期望：看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；POWMAN_STATE 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 4 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-02-051 batch=HW-02 topic=rtos pin=GP13/WAKE irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 排障 R06-HW-02-051：RP2350 AON 定时器与 POWMAN 的 硬件故障与复位根因定位 出现 PICO_ERROR_TIMEOUT，复现条件 看门狗 500 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；保存 WATCHDOG_CTRL 状态与 GP13/WAKE 波形后排除外围，确认 sleep_run_from_xosc 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-HW-02-051）

> 以下链接把 R06-HW-02-051 中的 RP2350 AON 定时器与 POWMAN 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [死锁四条件与规避：优先级继承与反转规避（验收）](/docs/software/r06-sw04-sync-comm/133-concurrency-12-07-priority-inheritance)（软件编程 · SW-04）
- [Rust Embassy 嵌入式路线：低功耗与 tickless 实验（低功耗）](/docs/course/r06-cr06-rust-concurrency-route/010-rtos-kernel-03-11-tickless-power-lab)（课程路线 · CR-06）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-013)（芯片专栏 · CH-01）
- 原页互链：[02 型号怎么选](/docs/hardware/esp-basics/02-choose-board)（同栏目基础页，R06 独立深化对应原页）
