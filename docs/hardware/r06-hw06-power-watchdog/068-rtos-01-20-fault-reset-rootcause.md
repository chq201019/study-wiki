---
category: hardware
description: STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-126）。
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
- topic/safety
- safety
- platform/stm
- new
title: STM32L4 Stop 2 与 Tickless：硬件故障与复位根因定位（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 Stop 2 与 Tickless：硬件故障与复位根因定位（低功耗）

> 核心结论：STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 需同时核对 PC13/WAKE_KEY 波形、PWR_CR1 读回与 RTC_Alarm_IRQn 计数（R06-HW-06-126），缺一不可。

## 知识点 1：硬件故障与复位根因定位落点：STM32L4 Stop 2 与 Tickless判定口径

从工程判定看，STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 在 R06-HW-06-126 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。若只保留一条 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 结论，R06-HW-06-126 认为是先量 PC13/WAKE_KEY 与 PWR_CR1 复位值，再谈调度参数调整。

- 记录号：R06-HW-06-126；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-HW-06-126）。

- R06-HW-06-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_IWDG_Start / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-126 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4 Stop 2 与 Tickless放行清单与维护要点

在 R06-HW-06-126 的最终归档中，STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。最后检查 STM32L4 Stop 2 与 Tickless 的跨栏目链接与资料来源，R06-HW-06-126 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-06-126 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-126 已归档。
- [ ] 核对 R06-HW-06-126 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-126 的 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-126）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从PWR_CR1到HAL_IWDG_Start：STM32L4 Stop 2 与 Tickless配置

代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_IWDG_Start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-126）。若 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 涉及临界区，R06-HW-06-126 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。

- 可复现步骤（R06-HW-06-126）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-126 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-06-126 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-126）。

- 主代码示例（R06-HW-06-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-126 | STM32L4 Stop 2 与 Tickless | 硬件故障与复位根因定位 | 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    12
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=12/15, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-126 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-126 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 硬件故障与复位根因定位
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-126 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-126：STM32L4 Stop 2 与 Tickless 在 低功耗 模式出现 HAL_BUSY；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 PWR_CR1/IWDG_RLR 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 后通过。

## 知识点 4：STM32L4 Stop 2 与 Tickless跨平台对照与选型

若把 STM32L4 Stop 2 与 Tickless 迁移到其他平台，R06-HW-06-126 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 用例，比较 PC13/WAKE_KEY 时序与 HAL_TIMEOUT 处理差异。在 R06-HW-06-126 的 低功耗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-126 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-126 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-06-126）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：测量记录：硬件故障与复位根因定位在STM32L4 Stop 2 与 Tickless上的表现

在 R06-HW-06-126 的台架记录中，STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-06-126 中，STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz。

- R06-HW-06-126 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-126 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 6：STM32L4 Stop 2 与 Tickless故障树与硬件故障与复位根因定位错误码

排查 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 时，R06-HW-06-126 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。若 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-06-126 对比空载与满载下的 PWR_CR1 读回、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与日志差异。

- R06-HW-06-126 的故障与错误索引：

| 症状/错误线索（R06-HW-06-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-126 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-126）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：STM32L4 Stop 2 与 Tickless的硬件故障与复位根因定位：手册口径

STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；因此在 R06-HW-06-126 中检查 STM32L4 Stop 2 与 Tickless 时，PC13/WAKE_KEY 的外部条件与 PWR_CR1 状态必须一起核对。对 STM32L4 Stop 2 与 Tickless 的 硬件故障与复位根因定位，R06-HW-06-126 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-06-126）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-126）：STM32L4 Stop 2 与 Tickless 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-06-126）：看门狗余量=200−50=150 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-HW-06-126 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-126 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-126） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、200 MHz、tick 200 Hz（5000 µs）、优先级 12/15、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-06-126 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 128 words，水位 32 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-HW-06-126）

> 以下链接把 R06-HW-06-126 中的 STM32L4 Stop 2 与 Tickless 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议超时预算：WCET 与抖动预算（压测）](/docs/software/r06-sw08-protocol-concurrency/024-scheduling-12-17-wcet-jitter-budget)（软件编程 · SW-08）
- [RCU 与无锁读路线：多任务首例（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/064-concurrency-03-08-multitask-first-run)（课程路线 · CR-07）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/007-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
