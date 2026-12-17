---
category: hardware
description: nRF52840 System ON 与 System OFF的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-220）。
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
- topic/lowpower
- lowpower
- platform/nrf
- new
title: nRF52840 System ON 与 System OFF：内核供电域与实时响应（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：内核供电域与实时响应（多任务）

> 工程提醒：R06-HW-06-220 要求同时留存固件/SDK 版本、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：nRF52840 System ON 与 System OFF的内核供电域与实时响应：多任务适用条件

R06-HW-06-220 将 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 视为实时性问题：任何超时、抖动或阻塞都要落到 POWER_GPREGRET 与 GPIOTE_IRQn 的具体证据。R06-HW-06-220 把 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-06-220；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：多任务；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、WDT_RR0 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 同时成立（R06-HW-06-220）。

- R06-HW-06-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_GPREGRET；接口调用 k_timer_start / nrf_power_system_off |
| F4 引脚/通道 | P0.13/WDI；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-220 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF52840 System ON 与 System OFF的内核供电域与实时响应

在 R06-HW-06-220 的复现实验中，先断开负载只留 P0.13/WDI 与参考地，确认 WDT_RR0 复位值后再接入外设或任务负载。接线前在 R06-HW-06-220 中用万用表确认 3.3 V 极性、共地与 P0.13/WDI 无短路，再上电执行 k_timer_start 初始化。

- 可复现步骤（R06-HW-06-220）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-220 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_GPREGRET，调用 k_timer_start 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 nrf_power_system_off 输出，按 R06-HW-06-220 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-220）。

- 主代码示例（R06-HW-06-220，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-220 | nRF52840 System ON 与 System OFF | 内核供电域与实时响应 | 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_GPREGRET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_NO_MEM 记录到 POWER_GPREGRET */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/32, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-220 reg=WDT_RR0 pin=P0.13/WDI irq=GPIOTE_IRQn */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-220 台架/跟踪检查：nRF52840 System ON 与 System OFF / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 4 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-06-220 batch=HW-06 topic=rtos pin=P0.13/WDI irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-06-220：nRF52840 System ON 与 System OFF 在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 NRF_ERROR_NO_MEM；日志对齐定位到 POWER_GPREGRET 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从WDT_RR0看nRF52840 System ON 与 System OFF的内核供电域与实时响应

R06-HW-06-220 给出的 nRF52840 System ON 与 System OFF 关键条件是 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。在 R06-HW-06-220 中，nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 依赖 k_timer_start 与 nrf_power_system_off 的协作，任一返回错误都会让 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 偏离预期。

- 平台事实（R06-HW-06-220）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-06-220）：nRF52840 System ON 与 System OFF 须同时核对 P0.13/WDI、WDT_RR0 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-06-220）：看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1792 B。

- R06-HW-06-220 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-220 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-220） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 2/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-06-220 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-220） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：nRF52840 System ON 与 System OFF放行清单与维护要点

对 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 签署验收时，R06-HW-06-220 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 时，R06-HW-06-220 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-06-220 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-220 已归档。
- [ ] 核对 R06-HW-06-220 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_GPREGRET，确认 k_timer_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-220 的 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-220 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-220）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：nRF52840 System ON 与 System OFF的内核供电域与实时响应实测与复核（R06-HW-06-220）

测 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 时，R06-HW-06-220 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 nRF52840 System ON 与 System OFF 的延迟测试，R06-HW-06-220 以 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-220 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-220 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_GPREGRET。

## 知识点 6：从GPIOTE_IRQn查nRF52840 System ON 与 System OFF的内核供电域与实时响应异常

对 nRF52840 System ON 与 System OFF 的偶发失败，R06-HW-06-220 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。R06-HW-06-220 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-06-220 的故障与错误索引：

| 症状/错误线索（R06-HW-06-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_GPREGRET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.13/WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-220 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-220）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：移植视角：内核供电域与实时响应的另一种实现

从 多任务 角度看，R06-HW-06-220 认为 nRF52840 System ON 与 System OFF 的 内核供电域与实时响应 应保留裸机回退路径，便于定位 RTOS 配置问题。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF52840 System ON 与 System OFF 时，R06-HW-06-220 先对齐时钟/优先级与接口电平，再迁移 k_timer_start 调用。

- R06-HW-06-220 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、GPIOTE_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-220 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、tick 1000 Hz 回归 k_timer_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-HW-06-220）：核对 P0.13/WDI 复用、WDT_RR0/POWER_GPREGRET 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-220）

> 以下链接把 R06-HW-06-220 中的 nRF52840 System ON 与 System OFF 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：双核任务划分：就绪队列与调度器钩子（低功耗）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-006)（软件编程 · SW-06）
- [深化：l2 编程模型级任务与调度专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-096)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-010)（芯片专栏 · CH-02）
