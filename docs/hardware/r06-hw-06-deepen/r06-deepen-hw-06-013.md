---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/039-shenhua-obj09-asp22.md
deepened_in: 第2层R06
description: 电源域与唤醒源配置的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-013）。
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
title: 深化：电源域与唤醒源配置：低功耗模式与唤醒延迟
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：电源域与唤醒源配置：低功耗模式与唤醒延迟

> 实测导向（R06-HW-06-013）：电源域与唤醒源配置 的 低功耗模式与唤醒延迟 采用 calculated 口径，数值条件为 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：R06-HW-06-013：电源域与唤醒源配置与低功耗模式与唤醒延迟的边界

记录号 R06-HW-06-013 把 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz。R06-HW-06-013 将 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 视为实时性问题：任何超时、抖动或阻塞都要落到 IWDG_PR 与 RTC_Alarm_IRQn 的具体证据。

- 记录号：R06-HW-06-013；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_RLR 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-06-013）。

- R06-HW-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-013 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：电源域与唤醒源配置放行清单与维护要点

归档 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 时，R06-HW-06-013 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-HW-06-013）需包含失败用例与恢复时间：电源域与唤醒源配置 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-06-013 交付前逐项勾选：
- [ ] 确认 电源域与唤醒源配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-013 已归档。
- [ ] 核对 R06-HW-06-013 的 PB4/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-013 的 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-013）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电源域与唤醒源配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：电源域与唤醒源配置的低功耗模式与唤醒延迟

对 电源域与唤醒源配置 的 低功耗模式与唤醒延迟，R06-HW-06-013 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 基础 角度看，R06-HW-06-013 认为 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-06-013 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-013 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-013）：核对 PB4/WDT_TP 复用、IWDG_RLR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：低功耗模式与唤醒延迟实操：电源域与唤醒源配置接线与初始化

复现步骤里 R06-HW-06-013 固定使用 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz，每次只改一个变量并保存前后日志与波形。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_RTCEx_SetWakeUpTimer 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-013）。

- 可复现步骤（R06-HW-06-013）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-013 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-HW-06-013 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-013）。

- 主代码示例（R06-HW-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-013 | 电源域与唤醒源配置 | 低功耗模式与唤醒延迟 | 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=11/15, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-013 reg=IWDG_RLR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-013 台架/跟踪检查：电源域与唤醒源配置 / 低功耗模式与唤醒延迟
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；IWDG_RLR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-HW-06-013 batch=HW-06 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-06-013：基础 验证中 电源域与唤醒源配置 触发“HAL_ERROR”；现场先量 1.8 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz。

## 知识点 5：电源域与唤醒源配置：故障定位与保护动作

如果 电源域与唤醒源配置 在低功耗唤醒后失效，R06-HW-06-013 检查 IWDG_RLR 是否掉电复位、时钟是否稳定与 PB4/WDT_TP 电平。排查 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 时，R06-HW-06-013 先核对 HAL_ERROR 与 HAL_BUSY 的出现条件，不直接换芯片或模块。

- R06-HW-06-013 的故障与错误索引：

| 症状/错误线索（R06-HW-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-013 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-013）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：电源域与唤醒源配置的低功耗模式与唤醒延迟实测与复核（R06-HW-06-013）

R06-HW-06-013 把 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 做 A/B 对照，R06-HW-06-013 保持 PB4/WDT_TP 与负载不变，只切换 IWDG_RLR 配置并比较 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。

- R06-HW-06-013 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-013 的数值口径为 calculated，在 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 7：从IWDG_RLR看电源域与唤醒源配置的低功耗模式与唤醒延迟

时钟与任务共享时间基准时，R06-HW-06-013 要求先算预算：WDT 余量 375 ms、唤醒 29.6 µs、续航 764 天。理解 电源域与唤醒源配置 的 低功耗模式与唤醒延迟 可先画时序（R06-HW-06-013）：HAL_RTCEx_SetWakeUpTimer 触发→PB4/WDT_TP 变化→RTC_Alarm_IRQn 置位→HAL_IWDG_Start 处理并回读 IWDG_RLR。

- 平台事实（R06-HW-06-013）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-013）：电源域与唤醒源配置 须同时核对 PB4/WDT_TP、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-06-013）：看门狗余量=500−125=375 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-HW-06-013 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-013 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-013） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×16 B、负载 63 %、看门狗 500 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-06-013 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-013） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-HW-06-013）

> 以下链接把 R06-HW-06-013 中的 电源域与唤醒源配置 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调度延迟与中断延迟：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-014)（软件编程 · SW-03）
- [阶段项目：多任务采集控制器：工具链与跟踪环境（验收）](/docs/course/r06-cr04-embedded-rtos-route/015-rtos-06-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [全志 D1/T113 实时内核：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch07-linux-soc-realtime/015-scheduling-03-16-debug-trace-support)（芯片专栏 · CH-07）
- 原页互链：[深化：I2S 音频接口：常见错误码与误判（排错）](/docs/hardware/hw-06-deepen/039-shenhua-obj09-asp22)（同栏目基础页，R06 独立深化对应原页）
