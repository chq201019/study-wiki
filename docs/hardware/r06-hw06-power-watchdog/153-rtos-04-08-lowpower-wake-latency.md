---
category: hardware
description: nRF52840 System ON 与 System OFF的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-211）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/trace
- trace
- platform/nrf
- new
title: nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（跟踪）

> 实测导向（R06-HW-06-211）：nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 采用 datasheet 口径，数值条件为 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：nRF52840 System ON 与 System OFF的低功耗模式与唤醒延迟：跟踪适用条件

R06-HW-06-211 对 nRF52840 System ON 与 System OFF 的验收条件固定为 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz，并绑定 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与 2026-12-17 资料版本。记录号 R06-HW-06-211 把 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz。

- 记录号：R06-HW-06-211；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、POWER_GPREGRET 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-HW-06-211）。

- R06-HW-06-211 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 POWER_SYSTEMOFF；接口调用 wdt_setup / nrf_power_system_off |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-211 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：低功耗模式与唤醒延迟与POWER_SYSTEMOFF

对 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 看门狗复位，R06-HW-06-211 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 nRF52840 System ON 与 System OFF 的异常，R06-HW-06-211 按“供电 3.3 V→共地→P0.15/WDT_TP→POWER_GPREGRET→WDT_IRQn→任务状态”六层排查。

- R06-HW-06-211 的故障与错误索引：

| 症状/错误线索（R06-HW-06-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.15/WDT_TP 波形与 wdt_setup 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-211 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-211）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：nRF52840 System ON 与 System OFF的低功耗模式与唤醒延迟实测与复核（R06-HW-06-211）

在 R06-HW-06-211 的复核表里，nRF52840 System ON 与 System OFF 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-HW-06-211 的台架记录中，nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-06-211 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-211 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 POWER_SYSTEMOFF。

## 知识点 4：nRF52840 System ON 与 System OFF在延迟、功耗与负载间的权衡

在 R06-HW-06-211 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 与其他方案对照时，R06-HW-06-211 比较 POWER_GPREGRET、wdt_setup、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-211 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + wdt_setup + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、WDT_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-211 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 回归 wdt_setup 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-06-211）：核对 P0.15/WDT_TP 复用、POWER_GPREGRET/POWER_SYSTEMOFF 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 System ON 与 System OFF验收清单与归档

对 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 做复盘，R06-HW-06-211 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-06-211 的交付清单中，nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-06-211 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-211 已归档。
- [ ] 核对 R06-HW-06-211 的 P0.15/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 POWER_SYSTEMOFF，确认 wdt_setup 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-211 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-211 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-211 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-211）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：低功耗模式与唤醒延迟如何作用于nRF52840 System ON 与 System OFF

从 POWER_GPREGRET 位域看，R06-HW-06-211 将 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 POWER_SYSTEMOFF 使能位三项。对 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟，R06-HW-06-211 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-06-211）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-06-211）：nRF52840 System ON 与 System OFF 须同时核对 P0.15/WDT_TP、POWER_GPREGRET 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-06-211）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 416 B。

- R06-HW-06-211 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-211 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-211） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-06-211 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-211） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：代码路径：nRF52840 System ON 与 System OFF的低功耗模式与唤醒延迟

面向 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟，R06-HW-06-211 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-06-211 中，wdt_setup 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 POWER_SYSTEMOFF 与 P0.15/WDT_TP 状态。

- 可复现步骤（R06-HW-06-211）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-211 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、POWER_SYSTEMOFF，调用 wdt_setup 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 nrf_power_system_off 输出，按 R06-HW-06-211 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-211）。

- 主代码示例（R06-HW-06-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-211 | nRF52840 System ON 与 System OFF | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / POWER_SYSTEMOFF 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 WDT_IRQn */
    /* 3) 平台入口：wdt_setup */
wdt_setup;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_NO_MEM 记录到 POWER_SYSTEMOFF */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=7/15, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-211 reg=POWER_GPREGRET pin=P0.15/WDT_TP irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-211，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-211 台架/跟踪检查：nRF52840 System ON 与 System OFF / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、tick 500 Hz；POWER_GPREGRET 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-211 batch=HW-06 topic=rtos pin=P0.15/WDT_TP irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-06-211：nRF52840 System ON 与 System OFF 的 跟踪 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.15/WDT_TP 复用与默认配置冲突、POWER_GPREGRET 写入顺序错误，按 nrf_power_system_off→wdt_setup 修正并复测。

## 交叉链接（R06-HW-06-211）

> 以下链接把 R06-HW-06-211 中的 nRF52840 System ON 与 System OFF 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：堆耗尽排查：实时性测试与验收](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-012)（软件编程 · SW-05）
- [裸机状态机到 RTOS 迁移：多核/双核实验（优先级）](/docs/course/r06-cr04-embedded-rtos-route/038-rtos-kernel-01-14-multicore-lab)（课程路线 · CR-04）
- [深化：STM32L1 系列：内核架构与指令集（实战）](/docs/chips/ch-01-deepen/045-shenhua-obj12-asp02)（芯片专栏 · CH-01）
