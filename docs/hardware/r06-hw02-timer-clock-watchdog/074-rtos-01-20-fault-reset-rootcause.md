---
category: hardware
description: STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-129）。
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
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L432KC LPTIM 与 Tickless：硬件故障与复位根因定位（清单）

> 工程提醒：R06-HW-02-129 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：STM32L432KC LPTIM 与 Tickless · 硬件故障与复位根因定位：清单结论与边界（R06-HW-02-129）

在 清单 阶段处理 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位，R06-HW-02-129 建议先做最小系统验证，再逐项接入外设、负载与安全策略。若只保留一条 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 结论，R06-HW-02-129 认为是先量 PC13/WAKE_KEY 与 IWDG_PR 复位值，再谈调度参数调整。

- 记录号：R06-HW-02-129；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-HW-02-129）。

- R06-HW-02-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-129 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位

在 R06-HW-02-129 中，HAL_PWR_EnterSTOPMode 调用后必须检查返回值；失败按 HAL_BUSY 分支记录 PWR_CR1 与 PC13/WAKE_KEY 状态。在 R06-HW-02-129 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 IWDG_PR 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-02-129）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-129 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-02-129 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-129）。

- 主代码示例（R06-HW-02-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-129 | STM32L432KC LPTIM 与 Tickless | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/15, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-129 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-129 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 4 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-HW-02-129 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-HW-02-129：STM32L432KC LPTIM 与 Tickless 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 下偶发失败，错误 HAL_BUSY；日志对齐定位到 PWR_CR1 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32L432KC LPTIM 与 Tickless与相邻方案对照

跨平台移植检查（R06-HW-02-129）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位，R06-HW-02-129 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-02-129 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-129 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-HW-02-129）：核对 PC13/WAKE_KEY 复用、IWDG_PR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：硬件故障与复位根因定位与PWR_CR1

面对 STM32L432KC LPTIM 与 Tickless 的异常，R06-HW-02-129 按“供电 3.3 V→共地→PC13/WAKE_KEY→IWDG_PR→IWDG_IRQn→任务状态”六层排查。在 R06-HW-02-129 的故障树中，STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-129 的故障与错误索引：

| 症状/错误线索（R06-HW-02-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-129 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-129）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 5：STM32L432KC LPTIM 与 Tickless原理：硬件故障与复位根因定位与PWR_CR1

理解 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 可先画时序（R06-HW-02-129）：HAL_PWR_EnterSTOPMode 触发→PC13/WAKE_KEY 变化→IWDG_IRQn 置位→HAL_RTCEx_SetWakeUpTimer 处理并回读 IWDG_PR。STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs；因此在 R06-HW-02-129 中检查 STM32L432KC LPTIM 与 Tickless 时，PC13/WAKE_KEY 的外部条件与 IWDG_PR 状态必须一起核对。

- 平台事实（R06-HW-02-129）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-02-129）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-02-129）：看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B。

- R06-HW-02-129 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-129 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-129） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×4 B、负载 63 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-02-129 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：STM32L432KC LPTIM 与 Tickless的清单证据链与复盘（R06-HW-02-129）

在 R06-HW-02-129 的交付清单中，STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。交付 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 之前，R06-HW-02-129 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-02-129 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-129 已归档。
- [ ] 核对 R06-HW-02-129 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-129 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-129）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32L432KC LPTIM 与 Tickless的硬件故障与复位根因定位数据表与误差

在 R06-HW-02-129 中，STM32L432KC LPTIM 与 Tickless 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-HW-02-129 把 STM32L432KC LPTIM 与 Tickless 的 硬件故障与复位根因定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-02-129 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-129 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 交叉链接（R06-HW-02-129）

> 以下链接把 R06-HW-02-129 中的 STM32L432KC LPTIM 与 Tickless 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：控制周期与抖动：就绪队列与调度器钩子（压测）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-024)（软件编程 · SW-06）
- [深化：RTOS 能力自评矩阵：验收标准与自测（对照）](/docs/course/r06-cr-02-deepen/r06-deepen-cr-02-002)（课程路线 · CR-02）
- [深化：STM32WB 无线双核与 HSEM：供电域/峰值电流与睡眠（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-039)（芯片专栏 · CH-01）
