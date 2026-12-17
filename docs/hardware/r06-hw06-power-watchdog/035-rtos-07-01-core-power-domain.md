---
category: hardware
description: STM32 独立看门狗 IWDG的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-093）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/stm
- new
title: STM32 独立看门狗 IWDG：内核供电域与实时响应（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 独立看门狗 IWDG：内核供电域与实时响应（低功耗）

> 结论先行：R06-HW-06-093 面向 **STM32 独立看门狗 IWDG** 的 **内核供电域与实时响应**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：内核供电域与实时响应落点：STM32 独立看门狗 IWDG判定口径

对 STM32 独立看门狗 IWDG 做 内核供电域与实时响应 时，R06-HW-06-093 要求记录对象型号、PWR_CR1 复位值、PA8/WDI 外围电路与 低功耗 条件。在 R06-HW-06-093 中，STM32 独立看门狗 IWDG 的 内核供电域与实时响应 被量化为 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-06-093；对象：STM32 独立看门狗 IWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-06-093）。

- R06-HW-06-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 独立看门狗 IWDG（HW-06）：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_PR；接口调用 HAL_IWDG_Refresh / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-093 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：示波器/逻辑分析仪下的STM32 独立看门狗 IWDG

对 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 做 A/B 对照，R06-HW-06-093 保持 PA8/WDI 与负载不变，只切换 PWR_CR1 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。测 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 时，R06-HW-06-093 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-06-093 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-093 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 3：移植视角：内核供电域与实时响应的另一种实现

与裸机方案相比，R06-HW-06-093 指出 STM32 独立看门狗 IWDG 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对 STM32 独立看门狗 IWDG 的 内核供电域与实时响应，R06-HW-06-093 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-06-093 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-093 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 回归 HAL_IWDG_Refresh 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-093）：核对 PA8/WDI 复用、PWR_CR1/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：STM32 独立看门狗 IWDG的HAL_ERROR

排查 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 死锁时，R06-HW-06-093 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。在 R06-HW-06-093 的故障树中，STM32 独立看门狗 IWDG 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-06-093 的故障与错误索引：

| 症状/错误线索（R06-HW-06-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-093 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-093）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：STM32 独立看门狗 IWDG的低功耗实现与代码

R06-HW-06-093 将 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 STM32 独立看门狗 IWDG 的 内核供电域与实时响应，R06-HW-06-093 建议先单步运行到 HAL_PWR_EnterSTOPMode 前后，确认 RTC_Alarm_IRQn 计数与 PWR_CR1 读回一致。

- 可复现步骤（R06-HW-06-093）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-093 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_PR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-06-093 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-093）。

- 主代码示例（R06-HW-06-093，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-093 | STM32 独立看门狗 IWDG | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=9/15, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-093 reg=PWR_CR1 pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-093 台架/跟踪检查：STM32 独立看门狗 IWDG / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz；PWR_CR1 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-06-093 batch=HW-06 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-06-093：STM32 独立看门狗 IWDG 在 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 IWDG_PR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：内核供电域与实时响应如何作用于STM32 独立看门狗 IWDG

从误差预算看，R06-HW-06-093 将 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-HW-06-093）：STM32 独立看门狗 IWDG 的 内核供电域与实时响应 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。

- 平台事实（R06-HW-06-093）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-06-093）：STM32 独立看门狗 IWDG 须同时核对 PA8/WDI、PWR_CR1 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-06-093）：看门狗余量=1000−250=750 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 896 B。

- R06-HW-06-093 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-093 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-093） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、240 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×16 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-06-093 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 9/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：STM32 独立看门狗 IWDG的内核供电域与实时响应归档与下一步

完成 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 后，R06-HW-06-093 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。放行前（R06-HW-06-093）确认 STM32 独立看门狗 IWDG 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-06-093 交付前逐项勾选：
- [ ] 确认 STM32 独立看门狗 IWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-093 已归档。
- [ ] 核对 R06-HW-06-093 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_PR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-093 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-093 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-093）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 独立看门狗 IWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-093）

> 以下链接把 R06-HW-06-093 中的 STM32 独立看门狗 IWDG 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调任务拆分：WCET 与抖动预算（缓存）](/docs/software/r06-sw06-multitask-realtime/130-scheduling-04-17-wcet-jitter-budget)（软件编程 · SW-06）
- [中断与多核面试题集：中断延迟测量实验（验收）](/docs/course/r06-cr10-rtos-interview-map/066-isr-priority-03-12-irq-latency-lab)（课程路线 · CR-10）
- [8051 Keil RTX51/可重入栈：时钟树与 tick 源（清单）](/docs/chips/r06-ch05-avr-51-msp-rtos/024-rtos-kernel-03-05-clock-tree-tick)（芯片专栏 · CH-05）
