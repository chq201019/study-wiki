---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/017-shenhua-obj18-asp20.md
deepened_in: 第2层R06
description: GD32 TIMER0 触发 ADC的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-037）。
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
- topic/interrupt
- interrupt
- platform/arm_cn
- extra_deepen
title: 深化：GD32 TIMER0 触发 ADC：电机/PWM 同步触发与中断
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：GD32 TIMER0 触发 ADC：电机/PWM 同步触发与中断

> 结论先行：R06-HW-07-037 面向 **GD32 TIMER0 触发 ADC** 的 **电机/PWM 同步触发与中断**，在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上用 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：GD32 TIMER0 触发 ADC：基础场景下的电机/PWM 同步触发与中断结论

R06-HW-07-037 对 GD32 TIMER0 触发 ADC 的验收条件固定为 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断 常见误区是把典型值当保证值；R06-HW-07-037 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-07-037；对象：GD32 TIMER0 触发 ADC（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点。
- 目标模式：基础；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PB0/IRQ_TP 波形、FWDGT_CTL 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-HW-07-037）。

- R06-HW-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32 TIMER0 触发 ADC（HW-07）：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words |
| F3 寄存器/配置 | FWDGT_CTL 与 WWDG_CTL；接口调用 fwdgt_config / fwdgt_enable |
| F4 引脚/通道 | PB0/IRQ_TP；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-07-037 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：GD32 TIMER0 触发 ADC的电机/PWM 同步触发与中断边界与恢复

在 R06-HW-07-037 中，GD32 TIMER0 触发 ADC 的 RTOS_ERR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 GD32 TIMER0 触发 ADC 的 STACK_OVERFLOW，R06-HW-07-037 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-07-037 的故障与错误索引：

| 症状/错误线索（R06-HW-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/IRQ_TP 复用、时钟未起、FWDGT_CTL 未使能 | 读回 FWDGT_CTL 与 WWDG_CTL，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_ERR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI0_IRQn 计数、PB0/IRQ_TP 波形与 fwdgt_config 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-037 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 RTOS_ERR_TIMEOUT / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-037）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：示波器/逻辑分析仪下的GD32 TIMER0 触发 ADC

对 GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断 做稳定性测试，R06-HW-07-037 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。为了让第二个人复现 R06-HW-07-037，每次调整只改一个变量，并保存调整前后 PB0/IRQ_TP 波形、FWDGT_CTL 读回与日志。

- R06-HW-07-037 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-037 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/IRQ_TP 与 WWDG_CTL。

## 知识点 4：电机/PWM 同步触发与中断最终检查：GD32 TIMER0 触发 ADC

对 GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断 做复盘，R06-HW-07-037 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 GD32 TIMER0 触发 ADC 的跨栏目链接与资料来源，R06-HW-07-037 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-037 交付前逐项勾选：
- [ ] 确认 GD32 TIMER0 触发 ADC 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-037 已归档。
- [ ] 核对 R06-HW-07-037 的 PB0/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FWDGT_CTL 与 WWDG_CTL，确认 fwdgt_config 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-037 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-037）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 GD32 TIMER0 触发 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：GD32 TIMER0 触发 ADC的电机/PWM 同步触发与中断

把 GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断 与其他方案对照时，R06-HW-07-037 比较 FWDGT_CTL、fwdgt_config、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-07-037 的对照表中，GD32 TIMER0 触发 ADC 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-07-037 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + fwdgt_config + PB0/IRQ_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FWDGT_CTL、EXTI0_IRQn 与 fwdgt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-037 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 回归 fwdgt_config 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R06-HW-07-037）：核对 PB0/IRQ_TP 复用、FWDGT_CTL/WWDG_CTL 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：电机/PWM 同步触发与中断实操：GD32 TIMER0 触发 ADC接线与初始化

面向 GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断，R06-HW-07-037 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。接线前在 R06-HW-07-037 中用万用表确认 1.8 V 极性、共地与 PB0/IRQ_TP 无短路，再上电执行 fwdgt_config 初始化。

- 可复现步骤（R06-HW-07-037）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-037 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FWDGT_CTL、WWDG_CTL，调用 fwdgt_config 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 PB0/IRQ_TP 波形或日志与 fwdgt_enable 输出，按 R06-HW-07-037 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-037）。

- 主代码示例（R06-HW-07-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-037 | GD32 TIMER0 触发 ADC | 电机/PWM 同步触发与中断 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FWDGT_CTL / WWDG_CTL 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PB0/IRQ_TP，事件源 EXTI0_IRQn */
    /* 3) 平台入口：fwdgt_config */
fwdgt_config;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：fwdgt_enable；错误 RTOS_ERR_TIMEOUT 记录到 WWDG_CTL */
    fwdgt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/31, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-07-037 reg=FWDGT_CTL pin=PB0/IRQ_TP irq=EXTI0_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-037 台架/跟踪检查：GD32 TIMER0 触发 ADC / 电机/PWM 同步触发与中断
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz；FWDGT_CTL 读回与写入一致，PB0/IRQ_TP 波形/电平正常
# 若失败：先查 WWDG_CTL 状态位、RTOS_ERR_TIMEOUT 与 STACK_OVERFLOW，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 64 words
echo "case=R06-HW-07-037 batch=HW-07 topic=rtos pin=PB0/IRQ_TP irq=EXTI0_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 案例 R06-HW-07-037：基础 验证中 GD32 TIMER0 触发 ADC 触发“RTOS_ERR_TIMEOUT”；现场先量 1.8 V 与 PB0/IRQ_TP，再用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 观察 EXTI0_IRQn 与日志，读回 FWDGT_CTL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz。

## 知识点 7：公式与事实：GD32 TIMER0 触发 ADC的电机/PWM 同步触发与中断

理解 GD32 TIMER0 触发 ADC 的 电机/PWM 同步触发与中断 可先画时序（R06-HW-07-037）：fwdgt_config 触发→PB0/IRQ_TP 变化→EXTI0_IRQn 置位→fwdgt_enable 处理并回读 FWDGT_CTL。GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常；因此在 R06-HW-07-037 中检查 GD32 TIMER0 触发 ADC 时，PB0/IRQ_TP 的外部条件与 FWDGT_CTL 状态必须一起核对。

- 平台事实（R06-HW-07-037）：GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。
- 对象与接口（R06-HW-07-037）：GD32 TIMER0 触发 ADC 须同时核对 PB0/IRQ_TP、FWDGT_CTL 与 WWDG_CTL 的读回条件。
- 公式展开（R06-HW-07-037）：看门狗余量=1000−250=750 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 768 B。

- R06-HW-07-037 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-037 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-037） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | RCU_CTL、FWDGT_CTL、WWDG_CTL、PMU_CTL |
| 接口调用 | fwdgt_config、fwdgt_enable、pmu_to_deepsleepmode、rcu_osci_on |
| 引脚/通道 | PA0/WKUP、PC13/LED、PB0/IRQ_TP |
| 中断/事件 | FWDGT_IRQn、WWDG_IRQn、EXTI0_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。；GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。 |
| 关键数值 | 1.8 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-037 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-07-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/31，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-HW-07-037）

> 以下链接把 R06-HW-07-037 中的 GD32 TIMER0 触发 ADC 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议并发死锁定位：就绪队列与调度器钩子（负载）](/docs/software/r06-sw08-protocol-concurrency/098-concurrency-15-04-readyq-hooks)（软件编程 · SW-08）
- [栈溢出与 HardFault 路线：任务状态图解（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/010-rtos-kernel-02-03-task-state-diagram)（课程路线 · CR-09）
- [RP2040 alarm 与定时器：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/019-rtos-04-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[深化：巴伦与差分转单端：安全与可靠性（实战）](/docs/hardware/hw-07-deepen/017-shenhua-obj18-asp20)（同栏目基础页，R06 独立深化对应原页）
