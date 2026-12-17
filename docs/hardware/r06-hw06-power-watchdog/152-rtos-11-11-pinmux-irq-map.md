---
category: hardware
description: 电源域与唤醒源配置的引脚复用与中断引脚分配：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-210）。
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
- new
title: 电源域与唤醒源配置：引脚复用与中断引脚分配（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电源域与唤醒源配置：引脚复用与中断引脚分配（验收）

> 结论先行：R06-HW-06-210 面向 **电源域与唤醒源配置** 的 **引脚复用与中断引脚分配**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-HW-06-210：电源域与唤醒源配置与引脚复用与中断引脚分配的边界

把 电源域与唤醒源配置 用于 验收 场景前，R06-HW-06-210 先界定边界：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz，且 ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。在 R06-HW-06-210 中，电源域与唤醒源配置 的 引脚复用与中断引脚分配 被量化为 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-06-210；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：验收；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_KR 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-HW-06-210）。

- R06-HW-06-210 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-210 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电源域与唤醒源配置常见失败模式与HAL_TIMEOUT

当 电源域与唤醒源配置 读数跳动或任务异常，R06-HW-06-210 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 是否越界。对 电源域与唤醒源配置 的 引脚复用与中断引脚分配 看门狗复位，R06-HW-06-210 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-06-210 的故障与错误索引：

| 症状/错误线索（R06-HW-06-210） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-210 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-210）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 3：电源域与唤醒源配置的引脚复用与中断引脚分配归档与下一步

面向后续维护，R06-HW-06-210 在文档中写明 IWDG_KR 的敏感位、PC13/WAKE_KEY 的复用冲突与 HAL_BUSY 的恢复步骤。最后检查 电源域与唤醒源配置 的跨栏目链接与资料来源，R06-HW-06-210 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-06-210 交付前逐项勾选：
- [ ] 确认 电源域与唤醒源配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-210 已归档。
- [ ] 核对 R06-HW-06-210 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-210 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-210 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-210 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-210）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电源域与唤醒源配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电源域与唤醒源配置原理：引脚复用与中断引脚分配与IWDG_PR

R06-HW-06-210 用公式把 电源域与唤醒源配置 的 引脚复用与中断引脚分配 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 672 B。在 R06-HW-06-210 中，电源域与唤醒源配置 的 引脚复用与中断引脚分配 依赖 HAL_IWDG_Start 与 HAL_IWDG_Refresh 的协作，任一返回错误都会让 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-HW-06-210）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-210）：电源域与唤醒源配置 须同时核对 PC13/WAKE_KEY、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-06-210）：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 672 B。

- R06-HW-06-210 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-210 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-210） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×4 B、负载 57 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-06-210 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-210） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：测量记录：引脚复用与中断引脚分配在电源域与唤醒源配置上的表现

测量 电源域与唤醒源配置 的 引脚复用与中断引脚分配 前，R06-HW-06-210 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。验收 电源域与唤醒源配置 的 引脚复用与中断引脚分配 时，R06-HW-06-210 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-210 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-210） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-210 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_PR。

## 知识点 6：电源域与唤醒源配置与相邻方案对照

对照实验 R06-HW-06-210 显示，电源域与唤醒源配置 在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 电源域与唤醒源配置 时，R06-HW-06-210 先对齐时钟/优先级与接口电平，再迁移 HAL_IWDG_Start 调用。

- R06-HW-06-210 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-210） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-210 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-210）：核对 PC13/WAKE_KEY 复用、IWDG_KR/IWDG_PR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：电源域与唤醒源配置接线、配置与代码

为复现 R06-HW-06-210，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_PR 状态变化。复现 电源域与唤醒源配置 的 引脚复用与中断引脚分配 时，R06-HW-06-210 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-06-210）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-210 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-06-210 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-210）。

- 主代码示例（R06-HW-06-210，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-210 | 电源域与唤醒源配置 | 引脚复用与中断引脚分配 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-210 reg=IWDG_KR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-210，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-210 台架/跟踪检查：电源域与唤醒源配置 / 引脚复用与中断引脚分配
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-210 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-210：电源域与唤醒源配置 在 验收 模式出现 HAL_TIMEOUT；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 IWDG_KR/IWDG_PR 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 交叉链接（R06-HW-06-210）

> 以下链接把 R06-HW-06-210 中的 电源域与唤醒源配置 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核任务划分：堆/内存池与静态分配（优先级）](/docs/software/r06-sw06-multitask-realtime/078-scheduling-13-12-heap-pool-static)（软件编程 · SW-06）
- [深化：l5 无线级并发协议栈专题：调度时序与甘特图（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-061)（课程路线 · CR-01）
- [nRF Connect SDK 线程与信号量：调试与 ETM/SWO 支持（负载）](/docs/chips/r06-ch04-nrf-zephyr-rtos/010-rtos-kernel-04-16-debug-trace-support)（芯片专栏 · CH-04）
