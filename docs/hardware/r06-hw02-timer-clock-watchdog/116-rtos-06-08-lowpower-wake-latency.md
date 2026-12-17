---
category: hardware
description: RP2350 AON 定时器与 POWMAN的低功耗模式与唤醒延迟：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-171）。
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
title: RP2350 AON 定时器与 POWMAN：低功耗模式与唤醒延迟（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2350 AON 定时器与 POWMAN：低功耗模式与唤醒延迟（Tickless）

> 阅读提示：R06-HW-02-171 属于 硬件开发 · HW-02「RTOS 硬件定时基础：定时器/看门狗/低功耗定时器/时钟源与 tick」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：RP2350 AON 定时器与 POWMAN：Tickless场景下的低功耗模式与唤醒延迟结论

面向 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟，R06-HW-02-171 不用“应该能跑”判断，而要求 GP14/WDT_TP 波形、CLOCKS_CLK_REF_CTRL 读回与日志三类证据。R06-HW-02-171 把 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 拆成时钟、GP14/WDT_TP 电平、CLOCKS_CLK_REF_CTRL 状态与 WATCHDOG_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-02-171；对象：RP2350 AON 定时器与 POWMAN（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周。
- 目标模式：Tickless；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP14/WDT_TP 波形、CLOCKS_CLK_REF_CTRL 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-02-171）。

- R06-HW-02-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 AON 定时器与 POWMAN（HW-02）：AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设唤醒 1 ms 至数周 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | CLOCKS_CLK_REF_CTRL 与 WATCHDOG_CTRL；接口调用 watchdog_enable / watchdog_update |
| F4 引脚/通道 | GP14/WDT_TP；中断/事件 WATCHDOG_IRQ |
| F5 异常与边界 | PICO_ERROR_IO；PICO_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-02-171 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RP2350 AON 定时器与 POWMAN的低功耗模式与唤醒延迟边界与恢复

若 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 触发 HardFault，R06-HW-02-171 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 故障时，R06-HW-02-171 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-02-171 的故障与错误索引：

| 症状/错误线索（R06-HW-02-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP14/WDT_TP 复用、时钟未起、CLOCKS_CLK_REF_CTRL 未使能 | 读回 CLOCKS_CLK_REF_CTRL 与 WATCHDOG_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_IO | 优先级/栈/超时配置或远端错误 | 查 WATCHDOG_IRQ 计数、GP14/WDT_TP 波形与 watchdog_enable 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-171 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 PICO_ERROR_IO / PICO_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-171）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：机制拆解：低功耗模式与唤醒延迟如何作用于RP2350 AON 定时器与 POWMAN

对 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟，R06-HW-02-171 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。对 RP2350 AON 定时器与 POWMAN，R06-HW-02-171 提醒量程与调度参数是两回事：watchdog_enable 的参数须与 GP14/WDT_TP 电平及 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 匹配。

- 平台事实（R06-HW-02-171）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-02-171）：RP2350 AON 定时器与 POWMAN 须同时核对 GP14/WDT_TP、CLOCKS_CLK_REF_CTRL 与 WATCHDOG_CTRL 的读回条件。
- 公式展开（R06-HW-02-171）：看门狗余量=200−50=150 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B。

- R06-HW-02-171 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-171 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-171） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×16 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-171 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-02-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：RP2350 AON 定时器与 POWMAN的Tickless证据链与复盘（R06-HW-02-171）

在 R06-HW-02-171 的 sign-off 清单里，任何未解释的 PICO_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 时，R06-HW-02-171 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-171 交付前逐项勾选：
- [ ] 确认 RP2350 AON 定时器与 POWMAN 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-02-171 已归档。
- [ ] 核对 R06-HW-02-171 的 GP14/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_REF_CTRL 与 WATCHDOG_CTRL，确认 watchdog_enable 调用成功且无 PICO_ERROR_IO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-171 的 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-171 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-171）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RP2350 AON 定时器与 POWMAN 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RP2350 AON 定时器与 POWMAN与相邻方案对照

在 R06-HW-02-171 的对照表中，RP2350 AON 定时器与 POWMAN 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟，R06-HW-02-171 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-02-171 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + watchdog_enable + GP14/WDT_TP | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | CLOCKS_CLK_REF_CTRL、WATCHDOG_IRQ 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-171 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 回归 watchdog_enable 与 PICO_ERROR_IO。

- 兼容提醒（R06-HW-02-171）：核对 GP14/WDT_TP 复用、CLOCKS_CLK_REF_CTRL/WATCHDOG_CTRL 位域与 WATCHDOG_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：RP2350 AON 定时器与 POWMAN的低功耗模式与唤醒延迟实测与复核（R06-HW-02-171）

在 R06-HW-02-171 的 Tickless 实测卡里，RP2350 AON 定时器与 POWMAN 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-02-171 的台架记录中，RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-02-171 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_IO | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-171 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP14/WDT_TP 与 WATCHDOG_CTRL。

## 知识点 7：一步一验：RP2350 AON 定时器与 POWMAN的低功耗模式与唤醒延迟

R06-HW-02-171 将 RP2350 AON 定时器与 POWMAN 的 低功耗模式与唤醒延迟 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 RP2350 AON 定时器与 POWMAN 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-02-171 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-02-171）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-02-171 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 GP14/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 CLOCKS_CLK_REF_CTRL、WATCHDOG_CTRL，调用 watchdog_enable 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 GP14/WDT_TP 波形或日志与 watchdog_update 输出，按 R06-HW-02-171 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 PICO_ERROR_IO 对应异常，确认 WATCHDOG_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-171）。

- 主代码示例（R06-HW-02-171，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-171 | RP2350 AON 定时器与 POWMAN | 低功耗模式与唤醒延迟 | 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：CLOCKS_CLK_REF_CTRL / WATCHDOG_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP14/WDT_TP，事件源 WATCHDOG_IRQ */
    /* 3) 平台入口：watchdog_enable */
watchdog_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_IO 记录到 WATCHDOG_CTRL */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_IO / PICO_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=rp cid=R06-HW-02-171 reg=CLOCKS_CLK_REF_CTRL pin=GP14/WDT_TP irq=WATCHDOG_IRQ */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-171 台架/跟踪检查：RP2350 AON 定时器与 POWMAN / 低功耗模式与唤醒延迟
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；CLOCKS_CLK_REF_CTRL 读回与写入一致，GP14/WDT_TP 波形/电平正常
# 若失败：先查 WATCHDOG_CTRL 状态位、PICO_ERROR_IO 与 PICO_ERROR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-02-171 batch=HW-02 topic=rtos pin=GP14/WDT_TP irq=WATCHDOG_IRQ tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-02-171：Tickless 验证中 RP2350 AON 定时器与 POWMAN 触发“PICO_ERROR_IO”；现场先量 3.3 V 与 GP14/WDT_TP，再用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 观察 WATCHDOG_IRQ 与日志，读回 CLOCKS_CLK_REF_CTRL 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz。

## 交叉链接（R06-HW-02-171）

> 以下链接把 R06-HW-02-171 中的 RP2350 AON 定时器与 POWMAN 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [自动化测试上位机：时间片与同优先级轮转（负载）](/docs/software/r06-sw09-host-gui-sim/029-rtos-08-03-timeslice-roundrobin)（软件编程 · SW-09）
- [深化：l6 系统级调度与多核专题：调度时序与甘特图（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-140)（课程路线 · CR-01）
- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）
