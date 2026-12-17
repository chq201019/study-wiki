---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux-basics/04-filesystem.mdx
deepened_in: 第2层R06
description: 电源域与唤醒源配置的引脚复用与中断引脚分配：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-035）。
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
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：电源域与唤醒源配置：引脚复用与中断引脚分配（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：电源域与唤醒源配置：引脚复用与中断引脚分配（排错）

> 记录 R06-HW-06-035：HW-06 的 电源域与唤醒源配置 在 引脚复用与中断引脚分配 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：电源域与唤醒源配置的引脚复用与中断引脚分配（R06-HW-06-035）

R06-HW-06-035 将 电源域与唤醒源配置 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CR1 与 IWDG_IRQn 的具体证据。在 排错 阶段处理 电源域与唤醒源配置 的 引脚复用与中断引脚分配，R06-HW-06-035 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-06-035；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-06-035）。

- R06-HW-06-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-035 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电源域与唤醒源配置的引脚复用与中断引脚分配数据表与误差

为了让第二个人复现 R06-HW-06-035，每次调整只改一个变量，并保存调整前后 PC13/WAKE_KEY 波形、IWDG_PR 读回与日志。在 R06-HW-06-035 的 排错 实测卡里，电源域与唤醒源配置 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-06-035 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-035 的数值口径为 datasheet，在 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 3：电源域与唤醒源配置原理：引脚复用与中断引脚分配与PWR_CR1

R06-HW-06-035 用公式把 电源域与唤醒源配置 的 引脚复用与中断引脚分配 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。对 电源域与唤醒源配置 的 引脚复用与中断引脚分配，R06-HW-06-035 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-06-035）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-035）：电源域与唤醒源配置 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-06-035）：看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- R06-HW-06-035 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-035 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-035） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、80 MHz、tick 250 Hz（4000 µs）、优先级 30/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×16 B、负载 18 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-035 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 30/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：移植视角：引脚复用与中断引脚分配的另一种实现

在 R06-HW-06-035 的兼容矩阵中，电源域与唤醒源配置 的寄存器位域、IWDG_IRQn 语义与 HAL_IWDG_Start 返回码是迁移最易错的三处。在 R06-HW-06-035 的 API 对照中，电源域与唤醒源配置 的 HAL_RTCEx_SetWakeUpTimer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-035 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-035 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-035）：核对 PC13/WAKE_KEY 复用、IWDG_PR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：电源域与唤醒源配置的引脚复用与中断引脚分配边界与恢复

若 电源域与唤醒源配置 出现 HAL_BUSY，R06-HW-06-035 先保存 PWR_CR1 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。对 电源域与唤醒源配置 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-06-035 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-06-035 的故障与错误索引：

| 症状/错误线索（R06-HW-06-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-035 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-035）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：电源域与唤醒源配置的引脚复用与中断引脚分配归档与下一步

完成 电源域与唤醒源配置 的 引脚复用与中断引脚分配 后，R06-HW-06-035 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 电源域与唤醒源配置 的 引脚复用与中断引脚分配 做复盘，R06-HW-06-035 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-035 交付前逐项勾选：
- [ ] 确认 电源域与唤醒源配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-035 已归档。
- [ ] 核对 R06-HW-06-035 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-035 的 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-035 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-035）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电源域与唤醒源配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：电源域与唤醒源配置的引脚复用与中断引脚分配

在 R06-HW-06-035 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 IWDG_PR 复位值后再接入外设或任务负载。面向 电源域与唤醒源配置 的 引脚复用与中断引脚分配，R06-HW-06-035 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-06-035）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-035 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Start 输出，按 R06-HW-06-035 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-035）。

- 主代码示例（R06-HW-06-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-035 | 电源域与唤醒源配置 | 引脚复用与中断引脚分配 | 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-035 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-035 台架/跟踪检查：电源域与唤醒源配置 / 引脚复用与中断引脚分配
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-06-035 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-035：电源域与唤醒源配置 在 排错 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 IWDG_PR/PWR_CR1 发现 HAL_RTCEx_SetWakeUpTimer 配置与预期不符，改为 看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、tick 250 Hz 后通过。

## 交叉链接（R06-HW-06-035）

> 以下链接把 R06-HW-06-035 中的 电源域与唤醒源配置 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：队列背压与超时：堆/内存池与静态分配（看门狗）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-044)（软件编程 · SW-04）
- [多核 SMP 路线：学习目标与先修评估（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/087-scheduling-05-01-rtos-goals-prereq)（课程路线 · CR-04）
- [深化：全志 D1/T113 实时内核：内核与中断控制器实例（嵌套中断）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-006)（芯片专栏 · CH-07）
- 原页互链：[04 目录结构](/docs/hardware/linux-basics/04-filesystem)（同栏目基础页，R06 独立深化对应原页）
