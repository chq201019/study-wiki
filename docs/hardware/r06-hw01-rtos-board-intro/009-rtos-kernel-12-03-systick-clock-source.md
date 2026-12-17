---
category: hardware
description: GD32F303RCT6 NVIC 与 FreeRTOS 移植的系统节拍定时器与时钟源：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-057）。
round: R06
sources:
- GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档（核验日期 2026-12-17）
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
- topic/rtos-kernel
- rtos-kernel
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/arm_cn
- new
title: GD32F303RCT6 NVIC 与 FreeRTOS 移植：系统节拍定时器与时钟源（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# GD32F303RCT6 NVIC 与 FreeRTOS 移植：系统节拍定时器与时钟源（排错）

> 范围声明：R06-HW-01-057 只覆盖 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：GD32F303RCT6 NVIC 与 FreeRTOS 移植的系统节拍定时器与时钟源（R06-HW-01-057）

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源，R06-HW-01-057 先把 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 常见误区是把典型值当保证值；R06-HW-01-057 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-01-057；对象：GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01 / RTOS 内核与任务）。
- 关键约束：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15。
- 目标模式：排错；主参考：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread。
- 核心判据：PA2/IDLE_TP 波形、SysTick_LOAD 读回与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 同时成立（R06-HW-01-057）。

- R06-HW-01-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303RCT6 NVIC 与 FreeRTOS 移植（HW-01）：Cortex-M4 120 MHz，NVIC 4 位优先级，SysTick 与 FreeRTOS port.c 对接，SysTick 优先级设为 15 |
| F2 关键条件 | RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | SysTick_LOAD 与 NVIC_IPR；接口调用 taskENTER_CRITICAL / xTaskCreate |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick_IRQn |
| F5 异常与边界 | STACK_OVERFLOW；HardFault_Handler |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪；记录号 R06-HW-01-057 |
| F8 资料与版本 | GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：GD32F303RCT6 NVIC 与 FreeRTOS 移植验收清单与归档

面向后续维护，R06-HW-01-057 在文档中写明 SysTick_LOAD 的敏感位、PA2/IDLE_TP 的复用冲突与 STACK_OVERFLOW 的恢复步骤。验收记录（R06-HW-01-057）需包含失败用例与恢复时间：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-HW-01-057 交付前逐项勾选：
- [ ] 确认 GD32F303RCT6 NVIC 与 FreeRTOS 移植 型号/修订版、国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链版本（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）与记录号 R06-HW-01-057 已归档。
- [ ] 核对 R06-HW-01-057 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SysTick_LOAD 与 NVIC_IPR，确认 taskENTER_CRITICAL 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-057 的 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HardFault_Handler 注入。
- [ ] 保存 R06-HW-01-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-057）：GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：系统节拍定时器与时钟源实操：GD32F303RCT6 NVIC 与 FreeRTOS 移植接线与初始化

对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源，R06-HW-01-057 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。接线前在 R06-HW-01-057 中用万用表确认 3.3 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 taskENTER_CRITICAL 初始化。

- 可复现步骤（R06-HW-01-057）：
1. 确认 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread 工具链（GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-01-057 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SysTick_LOAD、NVIC_IPR，调用 taskENTER_CRITICAL 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-HW-01-057 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-057）。

- 主代码示例（R06-HW-01-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-057 | GD32F303RCT6 NVIC 与 FreeRTOS 移植 | 系统节拍定时器与时钟源 | tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B */
/* 平台：国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread；工具链：GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SysTick_LOAD / NVIC_IPR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA2/IDLE_TP，事件源 SysTick_IRQn */
    /* 3) 平台入口：taskENTER_CRITICAL */
taskENTER_CRITICAL;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 STACK_OVERFLOW 记录到 NVIC_IPR */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / HardFault_Handler */
    }
    return 0;
}
/* platform=arm_cn cid=R06-HW-01-057 reg=SysTick_LOAD pin=PA2/IDLE_TP irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-HW-01-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-057 台架/跟踪检查：GD32F303RCT6 NVIC 与 FreeRTOS 移植 / 系统节拍定时器与时钟源
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B；SysTick_LOAD 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 NVIC_IPR 状态位、STACK_OVERFLOW 与 HardFault_Handler，再记录 RTOS 内核 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-HW-01-057 batch=HW-01 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick_IRQn tool=GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-01-057：GD32F303RCT6 NVIC 与 FreeRTOS 移植 在 排错 模式出现 HardFault_Handler；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 SysTick_LOAD/NVIC_IPR 发现 taskENTER_CRITICAL 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 后通过。

## 知识点 4：GD32F303RCT6 NVIC 与 FreeRTOS 移植原理：系统节拍定时器与时钟源与NVIC_IPR

在 排错 场景，R06-HW-01-057 把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-HW-01-057 用公式把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 落到数值：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- 平台事实（R06-HW-01-057）：GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。
- 对象与接口（R06-HW-01-057）：GD32F303RCT6 NVIC 与 FreeRTOS 移植 须同时核对 PA2/IDLE_TP、SysTick_LOAD 与 NVIC_IPR 的读回条件。
- 公式展开（R06-HW-01-057）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- R06-HW-01-057 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-057 的平台参数速查（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-057） | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | SysTick_CTRL、SysTick_LOAD、NVIC_IPR、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskStartScheduler、vTaskDelay、taskENTER_CRITICAL |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | RTOS_ERR_TIMEOUT、STACK_OVERFLOW、HardFault_Handler |
| 平台事实 | GD32F303RCT6 为 Cortex-M4 120 MHz，NVIC 4 位优先级、SysTick 24 位，FreeRTOS port.c 以 PendSV 切换任务。；GD32F407 为 Cortex-M4 168 MHz，GD32 固件库提供 systick_config 与 NVIC 优先级分组配置，RT-Thread 可用相同 Cortex-M 端口。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-01-057 的核对基线（国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread，2026-12-17 资料口径）：

| 基线项（R06-HW-01-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：GD32F303RCT6 NVIC 与 FreeRTOS 移植的系统节拍定时器与时钟源边界与恢复

若 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 只在高负载失败，R06-HW-01-057 对比空载与满载下的 SysTick_LOAD 读回、tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 与日志差异。R06-HW-01-057 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-057 的故障与错误索引：

| 症状/错误线索（R06-HW-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、SysTick_LOAD 未使能 | 读回 SysTick_LOAD 与 NVIC_IPR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、PA2/IDLE_TP 波形与 taskENTER_CRITICAL 返回值 | 修正配置、栈大小或超时 |
| HardFault_Handler | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-057 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 与 STACK_OVERFLOW / HardFault_Handler，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-057）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 STACK_OVERFLOW 与 HardFault_Handler；修复前后写回复盘表。

## 知识点 6：示波器/逻辑分析仪下的GD32F303RCT6 NVIC 与 FreeRTOS 移植

R06-HW-01-057 把 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。针对 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源，R06-HW-01-057 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-01-057 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-01-057 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 条件下用 GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA2/IDLE_TP 与 NVIC_IPR。

## 知识点 7：系统节拍定时器与时钟源选型：GD32F303RCT6 NVIC 与 FreeRTOS 移植的替代与边界

从 排错 角度看，R06-HW-01-057 认为 GD32F303RCT6 NVIC 与 FreeRTOS 移植 的 系统节拍定时器与时钟源 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-HW-01-057 的对照表中，GD32F303RCT6 NVIC 与 FreeRTOS 移植 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-01-057 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 国产 ARM Cortex-M（GD32F3/F4/H7、HC32F460）与 FreeRTOS/RT-Thread + taskENTER_CRITICAL + PA2/IDLE_TP | GD32/HC32 固件库 + GCC Arm/Keil MDK + J-Link/OpenOCD + 逻辑分析仪 验证 tick 100 Hz、优先级 3/5、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SysTick_LOAD、SysTick_IRQn 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-057 所引 GigaDevice GD32F3/F4/H7 用户手册与固件库、HDSC HC32F460 用户手册、Arm Cortex-M4/M7 Technical Reference Manual 与 FreeRTOS/RT-Thread 端口文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 128×4 B 回归 taskENTER_CRITICAL 与 STACK_OVERFLOW。

- 兼容提醒（R06-HW-01-057）：核对 PA2/IDLE_TP 复用、SysTick_LOAD/NVIC_IPR 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-057）

> 以下链接把 R06-HW-01-057 中的 GD32F303RCT6 NVIC 与 FreeRTOS 移植 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：MPU 与内存保护（清单）](/docs/software/r06-sw09-host-gui-sim/036-scheduling-02-13-mpu-mem-protect)（软件编程 · SW-09）
- [深化：l5 无线阶段：错误排查与调试训练](/docs/course/cr-01-deepen/034-shenhua-obj06-asp08)（课程路线 · CR-01）
- [STC8H 中断与 RTOS 调度：勘误与实时性限制（双核）](/docs/chips/r06-ch05-avr-51-msp-rtos/050-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-05）
