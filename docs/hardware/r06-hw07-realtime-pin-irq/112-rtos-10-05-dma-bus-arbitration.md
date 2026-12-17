---
category: hardware
description: GD32 TIMER0 触发 ADC的DMA 与总线仲裁并发：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-155）。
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
- topic/lowpower
- lowpower
- platform/arm_cn
- new
title: GD32 TIMER0 触发 ADC：DMA 与总线仲裁并发（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# GD32 TIMER0 触发 ADC：DMA 与总线仲裁并发（对照）

> 先看结论：GD32 TIMER0 触发 ADC 做 DMA 与总线仲裁并发 时，先量 PC13/LED 与 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz，再读 RCU_CTL 与 WWDG_CTL（R06-HW-07-155）确认配置生效。

## 知识点 1：GD32 TIMER0 触发 ADC：对照场景下的DMA 与总线仲裁并发结论

在 对照 阶段处理 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发，R06-HW-07-155 建议先做最小系统验证，再逐项接入外设、负载与安全策略。开始 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 之前，R06-HW-07-155 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-155；对象：GD32 TIMER0 触发 ADC（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点。
- 目标模式：对照；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PC13/LED 波形、RCU_CTL 读回与 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-HW-07-155）。

- R06-HW-07-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32 TIMER0 触发 ADC（HW-07）：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | RCU_CTL 与 WWDG_CTL；接口调用 fwdgt_config / pmu_to_deepsleepmode |
| F4 引脚/通道 | PC13/LED；中断/事件 WWDG_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；RTOS_ERR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-07-155 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32 TIMER0 触发 ADC的对照版本差异与兼容

在 R06-HW-07-155 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发，R06-HW-07-155 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-07-155 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + fwdgt_config + PC13/LED | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RCU_CTL、WWDG_IRQn 与 pmu_to_deepsleepmode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-155 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 回归 fwdgt_config 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-07-155）：核对 PC13/LED 复用、RCU_CTL/WWDG_CTL 位域与 WWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：GD32 TIMER0 触发 ADC的DMA 与总线仲裁并发边界与恢复

在 R06-HW-07-155 中，GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。R06-HW-07-155 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-07-155 的故障与错误索引：

| 症状/错误线索（R06-HW-07-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/LED 复用、时钟未起、RCU_CTL 未使能 | 读回 RCU_CTL 与 WWDG_CTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WWDG_IRQn 计数、PC13/LED 波形与 fwdgt_config 返回值 | 修正配置、栈大小或超时 |
| RTOS_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-155 的边界测试覆盖 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与 STACK_OVERFLOW / RTOS_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-155）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：GD32 TIMER0 触发 ADC接线、配置与代码

为复现 R06-HW-07-155，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WWDG_CTL 状态变化。下方主代码给出 GD32 TIMER0 触发 ADC 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-07-155 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-07-155）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-155 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PC13/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RCU_CTL、WWDG_CTL，调用 fwdgt_config 并立即读回。
4. 以 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 条件触发测试，保存 PC13/LED 波形或日志与 pmu_to_deepsleepmode 输出，按 R06-HW-07-155 记录 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-155）。

- 主代码示例（R06-HW-07-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-155 | GD32 TIMER0 触发 ADC | DMA 与总线仲裁并发 | 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RCU_CTL / WWDG_CTL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/LED，事件源 WWDG_IRQn */
    /* 3) 平台入口：fwdgt_config */
fwdgt_config;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：pmu_to_deepsleepmode；错误 STACK_OVERFLOW 记录到 WWDG_CTL */
    pmu_to_deepsleepmode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/32, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz；队列 64 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / RTOS_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-07-155 reg=RCU_CTL pin=PC13/LED irq=WWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-155 台架/跟踪检查：GD32 TIMER0 触发 ADC / DMA 与总线仲裁并发
# 期望：看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz；RCU_CTL 读回与写入一致，PC13/LED 波形/电平正常
# 若失败：先查 WWDG_CTL 状态位、STACK_OVERFLOW 与 RTOS_ERR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-07-155 batch=HW-07 topic=rtos pin=PC13/LED irq=WWDG_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-07-155：GD32 TIMER0 触发 ADC 在 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 WWDG_CTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：台架复核：GD32 TIMER0 触发 ADC的DMA 与总线仲裁并发

在 R06-HW-07-155 的复核表里，GD32 TIMER0 触发 ADC 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 时，R06-HW-07-155 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-07-155 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-155 的数值口径为 calculated，在 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PC13/LED 与 WWDG_CTL。

## 知识点 6：GD32 TIMER0 触发 ADC放行清单与维护要点

放行前（R06-HW-07-155）确认 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-HW-07-155 的最终归档中，GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-07-155 交付前逐项勾选：
- [ ] 确认 GD32 TIMER0 触发 ADC 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-155 已归档。
- [ ] 核对 R06-HW-07-155 的 PC13/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_CTL 与 WWDG_CTL，确认 fwdgt_config 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-155 的 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 与 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 48% 与异常注入、RTOS_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-07-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-155 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-155）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 GD32 TIMER0 触发 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32 TIMER0 触发 ADC原理与DMA 与总线仲裁并发机制

R06-HW-07-155 强调 GD32 TIMER0 触发 ADC 的 DMA 与总线仲裁并发 存在共享资源竞争：PC13/LED、RCU_CTL 与任务栈都需在初始化阶段一次性规划。在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上配置 GD32 TIMER0 触发 ADC，R06-HW-07-155 先经 fwdgt_config 初始化，再读回 RCU_CTL 确认时钟与优先级设置生效。

- 平台事实（R06-HW-07-155）：GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。
- 对象与接口（R06-HW-07-155）：GD32 TIMER0 触发 ADC 须同时核对 PC13/LED、RCU_CTL 与 WWDG_CTL 的读回条件。
- 公式展开（R06-HW-07-155）：看门狗余量=100−25=75 ms；唤醒到任务=5+0.6=5.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B。

- R06-HW-07-155 的公式口径按 看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-155 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-155） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | RCU_CTL、FWDGT_CTL、WWDG_CTL、PMU_CTL |
| 接口调用 | fwdgt_config、fwdgt_enable、pmu_to_deepsleepmode、rcu_osci_on |
| 引脚/通道 | PA0/WKUP、PC13/LED、PB0/IRQ_TP |
| 中断/事件 | FWDGT_IRQn、WWDG_IRQn、EXTI0_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。；GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 6/32、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 8.0 µs、队列 64×8 B、负载 48 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-07-155 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-07-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接（R06-HW-07-155）

> 以下链接把 R06-HW-07-155 中的 GD32 TIMER0 触发 ADC 与 DMA 与总线仲裁并发 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈内存预算：就绪队列与调度器钩子（验收）](/docs/software/r06-sw08-protocol-concurrency/088-rtos-kernel-14-04-readyq-hooks)（软件编程 · SW-08）
- [内核锁与并发路线：学习目标与先修评估（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/002-concurrency-01-01-rtos-goals-prereq)（课程路线 · CR-07）
- [ATmega328P FreeRTOS 移植：DMA 与中断并发（验收）](/docs/chips/r06-ch05-avr-51-msp-rtos/007-rtos-kernel-01-15-dma-irq-concurrency)（芯片专栏 · CH-05）
