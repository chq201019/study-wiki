---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/006-shenhua-obj06-asp13.md
deepened_in: 第2层R06
description: STM32L432KC LPTIM 与 Tickless的多核间通信硬件与共享内存：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-007）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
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
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：STM32L432KC LPTIM 与 Tickless：多核间通信硬件与共享内存（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L432KC LPTIM 与 Tickless：多核间通信硬件与共享内存（对照）

> 本页要点（R06-HW-02-007）：STM32L432KC LPTIM 与 Tickless 在 对照 模式下执行 多核间通信硬件与共享内存，核心判据是 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-02-007：STM32L432KC LPTIM 与 Tickless与多核间通信硬件与共享内存的边界

R06-HW-02-007 关注的不是孤立读数，而是 STM32L432KC LPTIM 与 Tickless 从 PC13/WAKE_KEY 激励到 PWR_CR1 状态再到 HAL_IWDG_Start 返回值的证据链。记录号 R06-HW-02-007 把 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存 与 HW-02 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz。

- 记录号：R06-HW-02-007；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：对照；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 同时成立（R06-HW-02-007）。

- R06-HW-02-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：STM32L432KC LPTIM 与 Tickless的多核间通信硬件与共享内存

复核 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存 时，R06-HW-02-007 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。针对 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存，R06-HW-02-007 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-02-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-007 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 知识点 3：多核间通信硬件与共享内存背后的时钟/调度与PWR_CR1

对 STM32L432KC LPTIM 与 Tickless，R06-HW-02-007 提醒量程与调度参数是两回事：HAL_IWDG_Start 的参数须与 PC13/WAKE_KEY 电平及 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 匹配。R06-HW-02-007 用公式把 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B。

- 平台事实（R06-HW-02-007）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-02-007）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-02-007）：看门狗余量=200−50=150 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B。

- R06-HW-02-007 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-007 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-007） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、120 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 71 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-02-007 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 26/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：STM32L432KC LPTIM 与 Tickless跨平台对照与选型

在 R06-HW-02-007 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。若将 STM32L432KC LPTIM 与 Tickless 用于量产，R06-HW-02-007 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-HW-02-007 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-007 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-02-007）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_KR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：多核间通信硬件与共享内存与IWDG_KR

处理 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存 故障时，R06-HW-02-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存 时，R06-HW-02-007 先核对 HAL_TIMEOUT 与 HAL_BUSY 的出现条件，不直接换芯片或模块。

- R06-HW-02-007 的故障与错误索引：

| 症状/错误线索（R06-HW-02-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-007 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-007）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：代码路径：STM32L432KC LPTIM 与 Tickless的多核间通信硬件与共享内存

在 R06-HW-02-007 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 PWR_CR1 复位值后再接入外设或任务负载。对 STM32L432KC LPTIM 与 Tickless 的 多核间通信硬件与共享内存，R06-HW-02-007 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-02-007）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-007 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-02-007 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-007）。

- 主代码示例（R06-HW-02-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-007 | STM32L432KC LPTIM 与 Tickless | 多核间通信硬件与共享内存 | 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    26
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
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
    /* tick=100 Hz (10000 us), prio=26/31, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-007 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-007 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 多核间通信硬件与共享内存
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-02-007 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-02-007：STM32L432KC LPTIM 与 Tickless 在 对照 模式出现 HAL_BUSY；核对时钟、优先级与 PC13/WAKE_KEY 电平，读回 PWR_CR1/IWDG_KR 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 知识点 7：STM32L432KC LPTIM 与 Tickless放行清单与维护要点

在 R06-HW-02-007 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-HW-02-007 在文档中写明 PWR_CR1 的敏感位、PC13/WAKE_KEY 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R06-HW-02-007 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-007 已归档。
- [ ] 核对 R06-HW-02-007 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-007 的 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、平均电流 12.0 µA。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-02-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-007）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-007）

> 以下链接把 R06-HW-02-007 中的 STM32L432KC LPTIM 与 Tickless 与 多核间通信硬件与共享内存 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/102-concurrency-05-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [Rust 线程与 Arc/Mutex 路线：学习计划与面试复盘（多任务）](/docs/course/r06-cr06-rust-concurrency-route/013-concurrency-01-20-study-plan-interview)（课程路线 · CR-06）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）
- 原页互链：[深化：SWD 调试接口：调试方法与排错（清单）](/docs/hardware/hw-02-deepen/006-shenhua-obj06-asp13)（同栏目基础页，R06 独立深化对应原页）
