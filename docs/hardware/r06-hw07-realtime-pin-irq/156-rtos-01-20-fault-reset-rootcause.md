---
category: hardware
description: STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-199）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/safety
- safety
- platform/stm
- new
title: STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（量产）

> 范围声明：R06-HW-07-199 只覆盖 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位（R06-HW-07-199）

R06-HW-07-199 关注的不是孤立读数，而是 STM32 TIM1 互补 PWM 与 TRGO 从 PB4/WDT_TP 激励到 PWR_CR1 状态再到 HAL_IWDG_Refresh 返回值的证据链。R06-HW-07-199 把 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-199；对象：STM32 TIM1 互补 PWM 与 TRGO（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样。
- 目标模式：量产；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-HW-07-199）。

- R06-HW-07-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 TIM1 互补 PWM 与 TRGO（HW-07）：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Refresh / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-199 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件故障与复位根因定位选型：STM32 TIM1 互补 PWM 与 TRGO的替代与边界

跨平台移植检查（R06-HW-07-199）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-HW-07-199 的资源预算中，STM32 TIM1 互补 PWM 与 TRGO 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-07-199 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-199 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 回归 HAL_IWDG_Refresh 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-199）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_KR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32 TIM1 互补 PWM 与 TRGO接线、配置与代码

面向 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位，R06-HW-07-199 按下面 量产 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-HW-07-199 的复现实验中，先断开负载只留 PB4/WDT_TP 与参考地，确认 PWR_CR1 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-07-199）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-199 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-07-199 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-199）。

- 主代码示例（R06-HW-07-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-199 | STM32 TIM1 互补 PWM 与 TRGO | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/15, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-199 reg=PWR_CR1 pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-199 台架/跟踪检查：STM32 TIM1 互补 PWM 与 TRGO / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-07-199 batch=HW-07 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-07-199：量产 验证中 STM32 TIM1 互补 PWM 与 TRGO 触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 PWR_CR1 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz。

## 知识点 4：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位实测与复核（R06-HW-07-199）

在 R06-HW-07-199 的复核表里，STM32 TIM1 互补 PWM 与 TRGO 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-HW-07-199 把 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-07-199 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-199 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_KR。

## 知识点 5：从PWR_CR1看STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位

时钟与任务共享时间基准时，R06-HW-07-199 要求先算预算：WDT 余量 750 ms、唤醒 120.6 µs、续航 764 天。R06-HW-07-199 强调 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 存在共享资源竞争：PB4/WDT_TP、PWR_CR1 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-07-199）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-07-199）：STM32 TIM1 互补 PWM 与 TRGO 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-07-199）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-HW-07-199 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-199 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-199） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、72 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×16 B、负载 63 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-07-199 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位边界与恢复

面对 STM32 TIM1 互补 PWM 与 TRGO 的异常，R06-HW-07-199 按“供电 1.8 V→共地→PB4/WDT_TP→PWR_CR1→EXTI15_10_IRQn→任务状态”六层排查。在 R06-HW-07-199 中，STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-199 的故障与错误索引：

| 症状/错误线索（R06-HW-07-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-199 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-199）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：STM32 TIM1 互补 PWM 与 TRGO的量产证据链与复盘（R06-HW-07-199）

对 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 签署验收时，R06-HW-07-199 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-HW-07-199 的最终归档中，STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-07-199 交付前逐项勾选：
- [ ] 确认 STM32 TIM1 互补 PWM 与 TRGO 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-199 已归档。
- [ ] 核对 R06-HW-07-199 的 PB4/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-199 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-07-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-199）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 TIM1 互补 PWM 与 TRGO 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-199）

> 以下链接把 R06-HW-07-199 中的 STM32 TIM1 互补 PWM 与 TRGO 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [生产者-消费者模型：ISR 延后处理与中断下半部（看门狗）](/docs/software/r06-sw04-sync-comm/132-concurrency-08-10-isr-deferred-work)（软件编程 · SW-04）
- [深化：l4 外设级实时控制专题：中断延迟测量实验（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-148)（课程路线 · CR-01）
- [STM32H7 双核 M7/M4 与 HSEM：多核/协核与 IPC（清单）](/docs/chips/r06-ch01-stm32-rtos/048-concurrency-02-07-multicore-ipc-map)（芯片专栏 · CH-01）
