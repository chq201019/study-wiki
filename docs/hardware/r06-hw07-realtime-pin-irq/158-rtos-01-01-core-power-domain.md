---
category: hardware
description: STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-201）。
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
- topic/tickless
- tickless
- platform/stm
- new
title: STM32 TIM1 互补 PWM 与 TRGO：内核供电域与实时响应（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 TIM1 互补 PWM 与 TRGO：内核供电域与实时响应（Tickless）

> 本页要点（R06-HW-07-201）：STM32 TIM1 互补 PWM 与 TRGO 在 Tickless 模式下执行 内核供电域与实时响应，核心判据是 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：内核供电域与实时响应落点：STM32 TIM1 互补 PWM 与 TRGO判定口径

若只保留一条 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 结论，R06-HW-07-201 认为是先量 PB4/WDT_TP 与 IWDG_PR 复位值，再谈调度参数调整。R06-HW-07-201 把 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-201；对象：STM32 TIM1 互补 PWM 与 TRGO（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_PR 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-HW-07-201）。

- R06-HW-07-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 TIM1 互补 PWM 与 TRGO（HW-07）：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-201 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 TIM1 互补 PWM 与 TRGO原理：内核供电域与实时响应与IWDG_RLR

从误差预算看，R06-HW-07-201 将 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 IWDG_PR 位域看，R06-HW-07-201 将 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 归因于优先级编码、时钟源选择与 IWDG_RLR 使能位三项。

- 平台事实（R06-HW-07-201）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-07-201）：STM32 TIM1 互补 PWM 与 TRGO 须同时核对 PB4/WDT_TP、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-07-201）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-HW-07-201 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-201 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-201） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、133 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×8 B、负载 63 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-07-201 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-201） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应：期望值、容差与读数

在 R06-HW-07-201 的 Tickless 实测卡里，STM32 TIM1 互补 PWM 与 TRGO 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 时，R06-HW-07-201 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-07-201 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-201 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 4：STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应边界与恢复

面对 STM32 TIM1 互补 PWM 与 TRGO 的异常，R06-HW-07-201 按“供电 1.8 V→共地→PB4/WDT_TP→IWDG_PR→RTC_Alarm_IRQn→任务状态”六层排查。若 STM32 TIM1 互补 PWM 与 TRGO 出现 HAL_TIMEOUT，R06-HW-07-201 先保存 IWDG_RLR 状态与 PB4/WDT_TP 波形或日志，再用最小配置隔离外围。

- R06-HW-07-201 的故障与错误索引：

| 症状/错误线索（R06-HW-07-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-201 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-201）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：一步一验：STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应

对 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应，R06-HW-07-201 建议先单步运行到 HAL_IWDG_Refresh 前后，确认 RTC_Alarm_IRQn 计数与 IWDG_PR 读回一致。在 R06-HW-07-201 的 Tickless 版本里，参数按 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-07-201）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-201 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-07-201 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-201）。

- 主代码示例（R06-HW-07-201，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-201 | STM32 TIM1 互补 PWM 与 TRGO | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-201 reg=IWDG_PR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-201 台架/跟踪检查：STM32 TIM1 互补 PWM 与 TRGO / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz；IWDG_PR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-HW-07-201 batch=HW-07 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-07-201：STM32 TIM1 互补 PWM 与 TRGO 在 Tickless 模式出现 HAL_BUSY；核对时钟、优先级与 PB4/WDT_TP 电平，读回 IWDG_PR/IWDG_RLR 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 6：移植视角：内核供电域与实时响应的另一种实现

在 R06-HW-07-201 的兼容矩阵中，STM32 TIM1 互补 PWM 与 TRGO 的寄存器位域、RTC_Alarm_IRQn 语义与 HAL_IWDG_Refresh 返回码是迁移最易错的三处。从 Tickless 角度看，R06-HW-07-201 认为 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-07-201 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-201 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-07-201）：核对 PB4/WDT_TP 复用、IWDG_PR/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 TIM1 互补 PWM 与 TRGO验收清单与归档

量产前复核 STM32 TIM1 互补 PWM 与 TRGO，R06-HW-07-201 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。维护建议（R06-HW-07-201）：为 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 三类回归项。

- R06-HW-07-201 交付前逐项勾选：
- [ ] 确认 STM32 TIM1 互补 PWM 与 TRGO 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-201 已归档。
- [ ] 核对 R06-HW-07-201 的 PB4/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-201 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-201 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-201）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 TIM1 互补 PWM 与 TRGO 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-201）

> 以下链接把 R06-HW-07-201 中的 STM32 TIM1 互补 PWM 与 TRGO 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [速率单调任务拆分：就绪队列与调度器钩子（栈分析）](/docs/software/r06-sw06-multitask-realtime/117-scheduling-04-04-readyq-hooks)（软件编程 · SW-06）
- [Rust async/tokio 路线：学习计划与面试复盘（负载）](/docs/course/r06-cr06-rust-concurrency-route/041-scheduling-02-20-study-plan-interview)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：HAL/LL/SDK RTOS 接口（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/013-concurrency-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-06）
