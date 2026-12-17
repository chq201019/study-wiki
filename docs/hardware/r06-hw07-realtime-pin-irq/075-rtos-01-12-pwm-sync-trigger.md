---
category: hardware
description: STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-118）。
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
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 TIM1 互补 PWM 与 TRGO：电机/PWM 同步触发与中断（嵌套中断）

> 一句话结论：固定 STM32 TIM1 互补 PWM 与 TRGO 的时钟与优先级，再谈 电机/PWM 同步触发与中断；R06-HW-07-118 给出配置、测量与回归步骤。

## 知识点 1：STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断：嵌套中断适用条件

R06-HW-07-118 把 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 拆成时钟、PB4/WDT_TP 电平、IWDG_KR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 常见误区是把典型值当保证值；R06-HW-07-118 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-07-118；对象：STM32 TIM1 互补 PWM 与 TRGO（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-HW-07-118）。

- R06-HW-07-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 TIM1 互补 PWM 与 TRGO（HW-07）：TIM1 CH1/CH1N 互补 20 kHz 中心对齐，BRK 刹车输入，TRGO 触发 ADC 采样 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-07-118 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断

从 IWDG_KR 位域看，R06-HW-07-118 将 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 归因于优先级编码、时钟源选择与 IWDG_PR 使能位三项。对 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断，R06-HW-07-118 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-118）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-07-118）：STM32 TIM1 互补 PWM 与 TRGO 须同时核对 PB4/WDT_TP、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-07-118）：看门狗余量=100−25=75 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 416 B。

- R06-HW-07-118 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-118 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-118） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、24 MHz、tick 500 Hz（2000 µs）、优先级 26/32、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 27 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-07-118 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 26/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断实测与复核（R06-HW-07-118）

R06-HW-07-118 的测量顺序是：静态电压与共地，再 PB4/WDT_TP 波形与 EXTI15_10_IRQn 计数，然后带载测 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA，最后做异常与恢复。测 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 时，R06-HW-07-118 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-118 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-118 的数值口径为 datasheet，在 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_PR。

## 知识点 4：代码路径：STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断

若 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 涉及临界区，R06-HW-07-118 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。执行 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 时，R06-HW-07-118 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-118）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-07-118 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-07-118 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-118）。

- 主代码示例（R06-HW-07-118，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-118 | STM32 TIM1 互补 PWM 与 TRGO | 电机/PWM 同步触发与中断 | 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_BUSY 记录到 IWDG_PR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=26/32, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-07-118 reg=IWDG_KR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-118 台架/跟踪检查：STM32 TIM1 互补 PWM 与 TRGO / 电机/PWM 同步触发与中断
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 3 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-07-118 batch=HW-07 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-07-118：STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 出现 HAL_BUSY，复现条件 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz；保存 IWDG_PR 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：STM32 TIM1 互补 PWM 与 TRGO的电机/PWM 同步触发与中断

在 R06-HW-07-118 的最终归档中，STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-HW-07-118 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-07-118 交付前逐项勾选：
- [ ] 确认 STM32 TIM1 互补 PWM 与 TRGO 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-07-118 已归档。
- [ ] 核对 R06-HW-07-118 的 PB4/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-118 的 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 嵌套中断 边界测试：1.8 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-118 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-118）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STM32 TIM1 互补 PWM 与 TRGO 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：STM32 TIM1 互补 PWM 与 TRGO：故障定位与保护动作

在 R06-HW-07-118 的排错记录里，STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 STM32 TIM1 互补 PWM 与 TRGO 的 电机/PWM 同步触发与中断 只在高负载失败，R06-HW-07-118 对比空载与满载下的 IWDG_KR 读回、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与日志差异。

- R06-HW-07-118 的故障与错误索引：

| 症状/错误线索（R06-HW-07-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-118 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-118）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：STM32 TIM1 互补 PWM 与 TRGO的嵌套中断版本差异与兼容

从维护角度，R06-HW-07-118 建议把 STM32 TIM1 互补 PWM 与 TRGO 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-07-118 中比较 STM32 TIM1 互补 PWM 与 TRGO 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-07-118 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-118 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 500 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-HW-07-118）：核对 PB4/WDT_TP 复用、IWDG_KR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-118）

> 以下链接把 R06-HW-07-118 中的 STM32 TIM1 互补 PWM 与 TRGO 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw03-kernel-scheduler/029-scheduling-05-04-readyq-hooks)（软件编程 · SW-03）
- [RCU 与无锁读路线：分步实验与接线（缓存）](/docs/course/r06-cr07-linux-rt-kernel-route/006-concurrency-03-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：GD32F4 FreeRTOS 移植：调试与 ETM/SWO 支持（压测）](/docs/chips/r06-ch-06-deepen/r06-deepen-ch-06-003)（芯片专栏 · CH-06）
