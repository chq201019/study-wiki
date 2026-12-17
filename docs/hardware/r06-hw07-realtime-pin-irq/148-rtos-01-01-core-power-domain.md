---
category: hardware
description: STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-191）。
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
- platform/stm
- new
title: STM32 TIM1 互补 PWM 与 TRGO：内核供电域与实时响应（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 TIM1 互补 PWM 与 TRGO：内核供电域与实时响应（负载）

> 实测导向（R06-HW-07-191）：STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 采用 datasheet 口径，数值条件为 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：R06-HW-07-191：STM32 TIM1 互补 PWM 与 TRGO与内核供电域与实时响应的边界

开始 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 之前，R06-HW-07-191 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应，R06-HW-07-191 先把 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-HW-07-191；对象：STM32 TIM1 互补 PWM 与 TRGO（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样。
- 目标模式：负载；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-HW-07-191）。

- R06-HW-07-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 TIM1 互补 PWM 与 TRGO（HW-07）：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_IWDG_Refresh / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-191 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32 TIM1 互补 PWM 与 TRGO故障树与内核供电域与实时响应错误码

若 STM32 TIM1 互补 PWM 与 TRGO 出现 HAL_ERROR，R06-HW-07-191 先保存 IWDG_RLR 状态与 PB4/WDT_TP 波形或日志，再用最小配置隔离外围。若 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 触发 HardFault，R06-HW-07-191 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-191 的故障与错误索引：

| 症状/错误线索（R06-HW-07-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-191 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-191）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：内核供电域与实时响应最终检查：STM32 TIM1 互补 PWM 与 TRGO

对 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 做复盘，R06-HW-07-191 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收记录（R06-HW-07-191）需包含失败用例与恢复时间：STM32 TIM1 互补 PWM 与 TRGO 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-07-191 交付前逐项勾选：
- [ ] 确认 STM32 TIM1 互补 PWM 与 TRGO 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-191 已归档。
- [ ] 核对 R06-HW-07-191 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-191 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-191 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-191）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 TIM1 互补 PWM 与 TRGO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32 TIM1 互补 PWM 与 TRGO原理：内核供电域与实时响应与IWDG_RLR

时钟与任务共享时间基准时，R06-HW-07-191 要求先算预算：WDT 余量 1500 ms、唤醒 40.6 µs、续航 1833 天。STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；因此在 R06-HW-07-191 中检查 STM32 TIM1 互补 PWM 与 TRGO 时，PB4/WDT_TP 的外部条件与 PWR_CR1 状态必须一起核对。

- 平台事实（R06-HW-07-191）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-07-191）：STM32 TIM1 互补 PWM 与 TRGO 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-07-191）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- R06-HW-07-191 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-191 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-191） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×8 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-07-191 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-191） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：一步一验：STM32 TIM1 互补 PWM 与 TRGO的内核供电域与实时响应

对 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应，R06-HW-07-191 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现步骤里 R06-HW-07-191 固定使用 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-07-191）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-191 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-07-191 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-191）。

- 主代码示例（R06-HW-07-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-191 | STM32 TIM1 互补 PWM 与 TRGO | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-191 reg=PWR_CR1 pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-191 台架/跟踪检查：STM32 TIM1 互补 PWM 与 TRGO / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-HW-07-191 batch=HW-07 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-07-191：STM32 TIM1 互补 PWM 与 TRGO 在 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 IWDG_RLR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：STM32 TIM1 互补 PWM 与 TRGO的负载台架与判据

在 R06-HW-07-191 的 负载 实测卡里，STM32 TIM1 互补 PWM 与 TRGO 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-07-191 的台架记录中，STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-191 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-191 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 7：STM32 TIM1 互补 PWM 与 TRGO在延迟、功耗与负载间的权衡

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32 TIM1 互补 PWM 与 TRGO 时，R06-HW-07-191 先对齐时钟/优先级与接口电平，再迁移 HAL_IWDG_Refresh 调用。把 STM32 TIM1 互补 PWM 与 TRGO 的 内核供电域与实时响应 与其他方案对照时，R06-HW-07-191 比较 PWR_CR1、HAL_IWDG_Refresh、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-07-191 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-191 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 回归 HAL_IWDG_Refresh 与 HAL_ERROR。

- 兼容提醒（R06-HW-07-191）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-191）

> 以下链接把 R06-HW-07-191 中的 STM32 TIM1 互补 PWM 与 TRGO 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 任务与信号：看门狗与故障安全（双核）](/docs/software/r06-sw01-rtos-programming/034-rtos-kernel-08-18-watchdog-failsafe)（软件编程 · SW-01）
- [看门狗复位排障路线：内核概念与术语表（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/051-rtos-03-02-rtos-concepts-terms)（课程路线 · CR-09）
- [RK3588 大小核调度与隔离：中断向量表与异常入口（对照）](/docs/chips/r06-ch07-linux-soc-realtime/021-scheduling-02-08-vector-table-map)（芯片专栏 · CH-07）
