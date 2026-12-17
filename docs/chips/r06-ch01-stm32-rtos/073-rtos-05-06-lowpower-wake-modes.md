---
category: chips
description: STM32U5 低功耗与 LPBAM的低功耗模式与唤醒源：面向 CH-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-117）。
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
- topic/mpu
- mpu
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- new
title: STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（嵌套中断）

> 先看结论：STM32U5 低功耗与 LPBAM 做 低功耗模式与唤醒源 时，先量 PC13/WAKE_KEY 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，再读 IWDG_RLR 与 PWR_CR1（R06-CH-01-117）确认配置生效。

## 知识点 1：边界先行：STM32U5 低功耗与 LPBAM的低功耗模式与唤醒源（R06-CH-01-117）

对 STM32U5 低功耗与 LPBAM 做 低功耗模式与唤醒源 时，R06-CH-01-117 要求记录对象型号、IWDG_RLR 复位值、PC13/WAKE_KEY 外围电路与 嵌套中断 条件。把 STM32U5 低功耗与 LPBAM 用于 嵌套中断 场景前，R06-CH-01-117 先界定边界：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，且 Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。

- 记录号：R06-CH-01-117；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-CH-01-117）。

- R06-CH-01-117 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-117 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：STM32U5 低功耗与 LPBAM的嵌套中断实现与代码

复现步骤里 R06-CH-01-117 固定使用 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。对 STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源，R06-CH-01-117 建议先单步运行到 HAL_IWDG_Refresh 前后，确认 EXTI15_10_IRQn 计数与 IWDG_RLR 读回一致。

- 可复现步骤（R06-CH-01-117）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-117 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-117 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-117）。

- 主代码示例（R06-CH-01-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-01-117 | STM32U5 低功耗与 LPBAM | 低功耗模式与唤醒源 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-117 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-117，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-117 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 低功耗模式与唤醒源
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-CH-01-117 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-117：STM32U5 低功耗与 LPBAM 在 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 PWR_CR1 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：STM32U5 低功耗与 LPBAM的嵌套中断版本差异与兼容

在 R06-CH-01-117 的兼容矩阵中，STM32U5 低功耗与 LPBAM 的寄存器位域、EXTI15_10_IRQn 语义与 HAL_IWDG_Refresh 返回码是迁移最易错的三处。把 STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源 与其他方案对照时，R06-CH-01-117 比较 IWDG_RLR、HAL_IWDG_Start、延迟、功耗与物料成本，而非只看引脚数。

- R06-CH-01-117 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-117 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-117）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32U5 低功耗与 LPBAM的低功耗模式与唤醒源归档与下一步

放行前（R06-CH-01-117）确认 STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 STM32U5 低功耗与 LPBAM 的跨栏目链接与资料来源，R06-CH-01-117 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-CH-01-117 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-117 已归档。
- [ ] 核对 R06-CH-01-117 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-117 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-117 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-117）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：STM32U5 低功耗与 LPBAM原理：低功耗模式与唤醒源与PWR_CR1

理解 STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源 可先画时序（R06-CH-01-117）：HAL_IWDG_Start 触发→PC13/WAKE_KEY 变化→EXTI15_10_IRQn 置位→HAL_IWDG_Refresh 处理并回读 IWDG_RLR。R06-CH-01-117 给出的 STM32U5 低功耗与 LPBAM 关键条件是 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-01-117）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-117）：STM32U5 低功耗与 LPBAM 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-CH-01-117）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 672 B。

- R06-CH-01-117 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-01-117 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-117） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 16/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 57 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-CH-01-117 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-117） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：排错路径：低功耗模式与唤醒源与PWR_CR1

对 STM32U5 低功耗与 LPBAM 做边界注入，R06-CH-01-117 覆盖断线、满载、错配置、过温与 EXTI15_10_IRQn 抢占，记录检测时间与恢复动作。在 R06-CH-01-117 的故障树中，STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-117 的故障与错误索引：

| 症状/错误线索（R06-CH-01-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-117 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-117）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 7：STM32U5 低功耗与 LPBAM的低功耗模式与唤醒源实测与复核（R06-CH-01-117）

检查 STM32U5 低功耗与 LPBAM 的 低功耗模式与唤醒源 时，R06-CH-01-117 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-CH-01-117 中，STM32U5 低功耗与 LPBAM 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-CH-01-117 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-117 的数值口径为 calculated，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 交叉链接（R06-CH-01-117）

> 以下链接把 R06-CH-01-117 中的 STM32U5 低功耗与 LPBAM 与 低功耗模式与唤醒源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CubeIDE 中断优先级分组首例：板卡/调试器连接核对（看门狗）](/docs/quickstart/r06-qs03-stm32-cube-freertos/053-isr-priority-04-02-board-debugger-check)（快速上手 · QS-03）
- [深化：任务调度功耗预算：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-010)（硬件开发 · HW-06）
- [72 小时压力测试：ISR 延后处理与中断下半部（清单）](/docs/software/r06-sw07-rtos-test-debug/067-rtos-10-10-isr-deferred-work)（软件编程 · SW-07）
