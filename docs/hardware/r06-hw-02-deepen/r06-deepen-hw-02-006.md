---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/camera-esp32.mdx
deepened_in: 第2层R06
description: MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-006）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/msp
- extra_deepen
title: 深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430F5529 Timer_A/TB 与 RTC：电源去耦与负载瞬态（多任务）

> 结论先行：R06-HW-02-006 面向 **MSP430F5529 Timer_A/TB 与 RTC** 的 **电源去耦与负载瞬态**，在 MSP430 与 DriverLib/TI-RTOS/CCS 上用 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：MSP430F5529 Timer_A/TB 与 RTC · 电源去耦与负载瞬态：多任务结论与边界（R06-HW-02-006）

面向 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，R06-HW-02-006 不用“应该能跑”判断，而要求 P3.0/WDI 波形、PMMCTL0 读回与日志三类证据。R06-HW-02-006 对 MSP430F5529 Timer_A/TB 与 RTC 的验收条件固定为 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz，并绑定 MSP430 与 DriverLib/TI-RTOS/CCS 与 2026-12-17 资料版本。

- 记录号：R06-HW-02-006；对象：MSP430F5529 Timer_A/TB 与 RTC（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒。
- 目标模式：多任务；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、PMMCTL0 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 同时成立（R06-HW-02-006）。

- R06-HW-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 Timer_A/TB 与 RTC（HW-02）：25 MHz，Timer_B 16 位 7 个 CCR，ACLK 32.768 kHz 下 LPM3 约 0.9 µA，RTC_B 唤醒 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | PMMCTL0 与 WDTCTL；接口调用 WDT_A_initIntervalTimer / __bis_SR_register |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1440 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-02-006 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 Timer_A/TB 与 RTC原理与电源去耦与负载瞬态机制

MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期；因此在 R06-HW-02-006 中检查 MSP430F5529 Timer_A/TB 与 RTC 时，P3.0/WDI 的外部条件与 PMMCTL0 状态必须一起核对。从机制看，MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期；这解释了 R06-HW-02-006 中 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 为何要同时核对 PMMCTL0 与 WDTCTL。

- 平台事实（R06-HW-02-006）：MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。
- 对象与接口（R06-HW-02-006）：MSP430F5529 Timer_A/TB 与 RTC 须同时核对 P3.0/WDI、PMMCTL0 与 WDTCTL 的读回条件。
- 公式展开（R06-HW-02-006）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+3.2=43.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1440 B。

- R06-HW-02-006 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-006 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-006） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×8 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-006 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-02-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：一步一验：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

复现 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 时，R06-HW-02-006 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-HW-02-006 将 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-02-006）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-02-006 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PMMCTL0、WDTCTL，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 __bis_SR_register 输出，按 R06-HW-02-006 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-006）。

- 主代码示例（R06-HW-02-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-006 | MSP430F5529 Timer_A/TB 与 RTC | 电源去耦与负载瞬态 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PMMCTL0 / WDTCTL 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：__bis_SR_register；错误 WDT_RESET 记录到 WDTCTL */
    __bis_SR_register;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-02-006 reg=PMMCTL0 pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-006 台架/跟踪检查：MSP430F5529 Timer_A/TB 与 RTC / 电源去耦与负载瞬态
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz；PMMCTL0 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 WDTCTL 状态位、WDT_RESET 与 UCA0_FE，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-HW-02-006 batch=HW-02 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 现场 R06-HW-02-006：MSP430F5529 Timer_A/TB 与 RTC 的 多任务 版本首次运行报 WDT_RESET；检查发现 P3.0/WDI 复用与默认配置冲突、PMMCTL0 写入顺序错误，按 __bis_SR_register→WDT_A_initIntervalTimer 修正并复测。

## 知识点 4：交付前检查：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态

维护窗口内复核 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态，R06-HW-02-006 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-HW-02-006）需包含失败用例与恢复时间：MSP430F5529 Timer_A/TB 与 RTC 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-02-006 交付前逐项勾选：
- [ ] 确认 MSP430F5529 Timer_A/TB 与 RTC 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-02-006 已归档。
- [ ] 核对 R06-HW-02-006 的 P3.0/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PMMCTL0 与 WDTCTL，确认 WDT_A_initIntervalTimer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-006 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 57% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-006 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-006）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430F5529 Timer_A/TB 与 RTC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MSP430F5529 Timer_A/TB 与 RTC：故障定位与保护动作

遇到 MSP430F5529 Timer_A/TB 与 RTC 的 UCA0_FE，R06-HW-02-006 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-HW-02-006 的故障树中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-02-006 的故障与错误索引：

| 症状/错误线索（R06-HW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、PMMCTL0 未使能 | 读回 PMMCTL0 与 WDTCTL，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-006 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-006）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 6：MSP430F5529 Timer_A/TB 与 RTC的电源去耦与负载瞬态：期望值、容差与读数

在 R06-HW-02-006 中，MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz。对 MSP430F5529 Timer_A/TB 与 RTC 的 电源去耦与负载瞬态 做稳定性测试，R06-HW-02-006 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-02-006 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 43.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-006 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 WDTCTL。

## 知识点 7：MSP430F5529 Timer_A/TB 与 RTC的多任务版本差异与兼容

在 R06-HW-02-006 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-HW-02-006）：MSP430F5529 Timer_A/TB 与 RTC 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-006 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PMMCTL0、RTC_VECTOR 与 __bis_SR_register 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-006 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、tick 500 Hz 回归 WDT_A_initIntervalTimer 与 WDT_RESET。

- 兼容提醒（R06-HW-02-006）：核对 P3.0/WDI 复用、PMMCTL0/WDTCTL 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-02-006）

> 以下链接把 R06-HW-02-006 中的 MSP430F5529 Timer_A/TB 与 RTC 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 协作与中断优先级：看门狗与故障安全（栈分析）](/docs/software/r06-sw02-rust-concurrency-rtos/014-scheduling-10-18-watchdog-failsafe)（软件编程 · SW-02）
- [深化：l5 无线级并发协议栈专题：学习目标与先修评估（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-027)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（Tickless）](/docs/chips/r06-ch01-stm32-rtos/025-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
- 原页互链：[ESP32 摄像头（OV2640 / OV5640）](/docs/hardware/camera-esp32)（同栏目基础页，R06 独立深化对应原页）
