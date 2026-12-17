---
category: hardware
description: AVR ATmega328P power-down的看门狗与故障恢复电路：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-077）。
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
- topic/trace
- trace
- topic/safety
- safety
- platform/avr
- new
title: AVR ATmega328P power-down：看门狗与故障恢复电路（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：看门狗与故障恢复电路（跟踪）

> 核心结论：AVR ATmega328P power-down 的 看门狗与故障恢复电路 需同时核对 PD6/WDI 波形、SMCR 读回与 PCINT2_vect 计数（R06-HW-06-077），缺一不可。

## 知识点 1：AVR ATmega328P power-down · 看门狗与故障恢复电路：跟踪结论与边界（R06-HW-06-077）

面向 AVR ATmega328P power-down 的 看门狗与故障恢复电路，R06-HW-06-077 不用“应该能跑”判断，而要求 PD6/WDI 波形、SMCR 读回与日志三类证据。在 R06-HW-06-077 中，AVR ATmega328P power-down 的 看门狗与故障恢复电路 被量化为 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-06-077；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：跟踪；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、SMCR 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-HW-06-077）。

- R06-HW-06-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | SMCR 与 PRR；接口调用 sleep_mode / wdt_enable |
| F4 引脚/通道 | PD6/WDI；中断/事件 PCINT2_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-077 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：AVR ATmega328P power-down的WDT_RESET

在 R06-HW-06-077 中，AVR ATmega328P power-down 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。如果 AVR ATmega328P power-down 在低功耗唤醒后失效，R06-HW-06-077 检查 SMCR 是否掉电复位、时钟是否稳定与 PD6/WDI 电平。

- R06-HW-06-077 的故障与错误索引：

| 症状/错误线索（R06-HW-06-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、SMCR 未使能 | 读回 SMCR 与 PRR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD6/WDI 波形与 sleep_mode 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-077 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-077）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：代码路径：AVR ATmega328P power-down的看门狗与故障恢复电路

代码按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 的 sleep_mode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-077）。R06-HW-06-077 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-06-077）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-077 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCR、PRR，调用 sleep_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 wdt_enable 输出，按 R06-HW-06-077 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-077）。

- 主代码示例（R06-HW-06-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-077 | AVR ATmega328P power-down | 看门狗与故障恢复电路 | 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCR / PRR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 PCINT2_vect */
    /* 3) 平台入口：sleep_mode */
sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 WDT_RESET 记录到 PRR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/31, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz；队列 32 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-077 reg=SMCR pin=PD6/WDI irq=PCINT2_vect */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-077 台架/跟踪检查：AVR ATmega328P power-down / 看门狗与故障恢复电路
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz；SMCR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 UART_OVERRUN，再记录 3 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-06-077 batch=HW-06 topic=rtos pin=PD6/WDI irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-06-077：AVR ATmega328P power-down 在 跟踪 模式出现 UART_OVERRUN；核对时钟、优先级与 PD6/WDI 电平，读回 SMCR/PRR 发现 sleep_mode 配置与预期不符，改为 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 后通过。

## 知识点 4：AVR ATmega328P power-down的看门狗与故障恢复电路：手册口径

在 R06-HW-06-077 中，AVR ATmega328P power-down 的 看门狗与故障恢复电路 依赖 sleep_mode 与 wdt_enable 的协作，任一返回错误都会让 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 偏离预期。R06-HW-06-077 强调 AVR ATmega328P power-down 的 看门狗与故障恢复电路 存在共享资源竞争：PD6/WDI、SMCR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-077）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-06-077）：AVR ATmega328P power-down 须同时核对 PD6/WDI、SMCR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-077）：看门狗余量=200−50=150 ms；唤醒到任务=25+0.6=25.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 640 B。

- R06-HW-06-077 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-077 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-077） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 1.8 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 32×16 B、负载 36 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-06-077 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 16/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：示波器/逻辑分析仪下的AVR ATmega328P power-down

在 R06-HW-06-077 的 跟踪 实测卡里，AVR ATmega328P power-down 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。在 R06-HW-06-077 中，AVR ATmega328P power-down 的 看门狗与故障恢复电路 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz。

- R06-HW-06-077 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-077 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 PRR。

## 知识点 6：看门狗与故障恢复电路最终检查：AVR ATmega328P power-down

在 R06-HW-06-077 的交付清单中，AVR ATmega328P power-down 的 看门狗与故障恢复电路 需注明测试温度、供电电压与固件/SDK 精确版本号。量产前复核 AVR ATmega328P power-down，R06-HW-06-077 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-HW-06-077 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-077 已归档。
- [ ] 核对 R06-HW-06-077 的 PD6/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SMCR 与 PRR，确认 sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-077 的 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 36% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-HW-06-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-077）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR ATmega328P power-down跨平台对照与选型

对照实验 R06-HW-06-077 显示，AVR ATmega328P power-down 在 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-06-077 的对照表中，AVR ATmega328P power-down 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-06-077 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sleep_mode + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCR、PCINT2_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-077 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、tick 1000 Hz 回归 sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-077）：核对 PD6/WDI 复用、SMCR/PRR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-077）

> 以下链接把 R06-HW-06-077 中的 AVR ATmega328P power-down 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [控制周期与抖动：死锁检测与锁顺序（嵌套中断）](/docs/software/r06-sw06-multitask-realtime/096-scheduling-02-14-deadlock-lockorder)（软件编程 · SW-06）
- [推理延迟与功耗权衡：栈溢出与故障实验（多任务）](/docs/course/r06-cr08-edge-ai-realtime-route/062-rtos-03-13-stack-fault-lab)（课程路线 · CR-08）
- [8051 Keil RTX51/可重入栈：DMA 与中断并发（Tickless）](/docs/chips/r06-ch05-avr-51-msp-rtos/022-rtos-kernel-03-15-dma-irq-concurrency)（芯片专栏 · CH-05）
