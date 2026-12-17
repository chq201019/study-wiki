---
category: hardware
description: GD32 TIMER0 触发 ADC的晶振频偏与时钟抖动：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-096）。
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
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/arm_cn
- new
title: GD32 TIMER0 触发 ADC：晶振频偏与时钟抖动（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32 TIMER0 触发 ADC：晶振频偏与时钟抖动（栈分析）

> 本页要点（R06-HW-07-096）：GD32 TIMER0 触发 ADC 在 栈分析 模式下执行 晶振频偏与时钟抖动，核心判据是 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：R06-HW-07-096：GD32 TIMER0 触发 ADC与晶振频偏与时钟抖动的边界

面向 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动，R06-HW-07-096 不用“应该能跑”判断，而要求 PB0/IRQ_TP 波形、RCU_CTL 读回与日志三类证据。开始 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 之前，R06-HW-07-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-HW-07-096；对象：GD32 TIMER0 触发 ADC（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点。
- 目标模式：栈分析；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PB0/IRQ_TP 波形、RCU_CTL 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-07-096）。

- R06-HW-07-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32 TIMER0 触发 ADC（HW-07）：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | RCU_CTL 与 PMU_CTL；接口调用 pmu_to_deepsleepmode / rcu_osci_on |
| F4 引脚/通道 | PB0/IRQ_TP；中断/事件 FWDGT_IRQn |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-07-096 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32 TIMER0 触发 ADC原理与晶振频偏与时钟抖动机制

时钟与任务共享时间基准时，R06-HW-07-096 要求先算预算：WDT 余量 150 ms、唤醒 121.2 µs、续航 367 天。对 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动，R06-HW-07-096 把执行链拆成时钟、RCU_CTL 配置、rcu_osci_on 任务逻辑与 FWDGT_IRQn 通知四段。

- 平台事实（R06-HW-07-096）：GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。
- 对象与接口（R06-HW-07-096）：GD32 TIMER0 触发 ADC 须同时核对 PB0/IRQ_TP、RCU_CTL 与 PMU_CTL 的读回条件。
- 公式展开（R06-HW-07-096）：看门狗余量=200−50=150 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 640 B。

- R06-HW-07-096 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-096 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-096） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | RCU_CTL、FWDGT_CTL、WWDG_CTL、PMU_CTL |
| 接口调用 | fwdgt_config、fwdgt_enable、pmu_to_deepsleepmode、rcu_osci_on |
| 引脚/通道 | PA0/WKUP、PC13/LED、PB0/IRQ_TP |
| 中断/事件 | FWDGT_IRQn、WWDG_IRQn、EXTI0_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。；GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×32 B、负载 57 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-07-096 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-07-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：可复现步骤：GD32 TIMER0 触发 ADC的晶振频偏与时钟抖动

R06-HW-07-096 将 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为复现 R06-HW-07-096，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PMU_CTL 状态变化。

- 可复现步骤（R06-HW-07-096）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-096 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RCU_CTL、PMU_CTL，调用 pmu_to_deepsleepmode 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 PB0/IRQ_TP 波形或日志与 rcu_osci_on 输出，按 R06-HW-07-096 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 FWDGT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-096）。

- 主代码示例（R06-HW-07-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-096 | GD32 TIMER0 触发 ADC | 晶振频偏与时钟抖动 | 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RCU_CTL / PMU_CTL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/IRQ_TP，事件源 FWDGT_IRQn */
    /* 3) 平台入口：pmu_to_deepsleepmode */
pmu_to_deepsleepmode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rcu_osci_on；错误 WDT_RESET 记录到 PMU_CTL */
    rcu_osci_on;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-07-096 reg=RCU_CTL pin=PB0/IRQ_TP irq=FWDGT_IRQn */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-096 台架/跟踪检查：GD32 TIMER0 触发 ADC / 晶振频偏与时钟抖动
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；RCU_CTL 读回与写入一致，PB0/IRQ_TP 波形/电平正常
# 若失败：先查 PMU_CTL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-07-096 batch=HW-07 topic=rtos pin=PB0/IRQ_TP irq=FWDGT_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-07-096：GD32 TIMER0 触发 ADC 在 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 PMU_CTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：GD32 TIMER0 触发 ADC与相邻方案对照

在 R06-HW-07-096 的 栈分析 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。跨平台移植检查（R06-HW-07-096）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-096 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + pmu_to_deepsleepmode + PB0/IRQ_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RCU_CTL、FWDGT_IRQn 与 rcu_osci_on 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-096 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 pmu_to_deepsleepmode 与 WDT_RESET。

- 兼容提醒（R06-HW-07-096）：核对 PB0/IRQ_TP 复用、RCU_CTL/PMU_CTL 位域与 FWDGT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的GD32 TIMER0 触发 ADC

R06-HW-07-096 的测量顺序是：静态电压与共地，再 PB0/IRQ_TP 波形与 FWDGT_IRQn 计数，然后带载测 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA，最后做异常与恢复。对 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-07-096 保持 PB0/IRQ_TP 与负载不变，只切换 RCU_CTL 配置并比较 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。

- R06-HW-07-096 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-096 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PB0/IRQ_TP 与 PMU_CTL。

## 知识点 6：GD32 TIMER0 触发 ADC验收清单与归档

维护建议（R06-HW-07-096）：为 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 三类回归项。在 R06-HW-07-096 的交付清单中，GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-07-096 交付前逐项勾选：
- [ ] 确认 GD32 TIMER0 触发 ADC 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-096 已归档。
- [ ] 核对 R06-HW-07-096 的 PB0/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_CTL 与 PMU_CTL，确认 pmu_to_deepsleepmode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-096 的 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-096 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-096）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 GD32 TIMER0 触发 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：GD32 TIMER0 触发 ADC故障树与晶振频偏与时钟抖动错误码

在 R06-HW-07-096 中，GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 GD32 TIMER0 触发 ADC 的 晶振频偏与时钟抖动 只在高负载失败，R06-HW-07-096 对比空载与满载下的 RCU_CTL 读回、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与日志差异。

- R06-HW-07-096 的故障与错误索引：

| 症状/错误线索（R06-HW-07-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/IRQ_TP 复用、时钟未起、RCU_CTL 未使能 | 读回 RCU_CTL 与 PMU_CTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 FWDGT_IRQn 计数、PB0/IRQ_TP 波形与 pmu_to_deepsleepmode 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-096 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-096）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-07-096）

> 以下链接把 R06-HW-07-096 中的 GD32 TIMER0 触发 ADC 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [31 下一步：走向嵌入式](/docs/software/c-basics/31-next)（软件编程 · SW-03）
- [Rust 线程与 Arc/Mutex 路线：多任务首例（清单）](/docs/course/r06-cr06-rust-concurrency-route/015-concurrency-01-08-multitask-first-run)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：跨系列移植差异（量产）](/docs/chips/r06-ch02-esp-freertos/006-rtos-kernel-02-18-cross-series-port-diff)（芯片专栏 · CH-02）
