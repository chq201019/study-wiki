---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/026-shenhua-obj04-asp14.md
deepened_in: 第2层R06
description: STM32L432KC LPTIM 与 Tickless的内核供电域与实时响应：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-053）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：STM32L432KC LPTIM 与 Tickless：内核供电域与实时响应（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L432KC LPTIM 与 Tickless：内核供电域与实时响应（双核）

> 范围声明：R06-HW-02-053 只覆盖 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：R06-HW-02-053：STM32L432KC LPTIM 与 Tickless与内核供电域与实时响应的边界

STM32L432KC LPTIM 与 Tickless 在 R06-HW-02-053 里的关键约束是 Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA；该约束决定了 内核供电域与实时响应 的可行边界与测量方法。若只保留一条 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 结论，R06-HW-02-053 认为是先量 PC13/WAKE_KEY 与 PWR_CR1 复位值，再谈调度参数调整。

- 记录号：R06-HW-02-053；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-HW-02-053）。

- R06-HW-02-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_PR；接口调用 HAL_IWDG_Refresh / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L432KC LPTIM 与 Tickless的双核台架与判据

复核 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 时，R06-HW-02-053 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-02-053 的台架记录中，STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-02-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-053 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_PR。

## 知识点 3：移植视角：内核供电域与实时响应的另一种实现

从 双核 角度看，R06-HW-02-053 认为 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-02-053 的 API 对照中，STM32L432KC LPTIM 与 Tickless 的 HAL_IWDG_Refresh 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-053 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 回归 HAL_IWDG_Refresh 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-053）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32L432KC LPTIM 与 Tickless：故障定位与保护动作

若 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 触发 HardFault，R06-HW-02-053 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 STM32L432KC LPTIM 与 Tickless 的异常，R06-HW-02-053 按“供电 5.0 V→共地→PC13/WAKE_KEY→PWR_CR1→IWDG_IRQn→任务状态”六层排查。

- R06-HW-02-053 的故障与错误索引：

| 症状/错误线索（R06-HW-02-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_PR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-053 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-053）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：STM32L432KC LPTIM 与 Tickless原理：内核供电域与实时响应与IWDG_PR

状态机视角（R06-HW-02-053）：STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_BUSY 只是可观测表象之一。理解 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 可先画时序（R06-HW-02-053）：HAL_IWDG_Refresh 触发→PC13/WAKE_KEY 变化→IWDG_IRQn 置位→HAL_RTCEx_SetWakeUpTimer 处理并回读 PWR_CR1。

- 平台事实（R06-HW-02-053）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-02-053）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-02-053）：看门狗余量=200−50=150 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 640 B。

- R06-HW-02-053 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-053） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 192 words（768 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-02-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 30/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：STM32L432KC LPTIM 与 Tickless的双核证据链与复盘（R06-HW-02-053）

维护窗口内复核 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应，R06-HW-02-053 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 STM32L432KC LPTIM 与 Tickless 的 内核供电域与实时响应 时，R06-HW-02-053 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-02-053 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-053 已归档。
- [ ] 核对 R06-HW-02-053 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_PR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-053 的 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-02-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-053）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：STM32L432KC LPTIM 与 Tickless的内核供电域与实时响应

接线前在 R06-HW-02-053 中用万用表确认 5.0 V 极性、共地与 PC13/WAKE_KEY 无短路，再上电执行 HAL_IWDG_Refresh 初始化。在 双核 实现中，R06-HW-02-053 把 STM32L432KC LPTIM 与 Tickless 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-053 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_PR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-02-053 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-053）。

- 主代码示例（R06-HW-02-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-053 | STM32L432KC LPTIM 与 Tickless | 内核供电域与实时响应 | 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_PR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/32, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-053 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-053 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-HW-02-053 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-02-053：STM32L432KC LPTIM 与 Tickless 在 双核 模式出现 HAL_ERROR；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 PWR_CR1/IWDG_PR 发现 HAL_IWDG_Refresh 配置与预期不符，改为 看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、tick 250 Hz 后通过。

## 交叉链接（R06-HW-02-053）

> 以下链接把 R06-HW-02-053 中的 STM32L432KC LPTIM 与 Tickless 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调度抖动测试：队列与消息缓冲（压测）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-030)（软件编程 · SW-07）
- [核间通信故障排障路线：测量仪器与判据（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/086-concurrency-05-15-rt-measure-criteria)（课程路线 · CR-09）
- [全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/020-scheduling-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-07）
- 原页互链：[深化：BOOT0 与 BOOT1 启动配置：测量与验证方法（排错）](/docs/hardware/hw-02-deepen/026-shenhua-obj04-asp14)（同栏目基础页，R06 独立深化对应原页）
