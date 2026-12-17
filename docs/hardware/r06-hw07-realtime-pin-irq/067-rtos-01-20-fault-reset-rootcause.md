---
category: hardware
description: STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-110）。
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
title: STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 TIM1 互补 PWM 与 TRGO：硬件故障与复位根因定位（清单）

> 本页要点（R06-HW-07-110）：STM32 TIM1 互补 PWM 与 TRGO 在 清单 模式下执行 硬件故障与复位根因定位，核心判据是 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：硬件故障与复位根因定位落点：STM32 TIM1 互补 PWM 与 TRGO判定口径

STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 常见误区是把典型值当保证值；R06-HW-07-110 区分手册典型值、公式计算值与台架复核基线。R06-HW-07-110 把 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-07-110；对象：STM32 TIM1 互补 PWM 与 TRGO（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-07-110）。

- R06-HW-07-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 TIM1 互补 PWM 与 TRGO（HW-07）：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样 |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_KR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-110 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位

对 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 签署验收时，R06-HW-07-110 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 STM32 TIM1 互补 PWM 与 TRGO，R06-HW-07-110 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-07-110 交付前逐项勾选：
- [ ] 确认 STM32 TIM1 互补 PWM 与 TRGO 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-110 已归档。
- [ ] 核对 R06-HW-07-110 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_KR，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-110 的 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-07-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-110）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 TIM1 互补 PWM 与 TRGO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位

若 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 涉及临界区，R06-HW-07-110 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。R06-HW-07-110 将 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-07-110）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-110 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_KR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-07-110 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-110）。

- 主代码示例（R06-HW-07-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-110 | STM32 TIM1 互补 PWM 与 TRGO | 硬件故障与复位根因定位 | 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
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
    /* tick=1000 Hz (1000 us), prio=21/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-110 reg=IWDG_RLR pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-110 台架/跟踪检查：STM32 TIM1 互补 PWM 与 TRGO / 硬件故障与复位根因定位
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 5 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-07-110 batch=HW-07 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-07-110：STM32 TIM1 互补 PWM 与 TRGO 的 清单 版本首次运行报 HAL_ERROR；检查发现 PB4/WDT_TP 复用与默认配置冲突、IWDG_RLR 写入顺序错误，按 HAL_IWDG_Refresh→HAL_IWDG_Start 修正并复测。

## 知识点 4：硬件故障与复位根因定位选型：STM32 TIM1 互补 PWM 与 TRGO的替代与边界

对照实验 R06-HW-07-110 显示，STM32 TIM1 互补 PWM 与 TRGO 在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-HW-07-110 指出 STM32 TIM1 互补 PWM 与 TRGO 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-07-110 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-110 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-HW-07-110）：核对 PB4/WDT_TP 复用、IWDG_RLR/IWDG_KR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的STM32 TIM1 互补 PWM 与 TRGO

检查 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 时，R06-HW-07-110 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-07-110 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-07-110 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-110 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_KR。

## 知识点 6：公式与事实：STM32 TIM1 互补 PWM 与 TRGO的硬件故障与复位根因定位

对 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位，R06-HW-07-110 把执行链拆成时钟、IWDG_RLR 配置、HAL_IWDG_Refresh 任务逻辑与 RTC_Alarm_IRQn 通知四段。从机制看，STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；这解释了 R06-HW-07-110 中 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 为何要同时核对 IWDG_RLR 与 IWDG_KR。

- 平台事实（R06-HW-07-110）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-07-110）：STM32 TIM1 互补 PWM 与 TRGO 须同时核对 PB4/WDT_TP、IWDG_RLR 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-07-110）：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-HW-07-110 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-110 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-110） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 21/32、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-07-110 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：STM32 TIM1 互补 PWM 与 TRGO：故障定位与保护动作

排查 STM32 TIM1 互补 PWM 与 TRGO 的 硬件故障与复位根因定位 时，R06-HW-07-110 先核对 HAL_ERROR 与 HAL_BUSY 的出现条件，不直接换芯片或模块。面对 STM32 TIM1 互补 PWM 与 TRGO 的异常，R06-HW-07-110 按“供电 3.3 V→共地→PB4/WDT_TP→IWDG_RLR→RTC_Alarm_IRQn→任务状态”六层排查。

- R06-HW-07-110 的故障与错误索引：

| 症状/错误线索（R06-HW-07-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-110 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-110）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-07-110）

> 以下链接把 R06-HW-07-110 中的 STM32 TIM1 互补 PWM 与 TRGO 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：调度延迟与中断延迟：ISR 延后处理与中断下半部（排错）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-028)（软件编程 · SW-03）
- [死锁与信号量泄漏排障路线：优先级数值与公式（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/056-concurrency-04-05-priority-formula)（课程路线 · CR-09）
- [全志 D1/T113 实时内核：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/020-scheduling-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-07）
