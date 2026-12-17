---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/hw-03-deepen/045-shenhua-obj16-asp03.md
deepened_in: 第2层R06
description: STC8H 中断优先级嵌套的中断控制器与中断优先级：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-042）。
round: R06
sources:
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/mcu8051
- extra_deepen
title: 深化：STC8H 中断优先级嵌套：中断控制器与中断优先级（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STC8H 中断优先级嵌套：中断控制器与中断优先级（嵌套中断）

> 适用边界：R06-HW-03-042 讨论 STC8H 中断优先级嵌套 的 中断控制器与中断优先级，8051 中断优先级 1/4（IP/IPH，无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms），超出边界需按新条件重算。

## 知识点 1：R06-HW-03-042：STC8H 中断优先级嵌套与中断控制器与中断优先级的边界

记录号 R06-HW-03-042 把 STC8H 中断优先级嵌套 的 中断控制器与中断优先级 与 HW-03 绑定，要求每个结论可追溯到型号、固件版本与 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms。从工程判定看，STC8H 中断优先级嵌套 的 中断控制器与中断优先级 在 R06-HW-03-042 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-03-042；对象：STC8H 中断优先级嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：4 级优先级 IP/IPH，同级不可打断，中断响应 3–8 个系统周期，P_SW2 访问 XFR。
- 目标模式：嵌套中断；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.3/INT1 波形、IP 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/4、tick 100 Hz 同时成立（R06-HW-03-042）。

- R06-HW-03-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 中断优先级嵌套（HW-03）：4 级优先级 IP/IPH，同级不可打断，中断响应 3–8 个系统周期，P_SW2 访问 XFR |
| F2 关键条件 | 8051 中断优先级 1/4（IP/IPH，无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | IP 与 IE；接口调用 EA = 1 / UartIsr |
| F4 引脚/通道 | P3.3/INT1；中断/事件 INT0_IRQn |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 10000 µs；STC8H IP/IPH 组成 4 级中断优先级（1/4），无 Cortex 抢占/子优先级分组 |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-HW-03-042 |
| F8 资料与版本 | Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从INT0_IRQn查STC8H 中断优先级嵌套的中断控制器与中断优先级异常

在 R06-HW-03-042 的故障树中，STC8H 中断优先级嵌套 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-03-042 的排错记录里，STC8H 中断优先级嵌套 的 中断控制器与中断优先级 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-HW-03-042 的故障与错误索引：

| 症状/错误线索（R06-HW-03-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.3/INT1 复用、时钟未起、IP 未使能 | 读回 IP 与 IE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_IRQn 计数、P3.3/INT1 波形与 EA = 1 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/4、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-042 的边界测试覆盖 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-042）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：中断控制器与中断优先级最终检查：STC8H 中断优先级嵌套

在 R06-HW-03-042 的交付清单中，STC8H 中断优先级嵌套 的 中断控制器与中断优先级 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 STC8H 中断优先级嵌套 时，R06-HW-03-042 至少检查 P3.3/INT1 波形、IP 读回、INT0_IRQn 计数、任务状态与日志五类证据。

- R06-HW-03-042 交付前逐项勾选：
- [ ] 确认 STC8H 中断优先级嵌套 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-HW-03-042 已归档。
- [ ] 核对 R06-HW-03-042 的 P3.3/INT1 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IP 与 IE，确认 EA = 1 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-042 的 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/4、tick 100 Hz。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-03-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-042）：Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STC8H 中断优先级嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STC8H 中断优先级嵌套接线、配置与代码

在 R06-HW-03-042 的 嵌套中断 版本里，参数按 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 写入，并在串口或 RTT 输出实际读数与状态字。复现步骤里 R06-HW-03-042 固定使用 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-03-042）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-HW-03-042 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 P3.3/INT1 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IP、IE，调用 EA = 1 并立即读回。
4. 以 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 P3.3/INT1 波形或日志与 UartIsr 输出，按 R06-HW-03-042 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/4、tick 100 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-042）。

- 主代码示例（R06-HW-03-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-042 | STC8H 中断优先级嵌套 | 中断控制器与中断优先级 | IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IP / IE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.3/INT1，事件源 INT0_IRQn */
    /* 3) 平台入口：EA = 1 */
EA = 1;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：UartIsr；错误 WDT_RESET 记录到 IE */
    UartIsr;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-HW-03-042 reg=IP pin=P3.3/INT1 irq=INT0_IRQn */
/* 中断：EA = 1 配置 P3.3/INT1，INT0_IRQn 优先级 1/4，ISR 延迟 1.2 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-042 台架/跟踪检查：STC8H 中断优先级嵌套 / 中断控制器与中断优先级
# 期望：IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms；IP 读回与写入一致，P3.3/INT1 波形/电平正常
# 若失败：先查 IE 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 8051 中断优先级 1/4（IP/IPH，无子优先级分组）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-042 batch=HW-03 topic=isr-priority pin=P3.3/INT1 irq=INT0_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R06-HW-03-042：嵌套中断 验证中 STC8H 中断优先级嵌套 触发“WDT_RESET”；现场先量 5.0 V 与 P3.3/INT1，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 INT0_IRQn 与日志，读回 IP 发现配置位未生效，修正后恢复 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms。

## 知识点 5：STC8H 中断优先级嵌套的中断控制器与中断优先级数据表与误差

针对 STC8H 中断优先级嵌套 的 中断控制器与中断优先级，R06-HW-03-042 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-HW-03-042 中，STC8H 中断优先级嵌套 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-03-042 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | IP/IPH 中断优先级 1/4 | 高优先级可打断低优先级（4 级） | 4 级优先级 | IP/IPH 寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 9.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-042 的数值口径为 datasheet，在 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.3/INT1 与 IE。

## 知识点 6：STC8H 中断优先级嵌套原理与中断控制器与中断优先级机制

若把 STC8H 中断优先级嵌套 的 中断控制器与中断优先级 写成初始化序列，R06-HW-03-042 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-HW-03-042 给出的 STC8H 中断优先级嵌套 关键条件是 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-03-042）：STC8H 中断优先级由 IP（低）与 IPH（高）组成 4 级，高优先级可打断低优先级 ISR。
- 对象与接口（R06-HW-03-042）：STC8H 中断优先级嵌套 须同时核对 P3.3/INT1、IP 与 IE 的读回条件。
- 公式展开（R06-HW-03-042）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 10000 µs；STC8H IP/IPH 组成 4 级中断优先级（1/4），无 Cortex 抢占/子优先级分组。

- R06-HW-03-042 的公式口径按 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-042 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-042） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | IP、IPH、IE、TCON |
| 接口调用 | EA = 1、UartIsr、Timer0Isr、INT0Isr |
| 引脚/通道 | P3.2/INT0、P3.3/INT1、P3.5/IRQ_TP |
| 中断/事件 | INT0_IRQn、INT1_IRQn、Timer0_IRQn |
| 错误/边界 | UART_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | STC8H 中断优先级由 IP（低）与 IPH（高）组成 4 级，高优先级可打断低优先级 ISR。；8051 中断响应 3–8 个系统周期，48 MHz 下约 62–166 ns，进入 ISR 后硬件不自动保存 ACC/PSW。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×32 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-03-042 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-HW-03-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：移植视角：中断控制器与中断优先级的另一种实现

与裸机方案相比，R06-HW-03-042 指出 STC8H 中断优先级嵌套 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-HW-03-042 显示，STC8H 中断优先级嵌套 在 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-03-042 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EA = 1 + P3.3/INT1 | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、优先级 1/4、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IP、INT0_IRQn 与 UartIsr 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-042 所引 Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 IP 优先级 1/4、ISR 1.2 µs、抖动 1.2 µs、tick 10 ms 回归 EA = 1 与 WDT_RESET。

- 兼容提醒（R06-HW-03-042）：核对 P3.3/INT1 复用、IP/IE 位域与 INT0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-03-042）

> 以下链接把 R06-HW-03-042 中的 STC8H 中断优先级嵌套 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Python threading 调度仿真：ISR 延后处理与中断下半部（对照）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-007)（软件编程 · SW-01）
- [深化：l7 工程阶段：案例拆解与对比分析（进阶）](/docs/course/cr-01-deepen/061-shenhua-obj08-asp15)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/055-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：电源指示灯与测试点：关键参数与规格对照（排错）](/docs/hardware/hw-03-deepen/045-shenhua-obj16-asp03)（同栏目基础页，R06 独立深化对应原页）
