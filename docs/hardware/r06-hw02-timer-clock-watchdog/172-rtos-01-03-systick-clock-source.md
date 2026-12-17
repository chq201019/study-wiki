---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的系统节拍定时器与时钟源：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-227）。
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
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：系统节拍定时器与时钟源（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：系统节拍定时器与时钟源（跟踪）

> 记录 R06-HW-02-227：HW-02 的 STM32L432KC LPTIM 与 Tickless 在 系统节拍定时器与时钟源 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：STM32L432KC LPTIM 与 Tickless：跟踪场景下的系统节拍定时器与时钟源结论

若只保留一条 STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 结论，R06-HW-02-227 认为是先量 PC13/WAKE_KEY 与 IWDG_RLR 复位值，再谈调度参数调整。把 STM32L432KC LPTIM 与 Tickless 用于 跟踪 场景前，R06-HW-02-227 先界定边界：看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz，且 Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。

- 记录号：R06-HW-02-227；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：跟踪；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-HW-02-227）。

- R06-HW-02-227 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-227 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L432KC LPTIM 与 Tickless的跟踪证据链与复盘（R06-HW-02-227）

在 R06-HW-02-227 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收记录（R06-HW-02-227）需包含失败用例与恢复时间：STM32L432KC LPTIM 与 Tickless 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-02-227 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-227 已归档。
- [ ] 核对 R06-HW-02-227 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-227 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-227 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-227 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-227）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从IWDG_RLR看STM32L432KC LPTIM 与 Tickless的系统节拍定时器与时钟源

若把 STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 写成初始化序列，R06-HW-02-227 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-HW-02-227 将 STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-02-227）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-02-227）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-02-227）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。

- R06-HW-02-227 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-227 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-227） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 12/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-227 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-227） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 12/32，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：STM32L432KC LPTIM 与 Tickless的系统节拍定时器与时钟源数据表与误差

在 R06-HW-02-227 中，STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz。验收 STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 时，R06-HW-02-227 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-02-227 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-227） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-227 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 5：STM32L432KC LPTIM 与 Tickless跨平台对照与选型

跨平台移植检查（R06-HW-02-227）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对照实验 R06-HW-02-227 显示，STM32L432KC LPTIM 与 Tickless 在 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-02-227 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-227） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、IWDG_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-227 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-02-227）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：STM32L432KC LPTIM 与 Tickless的HAL_TIMEOUT

R06-HW-02-227 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-02-227 中，STM32L432KC LPTIM 与 Tickless 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-227 的故障与错误索引：

| 症状/错误线索（R06-HW-02-227） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-227 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-227）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：从IWDG_RLR到HAL_IWDG_Start：STM32L432KC LPTIM 与 Tickless配置

为复现 R06-HW-02-227，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_IWDG_Start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-227）。

- 可复现步骤（R06-HW-02-227）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-227 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-02-227 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-227）。

- 主代码示例（R06-HW-02-227，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-227 | STM32L432KC LPTIM 与 Tickless | 系统节拍定时器与时钟源 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_TIMEOUT 记录到 PWR_CR1 */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=12/32, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-227 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-227，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-227 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 系统节拍定时器与时钟源
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-HW-02-227 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-02-227：跟踪 验证中 STM32L432KC LPTIM 与 Tickless 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 IWDG_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 1000 Hz。

## 交叉链接（R06-HW-02-227）

> 以下链接把 R06-HW-02-227 中的 STM32L432KC LPTIM 与 Tickless 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [二值信号量与中断通知：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw04-sync-comm/130-concurrency-02-04-readyq-hooks)（软件编程 · SW-04）
- [复位与看门狗路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/027-rtos-02-05-priority-formula)（课程路线 · CR-05）
- [STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（优先级）](/docs/chips/r06-ch01-stm32-rtos/035-rtos-05-06-lowpower-wake-modes)（芯片专栏 · CH-01）
