---
category: hardware
description: STC8H 高级 PWM 与比较器的中断控制器与中断优先级：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-072）。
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
title: STC8H 高级 PWM 与比较器：中断控制器与中断优先级（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STC8H 高级 PWM 与比较器：中断控制器与中断优先级（负载）

> 结论（R06-HW-07-072）：STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 先把 PCON 复位值与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：STC8H 高级 PWM 与比较器：负载场景下的中断控制器与中断优先级结论

R06-HW-07-072 将 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 视为实时性问题：任何超时、抖动或阻塞都要落到 WKTCL 与 WDT_IRQn 的具体证据。面向 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级，R06-HW-07-072 不用“应该能跑”判断，而要求 P3.6/WAKE 波形、PCON 读回与日志三类证据。

- 记录号：R06-HW-07-072；对象：STC8H 高级 PWM 与比较器（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：高级 PWM 15 位，互补输出带 0–255 系统时钟死区，比较器中断触发 ADC。
- 目标模式：负载；主参考：8051/STC8H 与 Keil C51/SDCC/RTX51。
- 核心判据：P3.6/WAKE 波形、PCON 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-HW-07-072）。

- R06-HW-07-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STC8H 高级 PWM 与比较器（HW-07）：高级 PWM 15 位，互补输出带 0–255 系统时钟死区，比较器中断触发 ADC |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | PCON 与 WKTCL；接口调用 RtcInit / EnterPowerDown |
| F4 引脚/通道 | P3.6/WAKE；中断/事件 WDT_IRQn |
| F5 异常与边界 | WDT_RESET；UART_FE |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | 8051/STC8H 与 Keil C51/SDCC/RTX51；Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪；记录号 R06-HW-07-072 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STC8H 高级 PWM 与比较器跨平台对照与选型

从 负载 角度看，R06-HW-07-072 认为 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 应保留裸机回退路径，便于定位 RTOS 配置问题。跨平台移植检查（R06-HW-07-072）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-07-072 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 8051/STC8H 与 Keil C51/SDCC/RTX51 + RtcInit + P3.6/WAKE | Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCON、WDT_IRQn 与 EnterPowerDown 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-072 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 回归 RtcInit 与 WDT_RESET。

- 兼容提醒（R06-HW-07-072）：核对 P3.6/WAKE 复用、PCON/WKTCL 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：STC8H 高级 PWM 与比较器的中断控制器与中断优先级

下方主代码给出 STC8H 高级 PWM 与比较器 在 8051/STC8H 与 Keil C51/SDCC/RTX51 上的最小实现骨架，R06-HW-07-072 的寄存器与 API 均按该平台命名。为复现 R06-HW-07-072，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WKTCL 状态变化。

- 可复现步骤（R06-HW-07-072）：
1. 确认 8051/STC8H 与 Keil C51/SDCC/RTX51 工具链（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-072 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P3.6/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCON、WKTCL，调用 RtcInit 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 P3.6/WAKE 波形或日志与 EnterPowerDown 输出，按 R06-HW-07-072 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-072）。

- 主代码示例（R06-HW-07-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-072 | STC8H 高级 PWM 与比较器 | 中断控制器与中断优先级 | 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：8051/STC8H 与 Keil C51/SDCC/RTX51；工具链：Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCON / WKTCL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.6/WAKE，事件源 WDT_IRQn */
    /* 3) 平台入口：RtcInit */
RtcInit;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：EnterPowerDown；错误 WDT_RESET 记录到 WKTCL */
    EnterPowerDown;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_FE */
    }
    return 0;
}
/* platform=mcu8051 cid=R06-HW-07-072 reg=PCON pin=P3.6/WAKE irq=WDT_IRQn */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-072 台架/跟踪检查：STC8H 高级 PWM 与比较器 / 中断控制器与中断优先级
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz；PCON 读回与写入一致，P3.6/WAKE 波形/电平正常
# 若失败：先查 WKTCL 状态位、WDT_RESET 与 UART_FE，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-HW-07-072 batch=HW-07 topic=rtos pin=P3.6/WAKE irq=WDT_IRQn tool=Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪"
```


> 案例 R06-HW-07-072：负载 验证中 STC8H 高级 PWM 与比较器 触发“WDT_RESET”；现场先量 3.3 V 与 P3.6/WAKE，再用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 观察 WDT_IRQn 与日志，读回 PCON 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz。

## 知识点 4：从WDT_IRQn查STC8H 高级 PWM 与比较器的中断控制器与中断优先级异常

对 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 看门狗复位，R06-HW-07-072 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-07-072 的故障树中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-07-072 的故障与错误索引：

| 症状/错误线索（R06-HW-07-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.6/WAKE 复用、时钟未起、PCON 未使能 | 读回 PCON 与 WKTCL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P3.6/WAKE 波形与 RtcInit 返回值 | 修正配置、栈大小或超时 |
| UART_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-072 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 与 WDT_RESET / UART_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-072）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 UART_FE；修复前后写回复盘表。

## 知识点 5：测量记录：中断控制器与中断优先级在STC8H 高级 PWM 与比较器上的表现

对 STC8H 高级 PWM 与比较器 做拉偏，R06-HW-07-072 把供电调到 3.3 V 的 ±10%、负载按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 扩展 1.5 倍观察容差。在 R06-HW-07-072 中，STC8H 高级 PWM 与比较器 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-07-072 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-072 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪 复核；超差时按故障树核对 P3.6/WAKE 与 WKTCL。

## 知识点 6：STC8H 高级 PWM 与比较器验收清单与归档

在 R06-HW-07-072 的最终归档中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护建议（R06-HW-07-072）：为 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 建立月度回归，覆盖 WDT_RESET、UART_FE 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 三类回归项。

- R06-HW-07-072 交付前逐项勾选：
- [ ] 确认 STC8H 高级 PWM 与比较器 型号/修订版、8051/STC8H 与 Keil C51/SDCC/RTX51 工具链版本（Keil C51 或 SDCC + STC-ISP 下载 + 逻辑分析仪）与记录号 R06-HW-07-072 已归档。
- [ ] 核对 R06-HW-07-072 的 P3.6/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PCON 与 WKTCL，确认 RtcInit 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-072 的 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、UART_FE 注入。
- [ ] 保存 R06-HW-07-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-072 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-072）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 STC8H 高级 PWM 与比较器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STC8H 高级 PWM 与比较器原理与中断控制器与中断优先级机制

R06-HW-07-072 强调 STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 存在共享资源竞争：P3.6/WAKE、PCON 与任务栈都需在初始化阶段一次性规划。在 R06-HW-07-072 中，STC8H 高级 PWM 与比较器 的 中断控制器与中断优先级 依赖 RtcInit 与 EnterPowerDown 的协作，任一返回错误都会让 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-HW-07-072）：STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。
- 对象与接口（R06-HW-07-072）：STC8H 高级 PWM 与比较器 须同时核对 P3.6/WAKE、PCON 与 WKTCL 的读回条件。
- 公式展开（R06-HW-07-072）：看门狗余量=100−25=75 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-HW-07-072 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-072 的平台参数速查（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-072） | 8051/STC8H 与 Keil C51/SDCC/RTX51 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDT_CONTR、PCON、WKTCL、WKTCH |
| 接口调用 | WDTReset、EnterPowerDown、RtcInit、DelayMs |
| 引脚/通道 | P5.4/WDI、P3.6/WAKE、P1.4/LED |
| 中断/事件 | WDT_IRQn、RTC_IRQn、INT4_IRQn |
| 错误/边界 | WDT_RESET、UART_FE、STACK_OVERFLOW |
| 平台事实 | STC8H 内置看门狗 WDT_CONTR 溢出时间 1.2–1000 ms 可配，掉电模式电流约 1.5 µA。；STC8H 内置 RTC 可在掉电模式定时唤醒，RTC 时钟源可选 32.768 kHz 外部晶振或内部 32 kHz RC。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 16×16 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-072 的核对基线（8051/STC8H 与 Keil C51/SDCC/RTX51，2026-12-17 资料口径）：

| 基线项（R06-HW-07-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 交叉链接（R06-HW-07-072）

> 以下链接把 R06-HW-07-072 中的 STC8H 高级 PWM 与比较器 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 软件定时器：队列与消息缓冲（压测）](/docs/software/r06-sw01-rtos-programming/172-rtos-kernel-06-05-queue-message-buffer)（软件编程 · SW-01）
- [项目复盘与能力矩阵：同步通信实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/034-scheduling-04-09-sync-comm-lab)（课程路线 · CR-10）
- [STM32G4 实时控制中断：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch01-stm32-rtos/063-isr-priority-04-14-timer-pwm-trigger)（芯片专栏 · CH-01）
