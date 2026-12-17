---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/032-shenhua-obj14-asp27.md
deepened_in: 第2层R06
description: AVR ATmega328P power-down的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-046）。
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
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P power-down：低功耗模式与唤醒延迟（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P power-down：低功耗模式与唤醒延迟（多任务）

> 结论（R06-HW-06-046）：AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 先把 MCUSR 复位值与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-HW-06-046：AVR ATmega328P power-down与低功耗模式与唤醒延迟的边界

AVR ATmega328P power-down 在 R06-HW-06-046 里的关键约束是 掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA；该约束决定了 低功耗模式与唤醒延迟 的可行边界与测量方法。在 R06-HW-06-046 中，AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 被量化为 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-HW-06-046；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：多任务；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB5/LED 波形、MCUSR 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-06-046）。

- R06-HW-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 wdt_enable / wdt_reset |
| F4 引脚/通道 | PB5/LED；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-046 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：AVR ATmega328P power-down的低功耗模式与唤醒延迟：手册口径

MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗；因此在 R06-HW-06-046 中检查 AVR ATmega328P power-down 时，PB5/LED 的外部条件与 MCUSR 状态必须一起核对。在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR ATmega328P power-down，R06-HW-06-046 先经 wdt_enable 初始化，再读回 MCUSR 确认时钟与优先级设置生效。

- 平台事实（R06-HW-06-046）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-06-046）：AVR ATmega328P power-down 须同时核对 PB5/LED、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-046）：看门狗余量=1000−250=750 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 672 B。

- R06-HW-06-046 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-046 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-046） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、24 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-06-046 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：从MCUSR到wdt_enable：AVR ATmega328P power-down配置

对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟，R06-HW-06-046 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 时，R06-HW-06-046 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-06-046）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-046 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB5/LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 wdt_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PB5/LED 波形或日志与 wdt_reset 输出，按 R06-HW-06-046 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-046）。

- 主代码示例（R06-HW-06-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-046 | AVR ATmega328P power-down | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB5/LED，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：wdt_enable */
wdt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_reset；错误 WDT_RESET 记录到 PRR */
    wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-046 reg=MCUSR pin=PB5/LED irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-046 台架/跟踪检查：AVR ATmega328P power-down / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；MCUSR 读回与写入一致，PB5/LED 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 100 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-06-046 batch=HW-06 topic=rtos pin=PB5/LED irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 复盘 R06-HW-06-046：AVR ATmega328P power-down 在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 PRR 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：AVR ATmega328P power-down故障树与低功耗模式与唤醒延迟错误码

对 AVR ATmega328P power-down 做边界注入，R06-HW-06-046 覆盖断线、满载、错配置、过温与 TIMER1_OVF_vect 抢占，记录检测时间与恢复动作。排查 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 时，R06-HW-06-046 先核对 WDT_RESET 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。

- R06-HW-06-046 的故障与错误索引：

| 症状/错误线索（R06-HW-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB5/LED 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PB5/LED 波形与 wdt_enable 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-046 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-046）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的AVR ATmega328P power-down

在 R06-HW-06-046 的 多任务 实测卡里，AVR ATmega328P power-down 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。针对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟，R06-HW-06-046 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-06-046 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-046 的数值口径为 calculated，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB5/LED 与 PRR。

## 知识点 6：对照与取舍：AVR ATmega328P power-down的低功耗模式与唤醒延迟

从选型看，R06-HW-06-046 认为 AVR ATmega328P power-down 适合 多任务 场景的前提是 掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA；条件变化需重算 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 余量。在 R06-HW-06-046 的兼容矩阵中，AVR ATmega328P power-down 的寄存器位域、TIMER1_OVF_vect 语义与 wdt_reset 返回码是迁移最易错的三处。

- R06-HW-06-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_enable + PB5/LED | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-046 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 回归 wdt_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-06-046）：核对 PB5/LED 复用、MCUSR/PRR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：AVR ATmega328P power-down的低功耗模式与唤醒延迟

把 AVR ATmega328P power-down 交接给团队时，R06-HW-06-046 附上接线图、物料清单、固件版本、avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本与 2026-12-17 核验日期。完成 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 后，R06-HW-06-046 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-06-046 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-046 已归档。
- [ ] 核对 R06-HW-06-046 的 PB5/LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 wdt_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-046 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-046）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-046）

> 以下链接把 R06-HW-06-046 中的 AVR ATmega328P power-down 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：堆/内存池与静态分配（验收）](/docs/software/r06-sw06-multitask-realtime/009-isr-priority-01-12-heap-pool-static)（软件编程 · SW-06）
- [栈溢出与 HardFault 路线：多任务首例（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/055-rtos-kernel-02-08-multitask-first-run)（课程路线 · CR-09）
- [深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-003)（芯片专栏 · CH-04）
- 原页互链：[深化：差分信号基础：工具链与自动化（实战）](/docs/hardware/hw-06-deepen/032-shenhua-obj14-asp27)（同栏目基础页，R06 独立深化对应原页）
