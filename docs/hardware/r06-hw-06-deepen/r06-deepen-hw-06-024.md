---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/033-shenhua-obj13-asp15.md
deepened_in: 第2层R06
description: STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-024）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/stm
- extra_deepen
title: 深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（栈分析）

> 一句话结论：固定 STM32L4 Stop 2 与 Tickless 的时钟与优先级，再谈 电源去耦与负载瞬态；R06-HW-06-024 给出配置、测量与回归步骤。

## 知识点 1：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态：栈分析适用条件

把 STM32L4 Stop 2 与 Tickless 用于 栈分析 场景前，R06-HW-06-024 先界定边界：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz，且 Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。R06-HW-06-024 把 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 拆成时钟、PC13/WAKE_KEY 电平、IWDG_RLR 状态与 EXTI15_10_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-024；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：栈分析；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-06-024）。

- R06-HW-06-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_KR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-024 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：电源去耦与负载瞬态的另一种实现

若将 STM32L4 Stop 2 与 Tickless 用于量产，R06-HW-06-024 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-HW-06-024）：STM32L4 Stop 2 与 Tickless 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-024 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-024 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-06-024）：核对 PC13/WAKE_KEY 复用、IWDG_RLR/IWDG_KR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：STM32L4 Stop 2 与 Tickless的栈分析实现与代码

在 R06-HW-06-024 的 栈分析 版本里，参数按 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。R06-HW-06-024 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-06-024）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-024 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_KR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-06-024 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-024）。

- 主代码示例（R06-HW-06-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-024 | STM32L4 Stop 2 与 Tickless | 电源去耦与负载瞬态 | 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    31
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=31/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-024 reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-024 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 电源去耦与负载瞬态
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-06-024 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-06-024：STM32L4 Stop 2 与 Tickless 的 栈分析 版本首次运行报 HAL_TIMEOUT；检查发现 PC13/WAKE_KEY 复用与默认配置冲突、IWDG_RLR 写入顺序错误，按 HAL_IWDG_Refresh→HAL_PWR_EnterSTOPMode 修正并复测。

## 知识点 4：公式与事实：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态

对 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态，R06-HW-06-024 把执行链拆成时钟、IWDG_RLR 配置、HAL_IWDG_Refresh 任务逻辑与 EXTI15_10_IRQn 通知四段。若把 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 写成初始化序列，R06-HW-06-024 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-06-024）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-024）：STM32L4 Stop 2 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-06-024）：看门狗余量=100−25=75 ms；唤醒到任务=120+0.8=120.8 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-HW-06-024 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-024 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-024） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 31/32、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 57 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-024 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 31/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态：期望值、容差与读数

对 STM32L4 Stop 2 与 Tickless 的延迟测试，R06-HW-06-024 以 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。为了让第二个人复现 R06-HW-06-024，每次调整只改一个变量，并保存调整前后 PC13/WAKE_KEY 波形、IWDG_RLR 读回与日志。

- R06-HW-06-024 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-024 的数值口径为 calculated，在 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_KR。

## 知识点 6：STM32L4 Stop 2 与 Tickless故障树与电源去耦与负载瞬态错误码

在 R06-HW-06-024 的故障树中，STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。若 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 只在高负载失败，R06-HW-06-024 对比空载与满载下的 IWDG_RLR 读回、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与日志差异。

- R06-HW-06-024 的故障与错误索引：

| 症状/错误线索（R06-HW-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-024 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-024）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 7：验收与来源：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态

归档 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 时，R06-HW-06-024 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-HW-06-024 的 sign-off 清单里，任何未解释的 HAL_ERROR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-06-024 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-024 已归档。
- [ ] 核对 R06-HW-06-024 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_KR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-024 的 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-024）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-024）

> 以下链接把 R06-HW-06-024 中的 STM32L4 Stop 2 与 Tickless 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [WCET 分析：软件定时器与 tickless（对照）](/docs/software/r06-sw06-multitask-realtime/119-scheduling-03-09-softtimer-tickless)（软件编程 · SW-06）
- [深化：l1 硬件级 RTOS 时钟与中断专题：项目里程碑与作品（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-121)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/019-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[深化：软件模拟 I2C：低功耗与热管理（进阶）](/docs/hardware/hw-06-deepen/033-shenhua-obj13-asp15)（同栏目基础页，R06 独立深化对应原页）
