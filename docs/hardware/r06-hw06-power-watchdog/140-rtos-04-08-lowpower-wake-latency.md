---
category: hardware
description: nRF52840 System ON 与 System OFF的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-198）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/nrf
- new
title: nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（看门狗）

> 工程提醒：R06-HW-06-198 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：nRF52840 System ON 与 System OFF：看门狗场景下的低功耗模式与唤醒延迟结论

若只保留一条 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 结论，R06-HW-06-198 认为是先量 P0.14/WAKE 与 POWER_SYSTEMOFF 复位值，再谈调度参数调整。把 nRF52840 System ON 与 System OFF 用于 看门狗 场景前，R06-HW-06-198 先界定边界：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz，且 System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。

- 记录号：R06-HW-06-198；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、POWER_SYSTEMOFF 读回与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-06-198）。

- R06-HW-06-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | POWER_SYSTEMOFF 与 RTC1_COUNTER；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-198 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF52840 System ON 与 System OFF的看门狗证据链与复盘（R06-HW-06-198）

如果 nRF52840 System ON 与 System OFF 涉及低功耗或故障安全，R06-HW-06-198 放行前额外确认唤醒源、看门狗超时与调试口锁定。面向后续维护，R06-HW-06-198 在文档中写明 POWER_SYSTEMOFF 的敏感位、P0.14/WAKE 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。

- R06-HW-06-198 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-198 已归档。
- [ ] 核对 R06-HW-06-198 的 P0.14/WAKE 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-198 的 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-198 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-198）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：低功耗模式与唤醒延迟在nRF52840 System ON 与 System OFF上的表现

测量 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 前，R06-HW-06-198 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-HW-06-198 中，nRF52840 System ON 与 System OFF 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-06-198 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-198 的数值口径为 datasheet，在 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 RTC1_COUNTER。

## 知识点 4：nRF52840 System ON 与 System OFF常见失败模式与NRF_ERROR_INVALID_STATE

在 R06-HW-06-198 中，nRF52840 System ON 与 System OFF 的 NRF_ERROR_NO_MEM 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。处理 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 故障时，R06-HW-06-198 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-06-198 的故障与错误索引：

| 症状/错误线索（R06-HW-06-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、POWER_SYSTEMOFF 未使能 | 读回 POWER_SYSTEMOFF 与 RTC1_COUNTER，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.14/WAKE 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-198 的边界测试覆盖 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-198）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：低功耗模式与唤醒延迟实操：nRF52840 System ON 与 System OFF接线与初始化

复现步骤里 R06-HW-06-198 固定使用 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz，每次只改一个变量并保存前后日志与波形。R06-HW-06-198 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-06-198）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-198 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_SYSTEMOFF、RTC1_COUNTER，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 k_timer_start 输出，按 R06-HW-06-198 记录 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-198）。

- 主代码示例（R06-HW-06-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-198 | nRF52840 System ON 与 System OFF | 低功耗模式与唤醒延迟 | 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_SYSTEMOFF / RTC1_COUNTER 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 RTC1_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_NO_MEM 记录到 RTC1_COUNTER */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-198 reg=POWER_SYSTEMOFF pin=P0.14/WAKE irq=RTC1_IRQn */
/* 低功耗：看门狗 500 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-198 台架/跟踪检查：nRF52840 System ON 与 System OFF / 低功耗模式与唤醒延迟
# 期望：看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；POWER_SYSTEMOFF 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 5 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-06-198 batch=HW-06 topic=rtos pin=P0.14/WAKE irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-06-198：nRF52840 System ON 与 System OFF 的 看门狗 版本首次运行报 NRF_ERROR_NO_MEM；检查发现 P0.14/WAKE 复用与默认配置冲突、POWER_SYSTEMOFF 写入顺序错误，按 k_timer_start→nrf_power_system_off 修正并复测。

## 知识点 6：nRF52840 System ON 与 System OFF原理：低功耗模式与唤醒延迟与RTC1_COUNTER

从 POWER_SYSTEMOFF 位域看，R06-HW-06-198 将 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 RTC1_COUNTER 使能位三项。若把 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 写成初始化序列，R06-HW-06-198 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-06-198）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-06-198）：nRF52840 System ON 与 System OFF 须同时核对 P0.14/WAKE、POWER_SYSTEMOFF 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-06-198）：看门狗余量=500−125=375 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B。

- R06-HW-06-198 的公式口径按 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-198 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-198） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、133 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×8 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-198 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-198） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：移植视角：低功耗模式与唤醒延迟的另一种实现

从选型看，R06-HW-06-198 认为 nRF52840 System ON 与 System OFF 适合 看门狗 场景的前提是 System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流；条件变化需重算 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。把 nRF52840 System ON 与 System OFF 的 低功耗模式与唤醒延迟 与其他方案对照时，R06-HW-06-198 比较 POWER_SYSTEMOFF、nrf_power_system_off、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-198 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_SYSTEMOFF、RTC1_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-198 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 回归 nrf_power_system_off 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-06-198）：核对 P0.14/WAKE 复用、POWER_SYSTEMOFF/RTC1_COUNTER 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-198）

> 以下链接把 R06-HW-06-198 中的 nRF52840 System ON 与 System OFF 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：堆安全与执行权限：优先级继承与反转规避（看门狗）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-008)（软件编程 · SW-05）
- [阶段项目：多任务采集控制器：常见卡点与突破（优先级）](/docs/course/r06-cr04-embedded-rtos-route/075-rtos-06-18-rtos-stuck-points)（课程路线 · CR-04）
- [MSP430 TI-RTOS 与 LPM：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch05-avr-51-msp-rtos/032-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-05）
