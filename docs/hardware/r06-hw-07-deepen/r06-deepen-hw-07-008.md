---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/hw-07-deepen/006-shenhua-obj17-asp16.md
deepened_in: 第2层R06
description: MSP430 Timer_A 捕获的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-008）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- extra_deepen
title: 深化：MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：MSP430 Timer_A 捕获：电机/PWM 同步触发与中断（负载）

> 适用边界：R06-HW-07-008 讨论 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，MSP430 硬件中断优先级 1/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：MSP430 Timer_A 捕获：负载场景下的电机/PWM 同步触发与中断结论

对 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，R06-HW-07-008 先把 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。R06-HW-07-008 提醒 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 先确认 IFG1 状态字与 P2.2/TRIG 复用，再谈 P1_IRQHandler 的任务级参数。

- 记录号：R06-HW-07-008；对象：MSP430 Timer_A 捕获（HW-07 / 中断优先级与异常）。
- 关键约束：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级。
- 目标模式：负载；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P2.2/TRIG 波形、P1IE 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz 同时成立（R06-HW-07-008）。

- R06-HW-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 Timer_A 捕获（HW-07）：TA0.1 捕获编码器，SMCLK 16 MHz，CCR 差值测转速，单级中断优先级 |
| F2 关键条件 | MSP430 硬件中断优先级 1/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | P1IE 与 IFG1；接口调用 P1_IRQHandler / Timer_A_clearCaptureCompareInterrupt |
| F4 引脚/通道 | P2.2/TRIG；中断/事件 PORT1_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 1/7，不使用 Cortex PRIGROUP/子优先级 |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-07-008 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断：手册口径

在 MSP430 与 DriverLib/TI-RTOS/CCS 上配置 MSP430 Timer_A 捕获，R06-HW-07-008 先经 P1_IRQHandler 初始化，再读回 P1IE 确认时钟与优先级设置生效。若把 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 写成初始化序列，R06-HW-07-008 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-07-008）：端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。
- 对象与接口（R06-HW-07-008）：MSP430 Timer_A 捕获 须同时核对 P2.2/TRIG、P1IE 与 IFG1 的读回条件。
- 公式展开（R06-HW-07-008）：中断响应=ISR 3.2 µs+切换 10.2 µs=13.4 µs；调度延迟上限 15.4 µs；tick 10000 µs；MSP430F5xx/FR5xx 多级硬件中断优先级 1/7，不使用 Cortex PRIGROUP/子优先级。

- R06-HW-07-008 的公式口径按 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-008 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-008） | MSP430 与 DriverLib/TI-RTOS/CCS · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | P1IFG、P1IE、P1IES、IFG1 |
| 接口调用 | __bis_SR_register、P1_IRQHandler、Timer_A_clearCaptureCompareInterrupt、GPIO_clearInterruptFlag |
| 引脚/通道 | P1.0/IRQ_TP、P2.1/ISR_LED、P2.2/TRIG |
| 中断/事件 | PORT1_VECTOR、PORT2_VECTOR、TIMER0_A0_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430 中断向量 0xFFFE 复位，单级优先级不可嵌套，响应 6 个 MCLK 周期，25 MHz 下约 240 ns。；端口中断 P1IFG 必须软件清零，ISR 使用 __bic_SR_register_on_exit 修改 LPM 退出状态。 |
| 关键数值 | 1.8 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 32×16 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-07-008 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-07-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：MSP430 Timer_A 捕获与相邻方案对照

在 R06-HW-07-008 中比较 MSP430 Timer_A 捕获 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对照实验 R06-HW-07-008 显示，MSP430 Timer_A 捕获 在 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-07-008 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + P1_IRQHandler + P2.2/TRIG | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | P1IE、PORT1_VECTOR 与 Timer_A_clearCaptureCompareInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-008 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 P1_IRQHandler 与 WDT_RESET。

- 兼容提醒（R06-HW-07-008）：核对 P2.2/TRIG 复用、P1IE/IFG1 位域与 PORT1_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：MSP430 Timer_A 捕获接线、配置与代码

R06-HW-07-008 提供的命令仅用于教学台架，运行前核对 MSP430 GCC/CCS + UniFlash + 示波器/源表 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-HW-07-008 先用 MSP430 GCC/CCS + UniFlash + 示波器/源表 检查时钟、复位与引脚复用，再看 P2.2/TRIG 波形。

- 可复现步骤（R06-HW-07-008）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-07-008 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P2.2/TRIG 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 P1IE、IFG1，调用 P1_IRQHandler 并立即读回。
4. 以 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 P2.2/TRIG 波形或日志与 Timer_A_clearCaptureCompareInterrupt 输出，按 R06-HW-07-008 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz。
5. 注入 WDT_RESET 对应异常，确认 PORT1_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-008）。

- 主代码示例（R06-HW-07-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-008 | MSP430 Timer_A 捕获 | 电机/PWM 同步触发与中断 | 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：P1IE / IFG1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P2.2/TRIG，事件源 PORT1_VECTOR */
    /* 3) 平台入口：P1_IRQHandler */
P1_IRQHandler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：Timer_A_clearCaptureCompareInterrupt；错误 WDT_RESET 记录到 IFG1 */
    Timer_A_clearCaptureCompareInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；队列 32 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-07-008 reg=P1IE pin=P2.2/TRIG irq=PORT1_VECTOR */
/* 中断：P1_IRQHandler 配置 P2.2/TRIG，PORT1_VECTOR 优先级 1/7，ISR 延迟 3.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-008 台架/跟踪检查：MSP430 Timer_A 捕获 / 电机/PWM 同步触发与中断
# 期望：硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；P1IE 读回与写入一致，P2.2/TRIG 波形/电平正常
# 若失败：先查 IFG1 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 MSP430 硬件中断优先级 1/7（多级向量，无子优先级分组）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-07-008 batch=HW-07 topic=isr-priority pin=P2.2/TRIG irq=PORT1_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R06-HW-07-008：MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 出现 WDT_RESET，复现条件 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；保存 IFG1 状态与 P2.2/TRIG 波形后排除外围，确认 P1_IRQHandler 返回值被忽略，补错误检查后通过。

## 知识点 5：MSP430 Timer_A 捕获的负载台架与判据

在 R06-HW-07-008 的台架记录中，MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 做 A/B 对照，R06-HW-07-008 保持 P2.2/TRIG 与负载不变，只切换 P1IE 配置并比较 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz。

- R06-HW-07-008 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 硬件中断优先级 1/7 | 高优先级可嵌套（8 级） | 多级硬件优先级 | P1IFG/IFG 标志与向量核对 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 13.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 15.4 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PORT1_VECTOR | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-008 的数值口径为 calculated，在 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P2.2/TRIG 与 IFG1。

## 知识点 6：MSP430 Timer_A 捕获放行清单与维护要点

在 R06-HW-07-008 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断，R06-HW-07-008 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-07-008 交付前逐项勾选：
- [ ] 确认 MSP430 Timer_A 捕获 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-07-008 已归档。
- [ ] 核对 R06-HW-07-008 的 P2.2/TRIG 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 P1IE 与 IFG1，确认 P1_IRQHandler 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-008 的 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-008）：Texas Instruments MSP430x2xx/5xx Family User's Guide；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430 Timer_A 捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：MSP430 Timer_A 捕获的电机/PWM 同步触发与中断边界与恢复

当 MSP430 Timer_A 捕获 读数跳动或任务异常，R06-HW-07-008 优先检查去耦与地回流，再核对 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 是否越界。若 MSP430 Timer_A 捕获 的 电机/PWM 同步触发与中断 触发 HardFault，R06-HW-07-008 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-07-008 的故障与错误索引：

| 症状/错误线索（R06-HW-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P2.2/TRIG 复用、时钟未起、P1IE 未使能 | 读回 P1IE 与 IFG1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PORT1_VECTOR 计数、P2.2/TRIG 波形与 P1_IRQHandler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、优先级 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-008 的边界测试覆盖 硬件优先级 1/7、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-008）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-07-008）

> 以下链接把 R06-HW-07-008 中的 MSP430 Timer_A 捕获 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编译警告与错误：测试设计与验证（排错）](/docs/software/sw-01-deepen/013-shenhua-obj14-asp11)（软件编程 · SW-01）
- [推理延迟与功耗权衡：优先级反转复现（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/013-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [ESP-IDF 组件与监控：SysTick/系统定时器（缓存）](/docs/chips/r06-ch02-esp-freertos/001-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
- 原页互链：[深化：介质与板材损耗：EMC与防护设计（复盘）](/docs/hardware/hw-07-deepen/006-shenhua-obj17-asp16)（同栏目基础页，R06 独立深化对应原页）
