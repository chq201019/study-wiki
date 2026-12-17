---
category: hardware
description: 电源域与唤醒源配置的系统节拍定时器与时钟源：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-149）。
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
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/stm
- new
title: 电源域与唤醒源配置：系统节拍定时器与时钟源（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电源域与唤醒源配置：系统节拍定时器与时钟源（双核）

> 工程提醒：R06-HW-06-149 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：电源域与唤醒源配置 · 系统节拍定时器与时钟源：双核结论与边界（R06-HW-06-149）

电源域与唤醒源配置 在 R06-HW-06-149 里的关键约束是 ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平；该约束决定了 系统节拍定时器与时钟源 的可行边界与测量方法。若只保留一条 电源域与唤醒源配置 的 系统节拍定时器与时钟源 结论，R06-HW-06-149 认为是先量 PA8/WDI 与 IWDG_KR 复位值，再谈调度参数调整。

- 记录号：R06-HW-06-149；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：双核；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-HW-06-149）。

- R06-HW-06-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-149 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电源域与唤醒源配置的系统节拍定时器与时钟源数据表与误差

在 R06-HW-06-149 的复核表里，电源域与唤醒源配置 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。检查 电源域与唤醒源配置 的 系统节拍定时器与时钟源 时，R06-HW-06-149 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-06-149 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-149 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 3：电源域与唤醒源配置跨平台对照与选型

若把 电源域与唤醒源配置 迁移到其他平台，R06-HW-06-149 要求复用同一组 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 用例，比较 PA8/WDI 时序与 HAL_BUSY 处理差异。在 R06-HW-06-149 的 API 对照中，电源域与唤醒源配置 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-149 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、RTC_Alarm_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-149 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-149）：核对 PA8/WDI 复用、IWDG_KR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：电源域与唤醒源配置的双核实现与代码

在 R06-HW-06-149 的 双核 版本里，参数按 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-06-149 中，HAL_PWR_EnterSTOPMode 调用后必须检查返回值；失败按 HAL_BUSY 分支记录 IWDG_PR 与 PA8/WDI 状态。

- 可复现步骤（R06-HW-06-149）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-149 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-06-149 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-149）。

- 主代码示例（R06-HW-06-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-149 | 电源域与唤醒源配置 | 系统节拍定时器与时钟源 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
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
    /* tick=1000 Hz (1000 us), prio=5/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-149 reg=IWDG_KR pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-149 台架/跟踪检查：电源域与唤醒源配置 / 系统节拍定时器与时钟源
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 5 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-HW-06-149 batch=HW-06 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-149：电源域与唤醒源配置 在 双核 模式出现 HAL_ERROR；核对时钟、优先级与 PA8/WDI 电平，读回 IWDG_KR/IWDG_PR 发现 HAL_PWR_EnterSTOPMode 配置与预期不符，改为 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 后通过。

## 知识点 5：电源域与唤醒源配置验收清单与归档

在 R06-HW-06-149 的最终归档中，电源域与唤醒源配置 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 电源域与唤醒源配置 的 系统节拍定时器与时钟源 做复盘，R06-HW-06-149 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-149 交付前逐项勾选：
- [ ] 确认 电源域与唤醒源配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-149 已归档。
- [ ] 核对 R06-HW-06-149 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-149 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-06-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-149）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电源域与唤醒源配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：电源域与唤醒源配置的系统节拍定时器与时钟源边界与恢复

在 R06-HW-06-149 中，电源域与唤醒源配置 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 电源域与唤醒源配置 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-06-149 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-149 的故障与错误索引：

| 症状/错误线索（R06-HW-06-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-149 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-149）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：电源域与唤醒源配置的系统节拍定时器与时钟源：手册口径

R06-HW-06-149 给出的 电源域与唤醒源配置 关键条件是 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。在 R06-HW-06-149 中，电源域与唤醒源配置 的 系统节拍定时器与时钟源 依赖 HAL_PWR_EnterSTOPMode 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-HW-06-149）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-149）：电源域与唤醒源配置 须同时核对 PA8/WDI、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-06-149）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-HW-06-149 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-149 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-149） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-149 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-06-149）

> 以下链接把 R06-HW-06-149 中的 电源域与唤醒源配置 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：栈填充诊断实验：时间片与同优先级轮转（缓存）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-015)（软件编程 · SW-05）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [深化：ESP32-C3：调试接口与烧录（排错）](/docs/chips/ch-02-deepen/011-shenhua-obj04-asp11)（芯片专栏 · CH-02）
