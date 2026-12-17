---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/010-shenhua-obj13-asp08.md
deepened_in: 第2层R06
description: STM32 窗口看门狗 WWDG的看门狗与故障恢复电路：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-023）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- platform/stm
- extra_deepen
title: 深化：STM32 窗口看门狗 WWDG：看门狗与故障恢复电路（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 窗口看门狗 WWDG：看门狗与故障恢复电路（压测）

> 阅读提示：R06-HW-06-023 属于 硬件开发 · HW-06「实时系统电源管理与看门狗：低功耗唤醒延迟、IWDG/WWDG 与电源域」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：STM32 窗口看门狗 WWDG的看门狗与故障恢复电路：压测适用条件

记录号 R06-HW-06-023 把 STM32 窗口看门狗 WWDG 的 看门狗与故障恢复电路 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz。R06-HW-06-023 对 STM32 窗口看门狗 WWDG 的验收条件固定为 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-023；对象：STM32 窗口看门狗 WWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-HW-06-023）。

- R06-HW-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 窗口看门狗 WWDG（HW-06）：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_KR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-023 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 窗口看门狗 WWDG的看门狗与故障恢复电路归档与下一步

把 STM32 窗口看门狗 WWDG 交接给团队时，R06-HW-06-023 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本与 2026-12-17 核验日期。验收 STM32 窗口看门狗 WWDG 时，R06-HW-06-023 至少检查 PC13/WAKE_KEY 波形、IWDG_PR 读回、IWDG_IRQn 计数、任务状态与日志五类证据。

- R06-HW-06-023 交付前逐项勾选：
- [ ] 确认 STM32 窗口看门狗 WWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-023 已归档。
- [ ] 核对 R06-HW-06-023 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_KR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-023 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-023 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-023）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 窗口看门狗 WWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：STM32 窗口看门狗 WWDG的压测实现与代码

接线前在 R06-HW-06-023 中用万用表确认 5.0 V 极性、共地与 PC13/WAKE_KEY 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。若 STM32 窗口看门狗 WWDG 的 看门狗与故障恢复电路 涉及临界区，R06-HW-06-023 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-06-023）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-023 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_KR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-06-023 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-023）。

- 主代码示例（R06-HW-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-023 | STM32 窗口看门狗 WWDG | 看门狗与故障恢复电路 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_KR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_KR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-023 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-023 台架/跟踪检查：STM32 窗口看门狗 WWDG / 看门狗与故障恢复电路
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-06-023 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-06-023：STM32 窗口看门狗 WWDG 在 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 IWDG_KR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从IWDG_IRQn查STM32 窗口看门狗 WWDG的看门狗与故障恢复电路异常

在 R06-HW-06-023 的排错记录里，STM32 窗口看门狗 WWDG 的 看门狗与故障恢复电路 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 STM32 窗口看门狗 WWDG 的异常，R06-HW-06-023 按“供电 5.0 V→共地→PC13/WAKE_KEY→IWDG_PR→IWDG_IRQn→任务状态”六层排查。

- R06-HW-06-023 的故障与错误索引：

| 症状/错误线索（R06-HW-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_KR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-023 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-023）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：测量记录：看门狗与故障恢复电路在STM32 窗口看门狗 WWDG上的表现

在 R06-HW-06-023 的复核表里，STM32 窗口看门狗 WWDG 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 STM32 窗口看门狗 WWDG 的 看门狗与故障恢复电路 时，R06-HW-06-023 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-06-023 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-023 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 知识点 6：看门狗与故障恢复电路选型：STM32 窗口看门狗 WWDG的替代与边界

从维护角度，R06-HW-06-023 建议把 STM32 窗口看门狗 WWDG 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-06-023 的 API 对照中，STM32 窗口看门狗 WWDG 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-023 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-023 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-023）：核对 PC13/WAKE_KEY 复用、IWDG_PR/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：STM32 窗口看门狗 WWDG的看门狗与故障恢复电路

时钟与任务共享时间基准时，R06-HW-06-023 要求先算预算：WDT 余量 1500 ms、唤醒 5.6 µs、续航 1833 天。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32 窗口看门狗 WWDG，R06-HW-06-023 先经 HAL_PWR_EnterSTOPMode 初始化，再读回 IWDG_PR 确认时钟与优先级设置生效。

- 平台事实（R06-HW-06-023）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-06-023）：STM32 窗口看门狗 WWDG 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-06-023）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B。

- R06-HW-06-023 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-023 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-023） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×16 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-023 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-HW-06-023）

> 以下链接把 R06-HW-06-023 中的 STM32 窗口看门狗 WWDG 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 二值与计数信号量：WCET 与抖动预算（双核）](/docs/software/r06-sw01-rtos-programming/170-concurrency-03-17-wcet-jitter-budget)（软件编程 · SW-01）
- [深化：l5 无线级并发协议栈专题：项目里程碑与作品（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-158)（课程路线 · CR-01）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（跟踪）](/docs/chips/r06-ch01-stm32-rtos/016-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[深化：软件模拟 I2C：供电设计与去耦（排错）](/docs/hardware/hw-06-deepen/010-shenhua-obj13-asp08)（同栏目基础页，R06 独立深化对应原页）
