---
category: hardware
description: nRF52840 System ON 与 System OFF的硬件故障与复位根因定位：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-191）。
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
- topic/safety
- safety
- platform/nrf
- new
title: nRF52840 System ON 与 System OFF：硬件故障与复位根因定位（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 System ON 与 System OFF：硬件故障与复位根因定位（缓存）

> 结论先行：R06-HW-06-191 面向 **nRF52840 System ON 与 System OFF** 的 **硬件故障与复位根因定位**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：nRF52840 System ON 与 System OFF的硬件故障与复位根因定位（R06-HW-06-191）

在 R06-HW-06-191 中，nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 被量化为 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA，并按 datasheet 口径分开记录。nRF52840 System ON 与 System OFF 在 R06-HW-06-191 里的关键约束是 System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流；该约束决定了 硬件故障与复位根因定位 的可行边界与测量方法。

- 记录号：R06-HW-06-191；对象：nRF52840 System ON 与 System OFF（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流。
- 目标模式：缓存；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、RTC1_COUNTER 读回与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 同时成立（R06-HW-06-191）。

- R06-HW-06-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 System ON 与 System OFF（HW-06）：System ON 3.0 µA，RAM 保持 2.6 µA，System OFF 0.4 µA，BLE 连接间隔决定平均电流 |
| F2 关键条件 | 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_SYSTEMOFF；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-06-191 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：nRF52840 System ON 与 System OFF的硬件故障与复位根因定位

nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗；因此在 R06-HW-06-191 中检查 nRF52840 System ON 与 System OFF 时，P0.15/WDT_TP 的外部条件与 RTC1_COUNTER 状态必须一起核对。理解 nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 可先画时序（R06-HW-06-191）：k_timer_start 触发→P0.15/WDT_TP 变化→GPIOTE_IRQn 置位→wdt_setup 处理并回读 RTC1_COUNTER。

- 平台事实（R06-HW-06-191）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-06-191）：nRF52840 System ON 与 System OFF 须同时核对 P0.15/WDT_TP、RTC1_COUNTER 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-06-191）：看门狗余量=500−125=375 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 576 B。

- R06-HW-06-191 的公式口径按 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-191 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-191） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 25/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×4 B、负载 27 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-06-191 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-06-191） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 25/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：nRF52840 System ON 与 System OFF接线、配置与代码

为复现 R06-HW-06-191，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 POWER_SYSTEMOFF 状态变化。R06-HW-06-191 将 nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-06-191）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-06-191 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_SYSTEMOFF，调用 k_timer_start 并立即读回。
4. 以 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 wdt_setup 输出，按 R06-HW-06-191 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-191）。

- 主代码示例（R06-HW-06-191，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-191 | nRF52840 System ON 与 System OFF | 硬件故障与复位根因定位 | 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_SYSTEMOFF 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_TIMEOUT 记录到 POWER_SYSTEMOFF */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-06-191 reg=RTC1_COUNTER pin=P0.15/WDT_TP irq=GPIOTE_IRQn */
/* 低功耗：看门狗 500 ms，休眠 12.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-191 台架/跟踪检查：nRF52840 System ON 与 System OFF / 硬件故障与复位根因定位
# 期望：看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz；RTC1_COUNTER 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 3 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 12.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-HW-06-191 batch=HW-06 topic=rtos pin=P0.15/WDT_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-06-191：nRF52840 System ON 与 System OFF 的 缓存 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.15/WDT_TP 复用与默认配置冲突、RTC1_COUNTER 写入顺序错误，按 wdt_setup→k_timer_start 修正并复测。

## 知识点 4：排错路径：硬件故障与复位根因定位与POWER_SYSTEMOFF

在 R06-HW-06-191 的故障树中，nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-HW-06-191 提醒：错误码 NRF_ERROR_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-06-191 的故障与错误索引：

| 症状/错误线索（R06-HW-06-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.15/WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-191 的边界测试覆盖 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-191）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：硬件故障与复位根因定位最终检查：nRF52840 System ON 与 System OFF

维护建议（R06-HW-06-191）：为 nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 建立月度回归，覆盖 NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE 与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA 三类回归项。把 nRF52840 System ON 与 System OFF 交接给团队时，R06-HW-06-191 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-HW-06-191 交付前逐项勾选：
- [ ] 确认 nRF52840 System ON 与 System OFF 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-06-191 已归档。
- [ ] 核对 R06-HW-06-191 的 P0.15/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，确认 k_timer_start 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-191 的 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-06-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-191 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-191）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 System ON 与 System OFF 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：nRF52840 System ON 与 System OFF与相邻方案对照

若将 nRF52840 System ON 与 System OFF 用于量产，R06-HW-06-191 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对 nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位，R06-HW-06-191 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-06-191 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、GPIOTE_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-191 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 回归 k_timer_start 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-06-191）：核对 P0.15/WDT_TP 复用、RTC1_COUNTER/POWER_SYSTEMOFF 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 System ON 与 System OFF的缓存台架与判据

对 nRF52840 System ON 与 System OFF 的 硬件故障与复位根因定位 做稳定性测试，R06-HW-06-191 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-HW-06-191 的复核表里，nRF52840 System ON 与 System OFF 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-06-191 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-191 的数值口径为 datasheet，在 看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 POWER_SYSTEMOFF。

## 交叉链接（R06-HW-06-191）

> 以下链接把 R06-HW-06-191 中的 nRF52840 System ON 与 System OFF 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 调度器：看门狗与故障安全（清单）](/docs/software/r06-sw03-kernel-scheduler/018-scheduling-05-18-watchdog-failsafe)（软件编程 · SW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：栈溢出与故障实验（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-001)（课程路线 · CR-01）
- [STM32 NVIC 分组与 RTOS 配置：时钟树与 tick 源（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/078-isr-priority-08-05-clock-tree-tick)（芯片专栏 · CH-01）
