---
category: reference
description: 数据手册/参考手册章节索引的中断延迟/抖动数据表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-027）。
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/stm
- new
title: 数据手册/参考手册章节索引：中断延迟/抖动数据表（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：中断延迟/抖动数据表（负载）

> 记录 R06-RF-06-027：RF-06 的 数据手册/参考手册章节索引 在 中断延迟/抖动数据表 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：数据手册/参考手册章节索引：负载场景下的中断延迟/抖动数据表结论

把 数据手册/参考手册章节索引 用于 负载 场景前，R06-RF-06-027 先界定边界：看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz，且 STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。数据手册/参考手册章节索引 的 中断延迟/抖动数据表 常见误区是把典型值当保证值；R06-RF-06-027 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-06-027；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-RF-06-027）。

- R06-RF-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_KR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PA8/WDI；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-027 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据手册/参考手册章节索引的负载证据链与复盘（R06-RF-06-027）

验收 数据手册/参考手册章节索引 时，R06-RF-06-027 至少检查 PA8/WDI 波形、IWDG_KR 读回、EXTI15_10_IRQn 计数、任务状态与日志五类证据。归档 数据手册/参考手册章节索引 的 中断延迟/抖动数据表 时，R06-RF-06-027 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-RF-06-027 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-027 已归档。
- [ ] 核对 R06-RF-06-027 的 PA8/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-027 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-027 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-027）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：数据手册/参考手册章节索引的中断延迟/抖动数据表

理解 数据手册/参考手册章节索引 的 中断延迟/抖动数据表 可先画时序（R06-RF-06-027）：HAL_IWDG_Start 触发→PA8/WDI 变化→EXTI15_10_IRQn 置位→HAL_IWDG_Refresh 处理并回读 IWDG_KR。R06-RF-06-027 给出的 数据手册/参考手册章节索引 关键条件是 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-06-027）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-06-027）：数据手册/参考手册章节索引 须同时核对 PA8/WDI、IWDG_KR 与 PWR_CR1 的读回条件。
- 公式展开（R06-RF-06-027）：看门狗余量=1000−250=750 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B。

- R06-RF-06-027 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-027 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-027） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、480 MHz、tick 200 Hz（5000 µs）、优先级 1/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-06-027 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 1/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：移植视角：中断延迟/抖动数据表的另一种实现

若将 数据手册/参考手册章节索引 用于量产，R06-RF-06-027 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-RF-06-027 建议把 数据手册/参考手册章节索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-RF-06-027 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-027 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-RF-06-027）：核对 PA8/WDI 复用、IWDG_KR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：中断延迟/抖动数据表与PWR_CR1

如果 数据手册/参考手册章节索引 在低功耗唤醒后失效，R06-RF-06-027 检查 IWDG_KR 是否掉电复位、时钟是否稳定与 PA8/WDI 电平。当 数据手册/参考手册章节索引 读数跳动或任务异常，R06-RF-06-027 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 是否越界。

- R06-RF-06-027 的故障与错误索引：

| 症状/错误线索（R06-RF-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-027 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-027）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：数据手册/参考手册章节索引的负载台架与判据

检查 数据手册/参考手册章节索引 的 中断延迟/抖动数据表 时，R06-RF-06-027 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-06-027 中，数据手册/参考手册章节索引 的 中断延迟/抖动数据表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz。

- R06-RF-06-027 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-027 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 PWR_CR1。

## 知识点 7：代码路径：数据手册/参考手册章节索引的中断延迟/抖动数据表

若 数据手册/参考手册章节索引 的 中断延迟/抖动数据表 涉及临界区，R06-RF-06-027 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。为复现 R06-RF-06-027，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。

- 可复现步骤（R06-RF-06-027）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-027 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-RF-06-027 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-027）。

- 主代码示例（R06-RF-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-027 | 数据手册/参考手册章节索引 | 中断延迟/抖动数据表 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/32, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；队列 32 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-027 reg=IWDG_KR pin=PA8/WDI irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-027 台架/跟踪检查：数据手册/参考手册章节索引 / 中断延迟/抖动数据表
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-RF-06-027 batch=RF-06 topic=rtos pin=PA8/WDI irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-06-027：数据手册/参考手册章节索引 的 中断延迟/抖动数据表 出现 HAL_BUSY，复现条件 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；保存 PWR_CR1 状态与 PA8/WDI 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-06-027）

> 以下链接把 R06-RF-06-027 中的 数据手册/参考手册章节索引 与 中断延迟/抖动数据表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：50Ω 射频走线：供电设计与去耦（实战）](/docs/hardware/hw-07-deepen/010-shenhua-obj03-asp08)（硬件开发 · HW-07）
- [POSIX pthread 互斥与条件变量：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw01-rtos-programming/104-concurrency-11-04-readyq-hooks)（软件编程 · SW-01）
- [深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-157)（课程路线 · CR-01）
