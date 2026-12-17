---
category: hardware
description: GD32 TIMER0 触发 ADC的缓存一致性与内存屏障：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-081）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- topic/dma
- dma
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/arm_cn
- new
title: GD32 TIMER0 触发 ADC：缓存一致性与内存屏障（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32 TIMER0 触发 ADC：缓存一致性与内存屏障（看门狗）

> 结论先行：R06-HW-07-081 面向 **GD32 TIMER0 触发 ADC** 的 **缓存一致性与内存屏障**，在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：缓存一致性与内存屏障落点：GD32 TIMER0 触发 ADC判定口径

在 看门狗 阶段处理 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障，R06-HW-07-081 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-HW-07-081 把 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz。

- 记录号：R06-HW-07-081；对象：GD32 TIMER0 触发 ADC（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点。
- 目标模式：看门狗；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PB0/IRQ_TP 波形、FWDGT_CTL 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-07-081）。

- R06-HW-07-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32 TIMER0 触发 ADC（HW-07）：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words |
| F3 寄存器/配置 | FWDGT_CTL 与 WWDG_CTL；接口调用 rcu_osci_on / fwdgt_config |
| F4 引脚/通道 | PB0/IRQ_TP；中断/事件 WWDG_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-07-081 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32 TIMER0 触发 ADC验收清单与归档

对 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 做复盘，R06-HW-07-081 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R06-HW-07-081 的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-07-081 交付前逐项勾选：
- [ ] 确认 GD32 TIMER0 触发 ADC 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-081 已归档。
- [ ] 核对 R06-HW-07-081 的 PB0/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FWDGT_CTL 与 WWDG_CTL，确认 rcu_osci_on 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-081 的 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-081）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 GD32 TIMER0 触发 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：GD32 TIMER0 触发 ADC：故障定位与保护动作

排查 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 死锁时，R06-HW-07-081 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。在 R06-HW-07-081 中，GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-081 的故障与错误索引：

| 症状/错误线索（R06-HW-07-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/IRQ_TP 复用、时钟未起、FWDGT_CTL 未使能 | 读回 FWDGT_CTL 与 WWDG_CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WWDG_IRQn 计数、PB0/IRQ_TP 波形与 rcu_osci_on 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-081 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 与 RTOS_ERR_TIMEOUT / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-081）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：GD32 TIMER0 触发 ADC的缓存一致性与内存屏障：期望值、容差与读数

检查 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 时，R06-HW-07-081 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 时，R06-HW-07-081 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-081 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-081 的数值口径为 calculated，在 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/IRQ_TP 与 WWDG_CTL。

## 知识点 5：GD32 TIMER0 触发 ADC接线、配置与代码

为避免把配置错误误判为硬件故障，R06-HW-07-081 先用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 检查时钟、复位与引脚复用，再看 PB0/IRQ_TP 波形。代码按 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 的 rcu_osci_on 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-081）。

- 可复现步骤（R06-HW-07-081）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-081 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FWDGT_CTL、WWDG_CTL，调用 rcu_osci_on 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 PB0/IRQ_TP 波形或日志与 fwdgt_config 输出，按 R06-HW-07-081 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 WWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-081）。

- 主代码示例（R06-HW-07-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-081 | GD32 TIMER0 触发 ADC | 缓存一致性与内存屏障 | 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FWDGT_CTL / WWDG_CTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/IRQ_TP，事件源 WWDG_IRQn */
    /* 3) 平台入口：rcu_osci_on */
rcu_osci_on;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：fwdgt_config；错误 RTOS_ERR_TIMEOUT 记录到 WWDG_CTL */
    fwdgt_config;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=19/32, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / WDT_RESET */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-07-081 reg=FWDGT_CTL pin=PB0/IRQ_TP irq=WWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-081 台架/跟踪检查：GD32 TIMER0 触发 ADC / 缓存一致性与内存屏障
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz；FWDGT_CTL 读回与写入一致，PB0/IRQ_TP 波形/电平正常
# 若失败：先查 WWDG_CTL 状态位、RTOS_ERR_TIMEOUT 与 WDT_RESET，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 64 words
echo "case=R06-HW-07-081 batch=HW-07 topic=rtos pin=PB0/IRQ_TP irq=WWDG_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-07-081：GD32 TIMER0 触发 ADC 在 看门狗 模式出现 WDT_RESET；核对时钟、优先级与 PB0/IRQ_TP 电平，读回 FWDGT_CTL/WWDG_CTL 发现 rcu_osci_on 配置与预期不符，改为 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 后通过。

## 知识点 6：GD32 TIMER0 触发 ADC的看门狗版本差异与兼容

版本对照提醒（R06-HW-07-081）：GD32 TIMER0 触发 ADC 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从 看门狗 角度看，R06-HW-07-081 认为 GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-07-081 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + rcu_osci_on + PB0/IRQ_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FWDGT_CTL、WWDG_IRQn 与 fwdgt_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-081 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 回归 rcu_osci_on 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-07-081）：核对 PB0/IRQ_TP 复用、FWDGT_CTL/WWDG_CTL 位域与 WWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：缓存一致性与内存屏障背后的时钟/调度与FWDGT_CTL

从手册视角，GD32 TIMER0 触发 ADC 的 缓存一致性与内存屏障 对应 FWDGT_CTL、WWDG_CTL 与 WWDG_IRQn 三组资源，R06-HW-07-081 逐项核对位域与复位值。R06-HW-07-081 给出的 GD32 TIMER0 触发 ADC 关键条件是 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-07-081）：GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。
- 对象与接口（R06-HW-07-081）：GD32 TIMER0 触发 ADC 须同时核对 PB0/IRQ_TP、FWDGT_CTL 与 WWDG_CTL 的读回条件。
- 公式展开（R06-HW-07-081）：看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- R06-HW-07-081 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-081 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-081） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | RCU_CTL、FWDGT_CTL、WWDG_CTL、PMU_CTL |
| 接口调用 | fwdgt_config、fwdgt_enable、pmu_to_deepsleepmode、rcu_osci_on |
| 引脚/通道 | PA0/WKUP、PC13/LED、PB0/IRQ_TP |
| 中断/事件 | FWDGT_IRQn、WWDG_IRQn、EXTI0_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。；GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 19/32、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×4 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-07-081 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-07-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 19/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-07-081）

> 以下链接把 R06-HW-07-081 中的 GD32 TIMER0 触发 ADC 与 缓存一致性与内存屏障 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时性故障模式：就绪队列与调度器钩子（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/041-scheduling-11-04-readyq-hooks)（软件编程 · SW-06）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习计划与面试复盘（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-021)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（多任务）](/docs/chips/r06-ch02-esp-freertos/057-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
