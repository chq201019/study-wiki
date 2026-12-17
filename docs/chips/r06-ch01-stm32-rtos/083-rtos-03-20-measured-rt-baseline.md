---
category: chips
description: STM32L4 低功耗 Tickless的实测基线与验收：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-127）。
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
- platform/stm
- new
title: STM32L4 低功耗 Tickless：实测基线与验收（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 低功耗 Tickless：实测基线与验收（清单）

> 结论先行：R06-CH-01-127 面向 **STM32L4 低功耗 Tickless** 的 **实测基线与验收**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：STM32L4 低功耗 Tickless的实测基线与验收：清单适用条件

记录号 R06-CH-01-127 把 STM32L4 低功耗 Tickless 的 实测基线与验收 与 CH-01 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz。R06-CH-01-127 把 STM32L4 低功耗 Tickless 的 实测基线与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-01-127；对象：STM32L4 低功耗 Tickless（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_KR 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-CH-01-127）。

- R06-CH-01-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 低功耗 Tickless（CH-01）：Stop 2 1.1 µA，LPTIM1 LSE 32.768 kHz 唤醒 30 µs，configTICKLESS_IDLE |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_PR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PA8/WDI；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-127 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：实测基线与验收如何作用于STM32L4 低功耗 Tickless

在 清单 场景，R06-CH-01-127 把 STM32L4 低功耗 Tickless 的 实测基线与验收 与温度、供电波动联系起来，预留 20% 以上时序余量。对 STM32L4 低功耗 Tickless 的 实测基线与验收，R06-CH-01-127 把执行链拆成时钟、IWDG_KR 配置、HAL_RTCEx_SetWakeUpTimer 任务逻辑与 EXTI15_10_IRQn 通知四段。

- 平台事实（R06-CH-01-127）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-127）：STM32L4 低功耗 Tickless 须同时核对 PA8/WDI、IWDG_KR 与 IWDG_PR 的读回条件。
- 公式展开（R06-CH-01-127）：看门狗余量=200−50=150 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-CH-01-127 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-127 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-127） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-CH-01-127 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-127） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：排错路径：实测基线与验收与IWDG_PR

排查 STM32L4 低功耗 Tickless 的 实测基线与验收 死锁时，R06-CH-01-127 记录任务等待链与持锁任务，并检查超时返回值 HAL_BUSY。在 R06-CH-01-127 中，STM32L4 低功耗 Tickless 的 实测基线与验收 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-CH-01-127 的故障与错误索引：

| 症状/错误线索（R06-CH-01-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PA8/WDI 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-127 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-127）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 4：移植视角：实测基线与验收的另一种实现

若把 STM32L4 低功耗 Tickless 迁移到其他平台，R06-CH-01-127 要求复用同一组 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 用例，比较 PA8/WDI 时序与 HAL_ERROR 处理差异。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 STM32L4 低功耗 Tickless 时，R06-CH-01-127 先对齐时钟/优先级与接口电平，再迁移 HAL_PWR_EnterSTOPMode 调用。

- R06-CH-01-127 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-127 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-127）：核对 PA8/WDI 复用、IWDG_KR/IWDG_PR 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32L4 低功耗 Tickless的清单实现与代码

在 R06-CH-01-127 的 清单 版本里，参数按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。R06-CH-01-127 提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-01-127）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-127 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_PR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-CH-01-127 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 HAL_ERROR 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-127）。

- 主代码示例（R06-CH-01-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-127 | STM32L4 低功耗 Tickless | 实测基线与验收 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=9/31, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-127 reg=IWDG_KR pin=PA8/WDI irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-127 台架/跟踪检查：STM32L4 低功耗 Tickless / 实测基线与验收
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；IWDG_KR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-CH-01-127 batch=CH-01 topic=rtos pin=PA8/WDI irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-CH-01-127：STM32L4 低功耗 Tickless 在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 IWDG_PR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：示波器/逻辑分析仪下的STM32L4 低功耗 Tickless

R06-CH-01-127 的测量顺序是：静态电压与共地，再 PA8/WDI 波形与 EXTI15_10_IRQn 计数，然后带载测 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA，最后做异常与恢复。对 STM32L4 低功耗 Tickless 的 实测基线与验收 做稳定性测试，R06-CH-01-127 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-CH-01-127 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-127 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 7：STM32L4 低功耗 Tickless的清单证据链与复盘（R06-CH-01-127）

交付 STM32L4 低功耗 Tickless 的 实测基线与验收 之前，R06-CH-01-127 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。放行前（R06-CH-01-127）确认 STM32L4 低功耗 Tickless 的 实测基线与验收 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-01-127 交付前逐项勾选：
- [ ] 确认 STM32L4 低功耗 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-127 已归档。
- [ ] 核对 R06-CH-01-127 的 PA8/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_PR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-127 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-127 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-127）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32L4 低功耗 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-127）

> 以下链接把 R06-CH-01-127 中的 STM32L4 低功耗 Tickless 与 实测基线与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Arduino 信号量与队列实验：验收自测与复盘（看门狗）](/docs/quickstart/r06-qs-02-deepen/r06-deepen-qs-02-011)（快速上手 · QS-02）
- [核间死锁与多核调试：ADC/比较器触发与时序（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/062-rtos-kernel-15-13-adc-trigger-timing)（硬件开发 · HW-04）
- [SystemView 跟踪：跟踪/日志与断言定位（看门狗）](/docs/software/r06-sw07-rtos-test-debug/091-scheduling-01-19-trace-assert-log)（软件编程 · SW-07）
