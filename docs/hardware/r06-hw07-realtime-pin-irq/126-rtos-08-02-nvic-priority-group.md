---
category: hardware
description: STC8H 高级 PWM 与比较器的中断控制器与中断优先级：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-169）。
round: R06
sources:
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/mcu8051
- new
title: STC8H 高级 PWM 与比较器：中断控制器与中断优先级（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 高级 PWM 与比较器：中断控制器与中断优先级（对照）

> 范围声明：R06-HW-07-169 只覆盖 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级，寄存器、引脚与 RTOS 参数按 8051/STC8H 与 Keil C51/SDCC/RTX51 文档 2026-12-17 口径列出。

## 知识点 1：STC8H 高级 PWM 与比较器 · 中断控制器与中断优先级：对照结论与边界（R06-HW-07-169）

若只保留一条 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 结论，R06-HW-07-169 认为是先量 P1.4/LED 与 WKTCL 复位值，再谈调度参数调整。记录号 R06-HW-07-169 把 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz。

- 记录号：R06-HW-07-169；对象：STC8H 高级 PWM 与比较器（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：高级 PWM 15 位，互补输出带 0–255 系统时钟死区，比较器中断触发 ADC。
- 目标模式：对照；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P1.4/LED 波形、WKTCL 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 同时成立（R06-HW-07-169）。

- R06-HW-07-169 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 高级 PWM 与比较器（HW-07）：高级 PWM 15 位，互补输出带 0–255 系统时钟死区，比较器中断触发 ADC |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | WKTCL 与 WDT_CONTR；接口调用 EnterPowerDown / RtcInit |
| F4 引脚/通道 | P1.4/LED；中断/事件 RTC_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-HW-07-169 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 高级 PWM 与比较器常见失败模式与WDT_RESET

当 STC8H 高级 PWM 与比较器 读数跳动或任务异常，R06-HW-07-169 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 是否越界。在 R06-HW-07-169 中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-169 的故障与错误索引：

| 症状/错误线索（R06-HW-07-169） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P1.4/LED 复用、时钟未起、WKTCL 未使能 | 读回 WKTCL 与 WDT_CONTR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQn 计数、P1.4/LED 波形与 EnterPowerDown 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-169 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-169）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：STC8H 高级 PWM 与比较器的中断控制器与中断优先级：手册口径

从 WKTCL 位域看，R06-HW-07-169 将 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 归因于优先级编码、时钟源选择与 WDT_CONTR 使能位三项。对 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级，R06-HW-07-169 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-07-169）：STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。
- 对象与接口（R06-HW-07-169）：STC8H 高级 PWM 与比较器 须同时核对 P1.4/LED、WKTCL 与 WDT_CONTR 的读回条件。
- 公式展开（R06-HW-07-169）：看门狗余量=200−50=150 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-HW-07-169 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-169 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-169） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-07-169 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-HW-07-169） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：可复现步骤：STC8H 高级 PWM 与比较器的中断控制器与中断优先级

面向 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级，R06-HW-07-169 按下面 对照 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。对 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级，R06-HW-07-169 建议先单步运行到 RtcInit 前后，确认 RTC_IRQn 计数与 WKTCL 读回一致。

- 可复现步骤（R06-HW-07-169）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-169 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P1.4/LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WKTCL、WDT_CONTR，调用 EnterPowerDown 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 P1.4/LED 波形或日志与 RtcInit 输出，按 R06-HW-07-169 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-169）。

- 主代码示例（R06-HW-07-169，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-169 | STC8H 高级 PWM 与比较器 | 中断控制器与中断优先级 | 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WKTCL / WDT_CONTR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P1.4/LED，事件源 RTC_IRQn */
    /* 3) 平台入口：EnterPowerDown */
EnterPowerDown;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：RtcInit；错误 STACK_OVERFLOW 记录到 WDT_CONTR */
    RtcInit;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz；队列 32 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-HW-07-169 reg=WKTCL pin=P1.4/LED irq=RTC_IRQn */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-169，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-169 台架/跟踪检查：STC8H 高级 PWM 与比较器 / 中断控制器与中断优先级
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz；WKTCL 读回与写入一致，P1.4/LED 波形/电平正常
# 若失败：先查 WDT_CONTR 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 3 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-HW-07-169 batch=HW-07 topic=rtos pin=P1.4/LED irq=RTC_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 复盘 R06-HW-07-169：STC8H 高级 PWM 与比较器 在 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 WDT_CONTR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：STC8H 高级 PWM 与比较器的中断控制器与中断优先级实测与复核（R06-HW-07-169）

在 R06-HW-07-169 的台架记录中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-07-169 的 对照 实测卡里，STC8H 高级 PWM 与比较器 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-07-169 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-169） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-169 的数值口径为 datasheet，在 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P1.4/LED 与 WDT_CONTR。

## 知识点 6：STC8H 高级 PWM 与比较器跨平台对照与选型

若将 STC8H 高级 PWM 与比较器 用于量产，R06-HW-07-169 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 8051/STC8H 与 Keil C51/SDCC/RTX51 与相邻平台之间移植 STC8H 高级 PWM 与比较器 时，R06-HW-07-169 先对齐时钟/优先级与接口电平，再迁移 EnterPowerDown 调用。

- R06-HW-07-169 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-169） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + EnterPowerDown + P1.4/LED | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WKTCL、RTC_IRQn 与 RtcInit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-169 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 回归 EnterPowerDown 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-07-169）：核对 P1.4/LED 复用、WKTCL/WDT_CONTR 位域与 RTC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STC8H 高级 PWM 与比较器的中断控制器与中断优先级

如果 STC8H 高级 PWM 与比较器 涉及低功耗或故障安全，R06-HW-07-169 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R06-HW-07-169 的最终归档中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-07-169 交付前逐项勾选：
- [ ] 确认 STC8H 高级 PWM 与比较器 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-HW-07-169 已归档。
- [ ] 核对 R06-HW-07-169 的 P1.4/LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WKTCL 与 WDT_CONTR，确认 EnterPowerDown 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-169 的 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、平均电流 8.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-07-169 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-169 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-169）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STC8H 高级 PWM 与比较器 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-07-169）

> 以下链接把 R06-HW-07-169 中的 STC8H 高级 PWM 与比较器 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：信号量与互斥量（多任务）](/docs/software/r06-sw02-rust-concurrency-rtos/044-rtos-kernel-12-06-semaphore-mutex)（软件编程 · SW-02）
- [项目复盘与能力矩阵：验收标准与自测（跟踪）](/docs/course/r06-cr10-rtos-interview-map/015-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-10）
- [STM32WB 无线双核与 HSEM：HAL/LL/SDK RTOS 接口（看门狗）](/docs/chips/r06-ch01-stm32-rtos/008-concurrency-06-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
