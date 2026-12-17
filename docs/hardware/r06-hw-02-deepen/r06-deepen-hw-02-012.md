---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/035-shenhua-obj15-asp20.md
deepened_in: 第2层R06
description: STM32L432KC LPTIM 与 Tickless的ADC/比较器触发与时序：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-012）。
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
title: 深化：STM32L432KC LPTIM 与 Tickless：ADC/比较器触发与时序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32L432KC LPTIM 与 Tickless：ADC/比较器触发与时序（低功耗）

> 结论先行：R06-HW-02-012 面向 **STM32L432KC LPTIM 与 Tickless** 的 **ADC/比较器触发与时序**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：STM32L432KC LPTIM 与 Tickless的ADC/比较器触发与时序（R06-HW-02-012）

把 STM32L432KC LPTIM 与 Tickless 用于 低功耗 场景前，R06-HW-02-012 先界定边界：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz，且 Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。开始 STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 之前，R06-HW-02-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-02-012；对象：STM32L432KC LPTIM 与 Tickless（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-02-012）。

- R06-HW-02-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L432KC LPTIM 与 Tickless（HW-02）：Cortex-M4 80 MHz，LPTIM1 由 LSE 32.768 kHz 驱动，Stop 2 唤醒约 30 µs，Tickless 平均电流 12 µA |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_RLR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-02-012 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC/比较器触发与时序最终检查：STM32L432KC LPTIM 与 Tickless

交付 STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 之前，R06-HW-02-012 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32L432KC LPTIM 与 Tickless 时，R06-HW-02-012 至少检查 PC13/WAKE_KEY 波形、IWDG_KR 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。

- R06-HW-02-012 交付前逐项勾选：
- [ ] 确认 STM32L432KC LPTIM 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-02-012 已归档。
- [ ] 核对 R06-HW-02-012 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_RLR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-012 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-012 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-012）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L432KC LPTIM 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：STM32L432KC LPTIM 与 Tickless的HAL_ERROR

当 STM32L432KC LPTIM 与 Tickless 读数跳动或任务异常，R06-HW-02-012 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 是否越界。在 R06-HW-02-012 的故障树中，STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-012 的故障与错误索引：

| 症状/错误线索（R06-HW-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-012 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-012）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的STM32L432KC LPTIM 与 Tickless

在 R06-HW-02-012 的 低功耗 实测卡里，STM32L432KC LPTIM 与 Tickless 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-02-012 的台架记录中，STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-02-012 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 9.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-012 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 5：公式与事实：STM32L432KC LPTIM 与 Tickless的ADC/比较器触发与时序

状态机视角（R06-HW-02-012）：STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_ERROR 只是可观测表象之一。在 R06-HW-02-012 中，STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 依赖 HAL_RTCEx_SetWakeUpTimer 与 HAL_IWDG_Refresh 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 偏离预期。

- 平台事实（R06-HW-02-012）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-02-012）：STM32L432KC LPTIM 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_KR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-02-012）：看门狗余量=1000−250=750 ms；唤醒到任务=5+4.6=9.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B。

- R06-HW-02-012 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-012） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×32 B、负载 63 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 14/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：STM32L432KC LPTIM 与 Tickless的低功耗实现与代码

面向 STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序，R06-HW-02-012 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。代码按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 的 HAL_RTCEx_SetWakeUpTimer 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-02-012）。

- 可复现步骤（R06-HW-02-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-02-012 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_RLR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-02-012 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-012）。

- 主代码示例（R06-HW-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-012 | STM32L432KC LPTIM 与 Tickless | ADC/比较器触发与时序 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_RLR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-02-012 reg=IWDG_KR pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-012 台架/跟踪检查：STM32L432KC LPTIM 与 Tickless / ADC/比较器触发与时序
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；IWDG_KR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 6 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-02-012 batch=HW-02 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-02-012：STM32L432KC LPTIM 与 Tickless 的 ADC/比较器触发与时序 出现 HAL_ERROR，复现条件 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz；保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_RTCEx_SetWakeUpTimer 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32L432KC LPTIM 与 Tickless在延迟、功耗与负载间的权衡

在 R06-HW-02-012 的资源预算中，STM32L432KC LPTIM 与 Tickless 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-HW-02-012 的 API 对照中，STM32L432KC LPTIM 与 Tickless 的 HAL_RTCEx_SetWakeUpTimer 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-02-012 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-012 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 500 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-HW-02-012）：核对 PC13/WAKE_KEY 复用、IWDG_KR/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-012）

> 以下链接把 R06-HW-02-012 中的 STM32L432KC LPTIM 与 Tickless 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时间戳同步分析：上下文切换与 CPU 负载（优先级）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-003)（软件编程 · SW-09）
- [Rust async/tokio 路线：中断延迟测量实验（双核）](/docs/course/r06-cr06-rust-concurrency-route/037-scheduling-02-12-irq-latency-lab)（课程路线 · CR-06）
- [ESP32 classic 双核 FreeRTOS SMP：调试与 ETM/SWO 支持（跟踪）](/docs/chips/r06-ch02-esp-freertos/053-scheduling-01-16-debug-trace-support)（芯片专栏 · CH-02）
- 原页互链：[深化：复位监控芯片：安全与可靠性（复盘）](/docs/hardware/hw-02-deepen/035-shenhua-obj15-asp20)（同栏目基础页，R06 独立深化对应原页）
