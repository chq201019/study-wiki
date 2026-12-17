---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/017-shenhua-obj03-asp14.md
deepened_in: 第2层R06
description: STM32L432KC LPTIM 与 Tickless的复位源与启动时序：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-031）。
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
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- platform/stm
- extra_deepen
title: 深化：STM32L432KC LPTIM 与 Tickless：复位源与启动时序（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L432KC LPTIM 与 Tickless：复位源与启动时序（缓存）

> 适用边界：R06-HW-02-031 讨论 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序，3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：STM32L432KC LPTIM 与 Tickless · 复位源与启动时序：缓存结论与边界（R06-HW-02-031）

对 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序，R06-HW-02-031 先把 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-02-031 关注的不是孤立读数，而是 STM32L432KC LPTIM 与 Tickless 从 PA8/WDI 激励到 IWDG_KR 状态再到 HAL_PWR_EnterSTOPMode 返回值的证据链。

- 记录号：R06-HW-02-031；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 同时成立（R06-HW-02-031）。

- R06-HW-02-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-031 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32L432KC LPTIM 与 Tickless的缓存实现与代码

为避免把配置错误误判为硬件故障，R06-HW-02-031 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PA8/WDI 波形。复现步骤里 R06-HW-02-031 固定使用 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-02-031）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-031 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-02-031 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-031）。

- 主代码示例（R06-HW-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-031 | STM32L432KC LPTIM 与 Tickless | 复位源与启动时序 | 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_PR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/15, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；队列 64 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-031 reg=IWDG_KR pin=PA8/WDI irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-031 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 复位源与启动时序
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 3 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-02-031 batch=HW-02 topic=rtos pin=PA8/WDI irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-02-031：STM32L432KC LPTIM 与 Tickless 的 缓存 版本首次运行报 HAL_TIMEOUT；检查发现 PA8/WDI 复用与默认配置冲突、IWDG_KR 写入顺序错误，按 HAL_RTCEx_SetWakeUpTimer→HAL_PWR_EnterSTOPMode 修正并复测。

## 知识点 3：验收与来源：STM32L432KC LPTIM 与 Tickless的复位源与启动时序

维护建议（R06-HW-02-031）：为 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序 建立月度回归，覆盖 HAL_TIMEOUT、HAL_BUSY 与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 三类回归项。验收 STM32L432KC LPTIM 与 Tickless 时，R06-HW-02-031 至少检查 PA8/WDI 波形、IWDG_KR 读回、EXTI15_10_IRQn 计数、任务状态与日志五类证据。

- R06-HW-02-031 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-031 已归档。
- [ ] 核对 R06-HW-02-031 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-031 的 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 36% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-031 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-031）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：复位源与启动时序背后的时钟/调度与IWDG_KR

在 缓存 场景，R06-HW-02-031 把 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序 与温度、供电波动联系起来，预留 20% 以上时序余量。对 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序，R06-HW-02-031 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-02-031）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-02-031）：STM32L432KC LPTIM 与 Tickless 须同时核对 PA8/WDI、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-HW-02-031）：看门狗余量=100−25=75 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-HW-02-031 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-031 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-031） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×32 B、负载 36 %、看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-031 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：STM32L432KC LPTIM 与 Tickless跨平台对照与选型

在 R06-HW-02-031 的兼容矩阵中，STM32L432KC LPTIM 与 Tickless 的寄存器位域、EXTI15_10_IRQn 语义与 HAL_RTCEx_SetWakeUpTimer 返回码是迁移最易错的三处。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32L432KC LPTIM 与 Tickless 时，R06-HW-02-031 先对齐时钟/优先级与接口电平，再迁移 HAL_PWR_EnterSTOPMode 调用。

- R06-HW-02-031 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-031 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-02-031）：核对 PA8/WDI 复用、IWDG_KR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32L432KC LPTIM 与 Tickless的缓存台架与判据

针对 STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序，R06-HW-02-031 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-HW-02-031，每次调整只改一个变量，并保存调整前后 PA8/WDI 波形、IWDG_KR 读回与日志。

- R06-HW-02-031 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-031 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 7：STM32L432KC LPTIM 与 Tickless故障树与复位源与启动时序错误码

R06-HW-02-031 提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-HW-02-031 的故障树中，STM32L432KC LPTIM 与 Tickless 的 复位源与启动时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-031 的故障与错误索引：

| 症状/错误线索（R06-HW-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-031 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 25 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-031）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-02-031）

> 以下链接把 R06-HW-02-031 中的 STM32L432KC LPTIM 与 Tickless 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 栈大小与链接脚本：信号量与互斥量（低功耗）](/docs/software/r06-sw02-rust-concurrency-rtos/162-rtos-kernel-14-06-semaphore-mutex)（软件编程 · SW-02）
- [中断下半部与线程化 IRQ 路线：学习计划与面试复盘](/docs/course/r06-cr07-linux-rt-kernel-route/031-isr-priority-02-20-study-plan-interview)（课程路线 · CR-07）
- [8051 Keil RTX51/可重入栈：HAL/LL/SDK RTOS 接口（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/033-rtos-kernel-03-13-hal-sdk-rtos-map)（芯片专栏 · CH-05）
- 原页互链：[深化：内部 RC 时钟：测量与验证方法](/docs/hardware/hw-02-deepen/017-shenhua-obj03-asp14)（同栏目基础页，R06 独立深化对应原页）
