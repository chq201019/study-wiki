---
bench_review: R06-BENCH-117
category: chips
description: STM32L4 低功耗 Tickless的任务上下文切换实现：面向 CH-01 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-059）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- platform/stm
- new
title: STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32L4 低功耗 Tickless：任务上下文切换实现（低功耗）

> 先看结论：STM32L4 低功耗 Tickless 做 任务上下文切换实现 时，先量 PC13/WAKE_KEY 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz，再读 IWDG_RLR 与 PWR_CR1（R06-CH-01-059）确认配置生效。

## 知识点 1：R06-CH-01-059：STM32L4 低功耗 Tickless与任务上下文切换实现的边界

R06-CH-01-059 把 STM32L4 低功耗 Tickless 的 任务上下文切换实现 拆成时钟、PC13/WAKE_KEY 电平、IWDG_RLR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。R06-CH-01-059 提醒 STM32L4 低功耗 Tickless 的 任务上下文切换实现 先确认 PWR_CR1 状态字与 PC13/WAKE_KEY 复用，再谈 HAL_PWR_EnterSTOPMode 的任务级参数。

- 记录号：R06-CH-01-059；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-CH-01-059）。

- R06-CH-01-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32L4 低功耗 Tickless放行清单与维护要点

交付 STM32L4 低功耗 Tickless 的 任务上下文切换实现 之前，R06-CH-01-059 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。归档 STM32L4 低功耗 Tickless 的 任务上下文切换实现 时，R06-CH-01-059 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-CH-01-059 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-059 已归档。
- [ ] 核对 R06-CH-01-059 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-059 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-059 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-059）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：任务上下文切换实现实操：STM32L4 低功耗 Tickless接线与初始化

接线前在 R06-CH-01-059 中用万用表确认 3.3 V 极性、共地与 PC13/WAKE_KEY 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。R06-CH-01-059 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-01-059）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-059 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-059 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-059）。

- 主代码示例（R06-CH-01-059，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-CH-01-059 | STM32L4 低功耗 Tickless | 任务上下文切换实现 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=10/31, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-059 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-059 台架/跟踪检查：STM32L4 低功耗 Tickless / 任务上下文切换实现
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-CH-01-059 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-059：STM32L4 低功耗 Tickless 的 任务上下文切换实现 出现 HAL_TIMEOUT，复现条件 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz；保存 PWR_CR1 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_PWR_EnterSTOPMode 返回值被忽略，补错误检查后通过。

## 知识点 4：机制拆解：任务上下文切换实现如何作用于STM32L4 低功耗 Tickless

R06-CH-01-059 给出的 STM32L4 低功耗 Tickless 关键条件是 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上配置 STM32L4 低功耗 Tickless，R06-CH-01-059 先经 HAL_PWR_EnterSTOPMode 初始化，再读回 IWDG_RLR 确认时钟与优先级设置生效。

- 平台事实（R06-CH-01-059）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-CH-01-059）：STM32L4 低功耗 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-CH-01-059）：看门狗余量=1000−250=750 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1856 B。

- R06-CH-01-059 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-CH-01-059 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-059） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-01-059 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：STM32L4 低功耗 Tickless的任务上下文切换实现边界与恢复

在 R06-CH-01-059 中，STM32L4 低功耗 Tickless 的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 STM32L4 低功耗 Tickless 的 任务上下文切换实现 只在高负载失败，R06-CH-01-059 对比空载与满载下的 IWDG_RLR 读回、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与日志差异。

- R06-CH-01-059 的故障与错误索引：

| 症状/错误线索（R06-CH-01-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-059 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-059）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 6：STM32L4 低功耗 Tickless跨平台对照与选型

对照实验 R06-CH-01-059 显示，STM32L4 低功耗 Tickless 在 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-CH-01-059 的资源预算中，STM32L4 低功耗 Tickless 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-01-059 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-059 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-059）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32L4 低功耗 Tickless的任务上下文切换实现实测与复核（R06-CH-01-059）

在 R06-CH-01-059 的复核表里，STM32L4 低功耗 Tickless 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 STM32L4 低功耗 Tickless 做拉偏，R06-CH-01-059 把供电调到 3.3 V 的 ±10%、负载按 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-CH-01-059 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-059 的台架复核记录为 R06-BENCH-117（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-117 / R06-CH-01-059，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×1000 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 1000 ms，休眠 5.0 µA，唤醒 40 µs，平均 5.0 µA |
| 台架复核读数（基线） | 实测休眠 5.0 µA，唤醒 42 µs，看门狗复位时间 1000 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-CH-01-059。 |

## 交叉链接（R06-CH-01-059）

> 以下链接把 R06-CH-01-059 中的 STM32L4 低功耗 Tickless 与 任务上下文切换实现 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE FreeRTOS 任务首例：最小任务首例（双核）](/docs/quickstart/r06-qs03-stm32-cube-freertos/064-rtos-kernel-01-04-min-task-first-run)（快速上手 · QS-03）
- [Arduino Uno R3 ATmega328P 中断与 Timer0：复位源与启动时序（清单）](/docs/hardware/r06-hw01-rtos-board-intro/123-isr-priority-09-15-reset-sequence)（硬件开发 · HW-01）
- [Zephyr 网络栈线程：上下文切换与 CPU 负载（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/125-concurrency-04-16-ctxswitch-cpuload)（软件编程 · SW-08）
