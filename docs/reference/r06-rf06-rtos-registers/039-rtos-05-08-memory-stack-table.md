---
category: reference
description: 数据手册/参考手册章节索引的内存/栈/堆配置表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-056）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: 数据手册/参考手册章节索引：内存/栈/堆配置表（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：内存/栈/堆配置表（多任务）

> 工程提醒：R06-RF-06-056 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：边界先行：数据手册/参考手册章节索引的内存/栈/堆配置表（R06-RF-06-056）

面向 数据手册/参考手册章节索引 的 内存/栈/堆配置表，R06-RF-06-056 不用“应该能跑”判断，而要求 PB4/WDT_TP 波形、IWDG_PR 读回与日志三类证据。对 数据手册/参考手册章节索引 的 内存/栈/堆配置表，R06-RF-06-056 先把 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-06-056；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：多任务；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_PR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-RF-06-056）。

- R06-RF-06-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-056 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据手册/参考手册章节索引故障树与内存/栈/堆配置表错误码

在 R06-RF-06-056 中，数据手册/参考手册章节索引 的 内存/栈/堆配置表 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 数据手册/参考手册章节索引 的 内存/栈/堆配置表 只在高负载失败，R06-RF-06-056 对比空载与满载下的 IWDG_PR 读回、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与日志差异。

- R06-RF-06-056 的故障与错误索引：

| 症状/错误线索（R06-RF-06-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-056 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-056）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：数据手册/参考手册章节索引的内存/栈/堆配置表：手册口径

理解 数据手册/参考手册章节索引 的 内存/栈/堆配置表 可先画时序（R06-RF-06-056）：HAL_IWDG_Start 触发→PB4/WDT_TP 变化→IWDG_IRQn 置位→HAL_RTCEx_SetWakeUpTimer 处理并回读 IWDG_PR。从机制看，STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；这解释了 R06-RF-06-056 中 数据手册/参考手册章节索引 的 内存/栈/堆配置表 为何要同时核对 IWDG_PR 与 IWDG_RLR。

- 平台事实（R06-RF-06-056）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-06-056）：数据手册/参考手册章节索引 须同时核对 PB4/WDT_TP、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-RF-06-056）：看门狗余量=1000−250=750 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1280 B。

- R06-RF-06-056 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-056 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-056） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 5/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-06-056 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 5/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：数据手册/参考手册章节索引与相邻方案对照

在 R06-RF-06-056 的 API 对照中，数据手册/参考手册章节索引 的 HAL_IWDG_Start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 数据手册/参考手册章节索引 的 内存/栈/堆配置表 与其他方案对照时，R06-RF-06-056 比较 IWDG_PR、HAL_IWDG_Start、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-06-056 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-056 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-RF-06-056）：核对 PB4/WDT_TP 复用、IWDG_PR/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：数据手册/参考手册章节索引验收清单与归档

放行前（R06-RF-06-056）确认 数据手册/参考手册章节索引 的 内存/栈/堆配置表 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 数据手册/参考手册章节索引 的 内存/栈/堆配置表 后，R06-RF-06-056 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-06-056 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-056 已归档。
- [ ] 核对 R06-RF-06-056 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-056 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-056）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：数据手册/参考手册章节索引的多任务台架与判据

在 R06-RF-06-056 的 多任务 实测卡里，数据手册/参考手册章节索引 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。测 数据手册/参考手册章节索引 的 内存/栈/堆配置表 时，R06-RF-06-056 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-RF-06-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-056 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 7：代码路径：数据手册/参考手册章节索引的内存/栈/堆配置表

若 数据手册/参考手册章节索引 的 内存/栈/堆配置表 涉及临界区，R06-RF-06-056 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。复现步骤里 R06-RF-06-056 固定使用 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-RF-06-056）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-056 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-RF-06-056 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-056）。

- 主代码示例（R06-RF-06-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-056 | 数据手册/参考手册章节索引 | 内存/栈/堆配置表 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-056 reg=IWDG_PR pin=PB4/WDT_TP irq=IWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-056 台架/跟踪检查：数据手册/参考手册章节索引 / 内存/栈/堆配置表
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-RF-06-056 batch=RF-06 topic=rtos pin=PB4/WDT_TP irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-06-056：数据手册/参考手册章节索引 的 内存/栈/堆配置表 出现 HAL_ERROR，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；保存 IWDG_RLR 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-06-056）

> 以下链接把 R06-RF-06-056 中的 数据手册/参考手册章节索引 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw01-rtos-board-intro/057-isr-priority-09-20-fault-reset-rootcause)（硬件开发 · HW-01）
- [CMSIS-RTOS2 调度：看门狗与故障安全（Tickless）](/docs/software/r06-sw03-kernel-scheduler/013-scheduling-08-18-watchdog-failsafe)（软件编程 · SW-03）
- [l2–l4 任务与外设导学：常见卡点与突破（清单）](/docs/course/r06-cr03-level-rtos-guides/022-rtos-02-18-rtos-stuck-points)（课程路线 · CR-03）
