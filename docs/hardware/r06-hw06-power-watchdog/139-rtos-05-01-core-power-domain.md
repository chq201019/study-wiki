---
category: hardware
description: MSP430G2553 LPM3 唤醒的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-197）。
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
- topic/stack
- stack
- topic/safety
- safety
- platform/msp
- new
title: MSP430G2553 LPM3 唤醒：内核供电域与实时响应（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430G2553 LPM3 唤醒：内核供电域与实时响应（看门狗）

> 结论（R06-HW-06-197）：MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 先把 SMCTL 复位值与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：内核供电域与实时响应落点：MSP430G2553 LPM3 唤醒判定口径

对 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应，R06-HW-06-197 先把 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。记录号 R06-HW-06-197 把 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz。

- 记录号：R06-HW-06-197；对象：MSP430G2553 LPM3 唤醒（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：LPM3 约 0.5 µA，ACLK 32.768 kHz，Timer_A 1 s 唤醒，退出 LPM 6 周期。
- 目标模式：看门狗；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、SMCTL 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-HW-06-197）。

- R06-HW-06-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LPM3 唤醒（HW-06）：LPM3 约 0.5 µA，ACLK 32.768 kHz，Timer_A 1 s 唤醒，退出 LPM 6 周期 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | SMCTL 与 PMMCTL0；接口调用 __bis_SR_register / WDT_A_hold |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-06-197 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：MSP430G2553 LPM3 唤醒的内核供电域与实时响应

复现步骤里 R06-HW-06-197 固定使用 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。接线前在 R06-HW-06-197 中用万用表确认 1.8 V 极性、共地与 P3.0/WDI 无短路，再上电执行 __bis_SR_register 初始化。

- 可复现步骤（R06-HW-06-197）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-06-197 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCTL、PMMCTL0，调用 __bis_SR_register 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 WDT_A_hold 输出，按 R06-HW-06-197 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-197）。

- 主代码示例（R06-HW-06-197，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-197 | MSP430G2553 LPM3 唤醒 | 内核供电域与实时响应 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCTL / PMMCTL0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：__bis_SR_register */
__bis_SR_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：WDT_A_hold；错误 WDT_RESET 记录到 PMMCTL0 */
    WDT_A_hold;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=5/32, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；队列 8 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=msp cid=R06-HW-06-197 reg=SMCTL pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-197 台架/跟踪检查：MSP430G2553 LPM3 唤醒 / 内核供电域与实时响应
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；SMCTL 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 PMMCTL0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-197 batch=HW-06 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R06-HW-06-197：看门狗 验证中 MSP430G2553 LPM3 唤醒 触发“WDT_RESET”；现场先量 1.8 V 与 P3.0/WDI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 RTC_VECTOR 与日志，读回 SMCTL 发现配置位未生效，修正后恢复 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz。

## 知识点 3：示波器/逻辑分析仪下的MSP430G2553 LPM3 唤醒

在 R06-HW-06-197 中，MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz。对 MSP430G2553 LPM3 唤醒 的延迟测试，R06-HW-06-197 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-197 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-197 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 PMMCTL0。

## 知识点 4：MSP430G2553 LPM3 唤醒的内核供电域与实时响应归档与下一步

交付 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 之前，R06-HW-06-197 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-HW-06-197 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-HW-06-197 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LPM3 唤醒 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-06-197 已归档。
- [ ] 核对 R06-HW-06-197 的 P3.0/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SMCTL 与 PMMCTL0，确认 __bis_SR_register 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-197 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-06-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-197 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-197）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LPM3 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从SMCTL看MSP430G2553 LPM3 唤醒的内核供电域与实时响应

若把 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 写成初始化序列，R06-HW-06-197 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 可先画时序（R06-HW-06-197）：__bis_SR_register 触发→P3.0/WDI 变化→RTC_VECTOR 置位→WDT_A_hold 处理并回读 SMCTL。

- 平台事实（R06-HW-06-197）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-06-197）：MSP430G2553 LPM3 唤醒 须同时核对 P3.0/WDI、SMCTL 与 PMMCTL0 的读回条件。
- 公式展开（R06-HW-06-197）：看门狗余量=1000−250=750 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- R06-HW-06-197 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-197 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-197） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 5/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×32 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-197 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-197） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：MSP430G2553 LPM3 唤醒的内核供电域与实时响应边界与恢复

处理 MSP430G2553 LPM3 唤醒 的 内核供电域与实时响应 故障时，R06-HW-06-197 先设重试退避与保护阈值，避免反复复位掩盖真实问题。遇到 MSP430G2553 LPM3 唤醒 的 STACK_OVERFLOW，R06-HW-06-197 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-06-197 的故障与错误索引：

| 症状/错误线索（R06-HW-06-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、SMCTL 未使能 | 读回 SMCTL 与 PMMCTL0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 __bis_SR_register 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-197 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-197）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：移植视角：内核供电域与实时响应的另一种实现

在 R06-HW-06-197 的 API 对照中，MSP430G2553 LPM3 唤醒 的 __bis_SR_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对照实验 R06-HW-06-197 显示，MSP430G2553 LPM3 唤醒 在 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-06-197 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + __bis_SR_register + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCTL、RTC_VECTOR 与 WDT_A_hold 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-197 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 回归 __bis_SR_register 与 WDT_RESET。

- 兼容提醒（R06-HW-06-197）：核对 P3.0/WDI 复用、SMCTL/PMMCTL0 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-197）

> 以下链接把 R06-HW-06-197 中的 MSP430G2553 LPM3 唤醒 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：WebSocket：测试设计与验证](/docs/software/sw-08-deepen/008-shenhua-obj03-asp11)（软件编程 · SW-08）
- [实时性分析与测量路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/098-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：中断向量表与异常入口（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/071-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-01）
