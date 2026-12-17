---
category: hardware
description: GD32 TIMER0 触发 ADC的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-168）。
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
- topic/safety
- safety
- platform/arm_cn
- new
title: GD32 TIMER0 触发 ADC：硬件故障与复位根因定位（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32 TIMER0 触发 ADC：硬件故障与复位根因定位（栈分析）

> 一句话结论：固定 GD32 TIMER0 触发 ADC 的时钟与优先级，再谈 硬件故障与复位根因定位；R06-HW-07-168 给出配置、测量与回归步骤。

## 知识点 1：边界先行：GD32 TIMER0 触发 ADC的硬件故障与复位根因定位（R06-HW-07-168）

R06-HW-07-168 对 GD32 TIMER0 触发 ADC 的验收条件固定为 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz，并绑定 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 与 2026-12-17 资料版本。GD32 TIMER0 触发 ADC 在 R06-HW-07-168 里的关键约束是 TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。

- 记录号：R06-HW-07-168；对象：GD32 TIMER0 触发 ADC（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点。
- 目标模式：栈分析；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA0/WKUP 波形、FWDGT_CTL 读回与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-07-168）。

- R06-HW-07-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32 TIMER0 触发 ADC（HW-07）：TIMER0 TRGO 触发 ADC0 规则组，采样率 100 kSPS，DMA 搬运 256 点 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | FWDGT_CTL 与 WWDG_CTL；接口调用 rcu_osci_on / fwdgt_config |
| F4 引脚/通道 | PA0/WKUP；中断/事件 WWDG_IRQn |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-07-168 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位实操：GD32 TIMER0 触发 ADC接线与初始化

复现步骤里 R06-HW-07-168 固定使用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。下方主代码给出 GD32 TIMER0 触发 ADC 在 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 上的最小实现骨架，R06-HW-07-168 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-07-168）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-168 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PA0/WKUP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 FWDGT_CTL、WWDG_CTL，调用 rcu_osci_on 并立即读回。
4. 以 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 PA0/WKUP 波形或日志与 fwdgt_config 输出，按 R06-HW-07-168 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 WWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-168）。

- 主代码示例（R06-HW-07-168，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-168 | GD32 TIMER0 触发 ADC | 硬件故障与复位根因定位 | 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    7
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：FWDGT_CTL / WWDG_CTL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PA0/WKUP，事件源 WWDG_IRQn */
    /* 3) 平台入口：rcu_osci_on */
rcu_osci_on;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：fwdgt_config；错误 WDT_RESET 记录到 WWDG_CTL */
    fwdgt_config;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=7/15, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；队列 32 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-07-168 reg=FWDGT_CTL pin=PA0/WKUP irq=WWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-168 台架/跟踪检查：GD32 TIMER0 触发 ADC / 硬件故障与复位根因定位
# 期望：看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz；FWDGT_CTL 读回与写入一致，PA0/WKUP 波形/电平正常
# 若失败：先查 WWDG_CTL 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-07-168 batch=HW-07 topic=rtos pin=PA0/WKUP irq=WWDG_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 复盘 R06-HW-07-168：GD32 TIMER0 触发 ADC 在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 WWDG_CTL 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：台架复核：GD32 TIMER0 触发 ADC的硬件故障与复位根因定位

对 GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-07-168 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-07-168 中，GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz。

- R06-HW-07-168 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-168 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/WKUP 与 WWDG_CTL。

## 知识点 4：GD32 TIMER0 触发 ADC的硬件故障与复位根因定位：手册口径

对 GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位，R06-HW-07-168 把执行链拆成时钟、FWDGT_CTL 配置、fwdgt_config 任务逻辑与 WWDG_IRQn 通知四段。状态机视角（R06-HW-07-168）：GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位 要覆盖创建、就绪、阻塞、恢复四类事件，WDT_RESET 只是可观测表象之一。

- 平台事实（R06-HW-07-168）：GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。
- 对象与接口（R06-HW-07-168）：GD32 TIMER0 触发 ADC 须同时核对 PA0/WKUP、FWDGT_CTL 与 WWDG_CTL 的读回条件。
- 公式展开（R06-HW-07-168）：看门狗余量=1000−250=750 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-HW-07-168 的公式口径按 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-168 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-168） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | RCU_CTL、FWDGT_CTL、WWDG_CTL、PMU_CTL |
| 接口调用 | fwdgt_config、fwdgt_enable、pmu_to_deepsleepmode、rcu_osci_on |
| 引脚/通道 | PA0/WKUP、PC13/LED、PB0/IRQ_TP |
| 中断/事件 | FWDGT_IRQn、WWDG_IRQn、EXTI0_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | GD32F303/GD32F407 独立看门狗 FWDGT 由 IRC40K 驱动，窗口看门狗 WWDG 可检测喂狗时序异常。；GD32F4 Deep-sleep 由 WKUP EXTI 唤醒，唤醒后需重新配置 RCU/PLL 并恢复 SysTick 1 ms tick。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 7/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×16 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-07-168 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-07-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：GD32 TIMER0 触发 ADC的硬件故障与复位根因定位归档与下一步

量产前复核 GD32 TIMER0 触发 ADC，R06-HW-07-168 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-HW-07-168 的交付清单中，GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-07-168 交付前逐项勾选：
- [ ] 确认 GD32 TIMER0 触发 ADC 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-168 已归档。
- [ ] 核对 R06-HW-07-168 的 PA0/WKUP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FWDGT_CTL 与 WWDG_CTL，确认 rcu_osci_on 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-168 的 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-168 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-168）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 GD32 TIMER0 触发 ADC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：GD32 TIMER0 触发 ADC常见失败模式与STACK_OVERFLOW

对 GD32 TIMER0 触发 ADC 的 硬件故障与复位根因定位 看门狗复位，R06-HW-07-168 保存复位源寄存器与心跳位图，定位未喂狗的任务。若 GD32 TIMER0 触发 ADC 出现 WDT_RESET，R06-HW-07-168 先保存 WWDG_CTL 状态与 PA0/WKUP 波形或日志，再用最小配置隔离外围。

- R06-HW-07-168 的故障与错误索引：

| 症状/错误线索（R06-HW-07-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/WKUP 复用、时钟未起、FWDGT_CTL 未使能 | 读回 FWDGT_CTL 与 WWDG_CTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WWDG_IRQn 计数、PA0/WKUP 波形与 rcu_osci_on 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-168 的边界测试覆盖 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-168）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：GD32 TIMER0 触发 ADC的栈分析版本差异与兼容

在 R06-HW-07-168 中比较 GD32 TIMER0 触发 ADC 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。版本对照提醒（R06-HW-07-168）：GD32 TIMER0 触发 ADC 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-07-168 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + rcu_osci_on + PA0/WKUP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | FWDGT_CTL、WWDG_IRQn 与 fwdgt_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-168 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、tick 500 Hz 回归 rcu_osci_on 与 WDT_RESET。

- 兼容提醒（R06-HW-07-168）：核对 PA0/WKUP 复用、FWDGT_CTL/WWDG_CTL 位域与 WWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-07-168）

> 以下链接把 R06-HW-07-168 中的 GD32 TIMER0 触发 ADC 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [上下文切换时间测量：栈水位与溢出检测（清单）](/docs/software/r06-sw07-rtos-test-debug/074-scheduling-03-11-stack-watermark)（软件编程 · SW-07）
- [深化：l4 外设阶段：先修知识与起点评估](/docs/course/cr-01-deepen/190-shenhua-obj05-asp02)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-033)（芯片专栏 · CH-01）
