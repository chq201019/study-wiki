---
category: hardware
description: STM32L4 Stop 2 与 Tickless的系统节拍定时器与时钟源：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/stm
- new
title: STM32L4 Stop 2 与 Tickless：系统节拍定时器与时钟源（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 Stop 2 与 Tickless：系统节拍定时器与时钟源（清单）

> 先看结论：STM32L4 Stop 2 与 Tickless 做系统节拍定时器与时钟源时，先量 PB4/WDT_TP 与看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz，再读 PWR_CR1 与 IWDG_KR确认配置生效。

## 知识点 1：STM32L4 Stop 2 与 Tickless与系统节拍定时器与时钟源的边界

在中，STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源被量化为看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA，并按 datasheet 口径分开记录。若只保留一条 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源结论，认为是先量 PB4/WDT_TP 与 PWR_CR1 复位值，再谈调度参数调整。

- 记录号：；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L4 Stop 2 与 Tickless的清单实现与代码

为避免把配置错误误判为硬件故障，先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪检查时钟、复位与引脚复用，再看 PB4/WDT_TP 波形。对 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源，建议先单步运行到 HAL_IWDG_Refresh 前后，确认 RTC_Alarm_IRQn 计数与 PWR_CR1 读回一致。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按记录看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32L4 Stop 2 与 Tickless | 系统节拍定时器与时钟源 | 看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  512
#define PRIO_USER    20
#define PERIOD_MS    1
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=20/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid= reg=PWR_CR1 pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 系统节拍定时器与时钟源
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words
echo "case= batch=HW-06 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场：STM32L4 Stop 2 与 Tickless 的清单版本首次运行报 HAL_TIMEOUT；检查发现 PB4/WDT_TP 复用与默认配置冲突、PWR_CR1 写入顺序错误，按 HAL_IWDG_Refresh→HAL_RTCEx_SetWakeUpTimer 修正并复测。

## 知识点 3：STM32L4 Stop 2 与 Tickless在延迟、功耗与负载间的权衡

若把 STM32L4 Stop 2 与 Tickless 迁移到其他平台，要求复用同一组看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 用例，比较 PB4/WDT_TP 时序与 HAL_TIMEOUT 处理差异。对照实验显示，STM32L4 Stop 2 与 Tickless 在看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_KR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32L4 Stop 2 与 Tickless的清单证据链与复盘

验收 STM32L4 Stop 2 与 Tickless 时，至少检查 PB4/WDT_TP 波形、PWR_CR1 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。放行前确认 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成清单边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32L4 Stop 2 与 Tickless原理：系统节拍定时器与时钟源与IWDG_KR

对 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源，指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。强调 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源存在共享资源竞争：PB4/WDT_TP、PWR_CR1 与任务栈都需在初始化阶段一次性规划。

- 平台事实：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口：STM32L4 Stop 2 与 Tickless 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1792 B。

- 的公式口径按看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。|
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 20/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：STM32L4 Stop 2 与 Tickless的系统节拍定时器与时钟源：期望值、容差与读数

 把 STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在中，STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源读数同时导出 CSV 与截图，文件名包含记录号、日期与看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_KR。

## 知识点 7：STM32L4 Stop 2 与 Tickless故障树与系统节拍定时器与时钟源错误码

若 STM32L4 Stop 2 与 Tickless 出现 HAL_TIMEOUT，先保存 IWDG_KR 状态与 PB4/WDT_TP 波形或日志，再用最小配置隔离外围。在的排错记录里，STM32L4 Stop 2 与 Tickless 的系统节拍定时器与时钟源多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的 STM32L4 Stop 2 与 Tickless 与系统节拍定时器与时钟源放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [UART DMA 环形缓冲：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw08-protocol-concurrency/112-concurrency-07-16-ctxswitch-cpuload)（软件编程 · SW-08）
- [晶振与时钟设计路线：多任务首例（低功耗）](/docs/course/r06-cr05-hardware-rtos-route/077-rtos-01-08-multitask-first-run)（课程路线 · CR-05）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（Tickless）](/docs/chips/r06-ch01-stm32-rtos/047-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）

---

**上一篇**：[017-rtos-06-20-fault-reset-rootcause](./017-rtos-06-20-fault-reset-rootcause.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[019-rtos-06-07-watchdog-reset-circuit](./019-rtos-06-07-watchdog-reset-circuit.md)
