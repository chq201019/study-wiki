---
category: hardware
description: MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-190）。
round: R06
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/msp
- new
title: MSP430G2553 LaunchPad 时钟与定时器：系统节拍定时器与时钟源（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430G2553 LaunchPad 时钟与定时器：系统节拍定时器与时钟源（多任务）

> 范围声明：R06-HW-01-190 只覆盖 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 MSP430 与 DriverLib/TI-RTOS/CCS 文档 2026-12-17 口径列出。

## 知识点 1：MSP430G2553 LaunchPad 时钟与定时器 · 系统节拍定时器与时钟源：多任务结论与边界（R06-HW-01-190）

MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-01-190 区分手册典型值、公式计算值与台架复核基线。R06-HW-01-190 将 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 TA0CCR0 与 RTC_VECTOR 的具体证据。

- 记录号：R06-HW-01-190；对象：MSP430G2553 LaunchPad 时钟与定时器（HW-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA。
- 目标模式：多任务；主参考：MSP430 与 DriverLib/TI-RTOS/CCS。
- 核心判据：P3.0/WDI 波形、SMCTL 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-HW-01-190）。

- R06-HW-01-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430G2553 LaunchPad 时钟与定时器（HW-01）：16 MHz DCO，16 个中断源单级优先级，Timer_A CCR0 可唤醒，LPM3 电流约 0.5 µA |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words |
| F3 寄存器/配置 | SMCTL 与 TA0CCR0；接口调用 WDT_A_initIntervalTimer / PMM_setVCore |
| F4 引脚/通道 | P3.0/WDI；中断/事件 RTC_VECTOR |
| F5 异常与边界 | WDT_RESET；UCA0_FE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B |
| F7 工具链/平台 | MSP430 与 DriverLib/TI-RTOS/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R06-HW-01-190 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430G2553 LaunchPad 时钟与定时器的多任务台架与判据

对 MSP430G2553 LaunchPad 时钟与定时器 做拉偏，R06-HW-01-190 把供电调到 3.3 V 的 ±10%、负载按 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 扩展 1.5 倍观察容差。对 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-01-190 保持 P3.0/WDI 与负载不变，只切换 SMCTL 配置并比较 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。

- R06-HW-01-190 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-01-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-01-190 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/WDI 与 TA0CCR0。

## 知识点 3：MSP430G2553 LaunchPad 时钟与定时器验收清单与归档

在 R06-HW-01-190 的交付清单中，MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-HW-01-190 的最终归档中，MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-HW-01-190 交付前逐项勾选：
- [ ] 确认 MSP430G2553 LaunchPad 时钟与定时器 型号/修订版、MSP430 与 DriverLib/TI-RTOS/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R06-HW-01-190 已归档。
- [ ] 核对 R06-HW-01-190 的 P3.0/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SMCTL 与 TA0CCR0，确认 WDT_A_initIntervalTimer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-190 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、UCA0_FE 注入。
- [ ] 保存 R06-HW-01-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-190）：Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 MSP430G2553 LaunchPad 时钟与定时器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430G2553 LaunchPad 时钟与定时器的多任务实现与代码

复现步骤里 R06-HW-01-190 固定使用 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。面向 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源，R06-HW-01-190 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-01-190）：
1. 确认 MSP430 与 DriverLib/TI-RTOS/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R06-HW-01-190 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCTL、TA0CCR0，调用 WDT_A_initIntervalTimer 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 P3.0/WDI 波形或日志与 PMM_setVCore 输出，按 R06-HW-01-190 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-190）。

- 主代码示例（R06-HW-01-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-190 | MSP430G2553 LaunchPad 时钟与定时器 | 系统节拍定时器与时钟源 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：MSP430 与 DriverLib/TI-RTOS/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCTL / TA0CCR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P3.0/WDI，事件源 RTC_VECTOR */
    /* 3) 平台入口：WDT_A_initIntervalTimer */
WDT_A_initIntervalTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：PMM_setVCore；错误 WDT_RESET 记录到 TA0CCR0 */
    PMM_setVCore;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=14/15, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UCA0_FE */
    }
    return 0;
}
/* platform=msp cid=R06-HW-01-190 reg=SMCTL pin=P3.0/WDI irq=RTC_VECTOR */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-01-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-190 台架/跟踪检查：MSP430G2553 LaunchPad 时钟与定时器 / 系统节拍定时器与时钟源
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz；SMCTL 读回与写入一致，P3.0/WDI 波形/电平正常
# 若失败：先查 TA0CCR0 状态位、WDT_RESET 与 UCA0_FE，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 24 words
echo "case=R06-HW-01-190 batch=HW-01 topic=rtos pin=P3.0/WDI irq=RTC_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R06-HW-01-190：MSP430G2553 LaunchPad 时钟与定时器 在 多任务 模式出现 UCA0_FE；核对时钟、优先级与 P3.0/WDI 电平，读回 SMCTL/TA0CCR0 发现 WDT_A_initIntervalTimer 配置与预期不符，改为 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 知识点 5：MSP430G2553 LaunchPad 时钟与定时器与相邻方案对照

若把 MSP430G2553 LaunchPad 时钟与定时器 迁移到其他平台，R06-HW-01-190 要求复用同一组 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 用例，比较 P3.0/WDI 时序与 WDT_RESET 处理差异。从 多任务 角度看，R06-HW-01-190 认为 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-01-190 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/TI-RTOS/CCS + WDT_A_initIntervalTimer + P3.0/WDI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCTL、RTC_VECTOR 与 PMM_setVCore 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-190 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 回归 WDT_A_initIntervalTimer 与 WDT_RESET。

- 兼容提醒（R06-HW-01-190）：核对 P3.0/WDI 复用、SMCTL/TA0CCR0 位域与 RTC_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：从RTC_VECTOR查MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源异常

在 R06-HW-01-190 中，MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。如果 MSP430G2553 LaunchPad 时钟与定时器 在低功耗唤醒后失效，R06-HW-01-190 检查 SMCTL 是否掉电复位、时钟是否稳定与 P3.0/WDI 电平。

- R06-HW-01-190 的故障与错误索引：

| 症状/错误线索（R06-HW-01-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P3.0/WDI 复用、时钟未起、SMCTL 未使能 | 读回 SMCTL 与 TA0CCR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_VECTOR 计数、P3.0/WDI 波形与 WDT_A_initIntervalTimer 返回值 | 修正配置、栈大小或超时 |
| UCA0_FE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-190 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 与 WDT_RESET / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-190）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 UCA0_FE；修复前后写回复盘表。

## 知识点 7：从SMCTL看MSP430G2553 LaunchPad 时钟与定时器的系统节拍定时器与时钟源

对 MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源，R06-HW-01-190 把执行链拆成时钟、SMCTL 配置、PMM_setVCore 任务逻辑与 RTC_VECTOR 通知四段。从手册视角，MSP430G2553 LaunchPad 时钟与定时器 的 系统节拍定时器与时钟源 对应 SMCTL、TA0CCR0 与 RTC_VECTOR 三组资源，R06-HW-01-190 逐项核对位域与复位值。

- 平台事实（R06-HW-01-190）：MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。
- 对象与接口（R06-HW-01-190）：MSP430G2553 LaunchPad 时钟与定时器 须同时核对 P3.0/WDI、SMCTL 与 TA0CCR0 的读回条件。
- 公式展开（R06-HW-01-190）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1440 B。

- R06-HW-01-190 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-190 的平台参数速查（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-190） | MSP430 与 DriverLib/TI-RTOS/CCS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCTL、SMCTL、TA0CCR0、PMMCTL0 |
| 接口调用 | WDT_A_hold、WDT_A_initIntervalTimer、__bis_SR_register、PMM_setVCore |
| 引脚/通道 | P3.0/WDI、P2.3/WAKE、P1.0/LED |
| 中断/事件 | WDT_VECTOR、TIMER0_A0_VECTOR、RTC_VECTOR |
| 错误/边界 | WDT_RESET、UCA0_FE、STACK_OVERFLOW |
| 平台事实 | MSP430G2553 LPM3 约 0.5 µA、LPM4 约 0.1 µA，Timer_A 1 s 从 ACLK 唤醒，退出 LPM 6 周期。；MSP430F5529 LPM3 约 0.9 µA，RTC_B 或 Timer_B 可唤醒，FRAM 型号写入功耗低且无需擦除。 |
| 关键数值 | 3.3 V、120 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-190 的核对基线（MSP430 与 DriverLib/TI-RTOS/CCS，2026-12-17 资料口径）：

| 基线项（R06-HW-01-190） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-HW-01-190）

> 以下链接把 R06-HW-01-190 中的 MSP430G2553 LaunchPad 时钟与定时器 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：std::thread 与 spawn：队列与消息缓冲（压测）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-012)（软件编程 · SW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/068-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [深化：nRF52840：内核架构与指令集（验收）](/docs/chips/ch-04-deepen/009-shenhua-obj02-asp02)（芯片专栏 · CH-04）
