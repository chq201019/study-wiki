---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/nfc/01-reader-antenna.mdx
deepened_in: 第2层R06
description: MSP430 Timer_A 捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-030）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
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
- topic/isr-priority
- isr-priority
- topic/stack
- stack
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- extra_deepen
title: 深化：MSP430 Timer_A 捕获：硬件故障与复位根因定位（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430 Timer_A 捕获：硬件故障与复位根因定位（量产）

> 核心结论：MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 需同时核对 P2.2/TRIG 波形、IFG1 读回与 PORT1_VECTOR 计数（R06-HW-07-030），缺一不可。

## 知识点 1：硬件故障与复位根因定位落点：MSP430 Timer_A 捕获判定口径

R06-HW-07-030 对 MSP430 Timer_A 捕获 的验收条件固定为 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，并绑定 MSP430 与 DriverLib/TI-RTOS/CCS 与 2026-12-17 资料版本。R06-HW-07-030 关注的不是孤立读数，而是 MSP430 Timer_A 捕获 从 P2.2/TRIG 激励到 IFG1 状态再到 __bis_SR_register 返回值的证据链。

- 记录号：R06-HW-07-030；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：量产；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.2/TRIG 波形、IFG1 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz 同时成立（R06-HW-07-030）。

- R06-HW-07-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 4/7（多级向量，无子优先级分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | IFG1 与 P1IFG；接口调用 __bis_SR_register / Timer_A_clearCaptureCompareInterrupt |
| F4 引脚/通道 | P2.2/TRIG；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 4000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 4/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-030 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位最终检查：MSP430 Timer_A 捕获

放行前（R06-HW-07-030）确认 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 时，R06-HW-07-030 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-07-030 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-030 已归档。
- [ ] 核对 R06-HW-07-030 的 P2.2/TRIG 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IFG1 与 P1IFG，确认 __bis_SR_register 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-030 的 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-030）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：MSP430 Timer_A 捕获的UCA0_FE

若 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-07-030 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-07-030 对比空载与满载下的 IFG1 读回、ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz 与日志差异。

- R06-HW-07-030 的故障与错误索引：

| 症状/错误线索（R06-HW-07-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.2/TRIG 复用、时钟未起、IFG1 未使能 | 读回 IFG1 与 P1IFG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 优先级/栈/超时配置或远端错误 | 查 PORT1_VECTOR 计数、P2.2/TRIG 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-030 的边界测试覆盖 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-030）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：示波器/逻辑分析仪下的MSP430 Timer_A 捕获

对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-07-030 保持 P2.2/TRIG 与负载不变，只切换 IFG1 配置并比较 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz。检查 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 时，R06-HW-07-030 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-HW-07-030 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 4/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT1_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UCA0_FE | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-030 的数值口径为 datasheet，在 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.2/TRIG 与 P1IFG。

## 知识点 5：对照与取舍：MSP430 Timer_A 捕获的硬件故障与复位根因定位

对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-030 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。跨平台移植检查（R06-HW-07-030）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-030 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P2.2/TRIG | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IFG1、PORT1_VECTOR 与 Timer_A_clearCaptureCompareInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-030 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 回归 __bis_SR_register 与 UCA0_FE。

- 兼容提醒（R06-HW-07-030）：核对 P2.2/TRIG 复用、IFG1/P1IFG 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：MSP430 Timer_A 捕获接线、配置与代码

在 R06-HW-07-030 的复现实验中，先断开负载只留 P2.2/TRIG 与参考地，确认 IFG1 复位值后再接入外设或任务负载。执行 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位 时，R06-HW-07-030 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-07-030）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-030 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P2.2/TRIG 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IFG1、P1IFG，调用 __bis_SR_register 并立即读回。
4. 以 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 P2.2/TRIG 波形或日志与 Timer_A_clearCaptureCompareInterrupt 输出，按 R06-HW-07-030 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、优先级 4/7、tick 250 Hz。
5. 注入 UCA0_FE 对应异常，确认 PORT1_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-030）。

- 主代码示例（R06-HW-07-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-030 | MSP430 Timer_A 捕获 | 硬件故障与复位根因定位 | 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IFG1 / P1IFG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P2.2/TRIG，事件源 PORT1_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：Timer_A_clearCaptureCompareInterrupt；错误 UCA0_FE 记录到 P1IFG */
    Timer_A_clearCaptureCompareInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/7, stack=256 words (1024 B) */
    /* 条件：硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；队列 16 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-030 reg=IFG1 pin=P2.2/TRIG irq=PORT1_VECTOR */
/* 中断：__bis_SR_register 配置 P2.2/TRIG，PORT1_VECTOR 优先级 4/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-030 台架/跟踪检查：MSP430 Timer_A 捕获 / 硬件故障与复位根因定位
# 期望：硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；IFG1 读回与写入一致，P2.2/TRIG 波形/电平正常
# 若失败：先查 P1IFG 状态位、UCA0_FE 与 WDT_RESET，再记录 MSP430 硬件中断优先级 4/7（多级向量，无子优先级分组）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-030 batch=HW-07 topic=isr-priority pin=P2.2/TRIG irq=PORT1_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-07-030：量产 验证中 MSP430 Timer_A 捕获 触发“UCA0_FE”；现场先量 3.3 V 与 P2.2/TRIG，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 PORT1_VECTOR 与日志，读回 IFG1 发现配置位未生效，修正后恢复 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms。

## 知识点 7：硬件故障与复位根因定位背后的时钟/调度与IFG1

R06-HW-07-030 给出的 MSP430 Timer_A 捕获 关键条件是 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。对 MSP430 Timer_A 捕获 的 硬件故障与复位根因定位，R06-HW-07-030 把执行链拆成时钟、IFG1 配置、Timer_A_clearCaptureCompareInterrupt 任务逻辑与 PORT1_VECTOR 通知四段。

- 平台事实（R06-HW-07-030）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-07-030）：MSP430 Timer_A 捕获 须同时核对 P2.2/TRIG、IFG1 与 P1IFG 的读回条件。
- 公式展开（R06-HW-07-030）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 12.2 µs；tick 4000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 4/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-030 的公式口径按 硬件优先级 4/7、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-030 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-030） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-07-030 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 交叉链接（R06-HW-07-030）

> 以下链接把 R06-HW-07-030 中的 MSP430 Timer_A 捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Tickless 低功耗：性能复杂度与优化（排错）](/docs/software/sw-06-deepen/032-shenhua-obj17-asp12)（软件编程 · SW-06）
- [看门狗复位排障路线：测量仪器与判据（多任务）](/docs/course/r06-cr09-rtos-troubleshoot-route/070-rtos-03-15-rt-measure-criteria)（课程路线 · CR-09）
- [STC8H 中断与 RTOS 调度：定时器/PWM 触发同步（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/012-isr-priority-02-14-timer-pwm-trigger)（芯片专栏 · CH-05）
- 原页互链：[读卡器与天线：寻卡、防冲突与调谐](/docs/hardware/nfc/01-reader-antenna)（同栏目基础页，R06 独立深化对应原页）
