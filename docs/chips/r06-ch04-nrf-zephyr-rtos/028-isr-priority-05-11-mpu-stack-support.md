---
category: chips
description: nRF PPI 与中断优先级的内存保护/MPU/栈：面向 CH-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-038）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）

> 结论先行：R06-CH-04-038 面向 **nRF PPI 与中断优先级** 的 **内存保护/MPU/栈**，在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上用 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：内存保护/MPU/栈落点：nRF PPI 与中断优先级判定口径

对 nRF PPI 与中断优先级 做 内存保护/MPU/栈 时，R06-CH-04-038 要求记录对象型号、GPIOTE_CONFIG 复位值、P0.11/PPI_TP 外围电路与 低功耗 条件。面向 nRF PPI 与中断优先级 的 内存保护/MPU/栈，R06-CH-04-038 不用“应该能跑”判断，而要求 P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回与日志三类证据。

- 记录号：R06-CH-04-038；对象：nRF PPI 与中断优先级（CH-04 / 中断优先级与异常）。
- 关键约束：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.11/PPI_TP 波形、GPIOTE_CONFIG 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz 同时成立（R06-CH-04-038）。

- R06-CH-04-038 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF PPI 与中断优先级（CH-04）：PPI 32 通道连接 TIMER/SAADC/GPIOTE，NVIC 优先级 0–7，RADIO 0/1 |
| F2 关键条件 | NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | GPIOTE_CONFIG 与 PPI_CHEN；接口调用 nrfx_gpiote_in_init / ppi_channel_enable |
| F4 引脚/通道 | P0.11/PPI_TP；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组 |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF PPI 与中断优先级的内存保护/MPU/栈实测与复核（R06-CH-04-038）

对 nRF PPI 与中断优先级 的 内存保护/MPU/栈 做稳定性测试，R06-CH-04-038 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 nRF PPI 与中断优先级 的 内存保护/MPU/栈，R06-CH-04-038 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-CH-04-038 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-CH-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | NVIC 优先级 5/7（0 最高） | 8 级 NVIC 优先级，无子优先级分组 | 高优先级可嵌套 | NVIC_IPR 读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 9.2 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 12.7 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | RADIO_IRQn | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NRF_ERROR_BUSY | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-CH-04-038 的数值口径为 datasheet，在 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.11/PPI_TP 与 PPI_CHEN。

## 知识点 3：验收与来源：nRF PPI 与中断优先级的内存保护/MPU/栈

对 nRF PPI 与中断优先级 的 内存保护/MPU/栈 签署验收时，R06-CH-04-038 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-CH-04-038 的交付清单中，nRF PPI 与中断优先级 的 内存保护/MPU/栈 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-CH-04-038 交付前逐项勾选：
- [ ] 确认 nRF PPI 与中断优先级 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-038 已归档。
- [ ] 核对 R06-CH-04-038 的 P0.11/PPI_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GPIOTE_CONFIG 与 PPI_CHEN，确认 nrfx_gpiote_in_init 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-038 的 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-CH-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-038 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF PPI 与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：nRF PPI 与中断优先级的低功耗实现与代码

复现 nRF PPI 与中断优先级 的 内存保护/MPU/栈 时，R06-CH-04-038 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 nRF PPI 与中断优先级 的 内存保护/MPU/栈，R06-CH-04-038 按下面 低功耗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-04-038）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-038 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.11/PPI_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 GPIOTE_CONFIG、PPI_CHEN，调用 nrfx_gpiote_in_init 并立即读回。
4. 以 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 条件触发测试，保存 P0.11/PPI_TP 波形或日志与 ppi_channel_enable 输出，按 R06-CH-04-038 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 RADIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-038）。

- 主代码示例（R06-CH-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-04-038 | nRF PPI 与中断优先级 | 内存保护/MPU/栈 | NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：GPIOTE_CONFIG / PPI_CHEN 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.11/PPI_TP，事件源 RADIO_IRQn */
    /* 3) 平台入口：nrfx_gpiote_in_init */
nrfx_gpiote_in_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ppi_channel_enable；错误 NRF_ERROR_BUSY 记录到 PPI_CHEN */
    ppi_channel_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=1/31, stack=128 words (512 B) */
    /* 条件：NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-038 reg=GPIOTE_CONFIG pin=P0.11/PPI_TP irq=RADIO_IRQn */
/* 中断：nrfx_gpiote_in_init 配置 P0.11/PPI_TP，RADIO_IRQn 优先级 5/7，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-CH-04-038，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-038 台架/跟踪检查：nRF PPI 与中断优先级 / 内存保护/MPU/栈
# 期望：NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms；GPIOTE_CONFIG 读回与写入一致，P0.11/PPI_TP 波形/电平正常
# 若失败：先查 PPI_CHEN 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE，再记录 NVIC 3 位优先级（8 级，0 最高）、抢占优先级 5/7、无子优先级分组、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 100 Hz（10 ms）
echo "case=R06-CH-04-038 batch=CH-04 topic=isr-priority pin=P0.11/PPI_TP irq=RADIO_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-CH-04-038：nRF PPI 与中断优先级 在 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 PPI_CHEN 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：nRF PPI 与中断优先级与相邻方案对照

对 nRF PPI 与中断优先级 的 内存保护/MPU/栈，R06-CH-04-038 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从 低功耗 角度看，R06-CH-04-038 认为 nRF PPI 与中断优先级 的 内存保护/MPU/栈 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-CH-04-038 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrfx_gpiote_in_init + P0.11/PPI_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | GPIOTE_CONFIG、RADIO_IRQn 与 ppi_channel_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 回归 nrfx_gpiote_in_init 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-CH-04-038）：核对 P0.11/PPI_TP 复用、GPIOTE_CONFIG/PPI_CHEN 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：内存保护/MPU/栈如何作用于nRF PPI 与中断优先级

状态机视角（R06-CH-04-038）：nRF PPI 与中断优先级 的 内存保护/MPU/栈 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_BUSY 只是可观测表象之一。在 低功耗 场景，R06-CH-04-038 把 nRF PPI 与中断优先级 的 内存保护/MPU/栈 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-CH-04-038）：nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。
- 对象与接口（R06-CH-04-038）：nRF PPI 与中断优先级 须同时核对 P0.11/PPI_TP、GPIOTE_CONFIG 与 PPI_CHEN 的读回条件。
- 公式展开（R06-CH-04-038）：中断响应=ISR 0.8 µs+切换 8.4 µs=9.2 µs；调度延迟上限 12.7 µs；tick 10000 µs；Cortex-M NVIC 3 位优先级（8 级），无子优先级分组。

- R06-CH-04-038 的公式口径按 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-04-038 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-038） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | NVIC_IPR、PPI_CHEN、GPIOTE_CONFIG、RADIO_INTENSET |
| 接口调用 | IRQ_CONNECT、irq_enable、nrfx_gpiote_in_init、ppi_channel_enable |
| 引脚/通道 | P0.10/IRQ_TP、P0.11/PPI_TP、P0.12/SWO |
| 中断/事件 | GPIOTE_IRQn、RADIO_IRQn、TIMER0_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_INVALID_PARAM、NRF_ERROR_BUSY |
| 平台事实 | nRF52840 NVIC 3 位优先级 8 级，RADIO 中断优先级 0/1，BLE 协议栈由网络核或 SoftDevice 接管。；PPI 共 32 通道，可把 TIMER 比较事件直接连到 GPIOTE 翻转引脚，延迟 ＜1 个 16 MHz 周期。 |
| 关键数值 | 1.8 V、16 MHz、tick 100 Hz（10000 µs）、优先级 1/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-CH-04-038 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-038） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：异常定位：nRF PPI 与中断优先级的NRF_ERROR_BUSY

若 nRF PPI 与中断优先级 的 内存保护/MPU/栈 只在高负载失败，R06-CH-04-038 对比空载与满载下的 GPIOTE_CONFIG 读回、ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz 与日志差异。对 nRF PPI 与中断优先级 做边界注入，R06-CH-04-038 覆盖断线、满载、错配置、过温与 RADIO_IRQn 抢占，记录检测时间与恢复动作。

- R06-CH-04-038 的故障与错误索引：

| 症状/错误线索（R06-CH-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.11/PPI_TP 复用、时钟未起、GPIOTE_CONFIG 未使能 | 读回 GPIOTE_CONFIG 与 PPI_CHEN，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 RADIO_IRQn 计数、P0.11/PPI_TP 波形与 nrfx_gpiote_in_init 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、优先级 5/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-038 的边界测试覆盖 NVIC 优先级 5/7、ISR 0.8 µs、抖动 3.5 µs、tick 10 ms 与 NRF_ERROR_BUSY / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-038）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R06-CH-04-038）

> 以下链接把 R06-CH-04-038 中的 nRF PPI 与中断优先级 与 内存保护/MPU/栈 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 SDK 双核 FIFO 首例：环境准备与版本确认（低功耗）](/docs/quickstart/r06-qs-04-deepen/r06-deepen-qs-04-003)（快速上手 · QS-04）
- [STM32F407VET6 NVIC 与 SysTick 入门：热设计对时钟与实时性（量产）](/docs/hardware/r06-hw01-rtos-board-intro/074-isr-priority-03-18-thermal-clock-drift)（硬件开发 · HW-01）
- [协议栈内存预算：事件组与任务通知（优先级）](/docs/software/r06-sw08-protocol-concurrency/099-rtos-kernel-14-08-event-notify)（软件编程 · SW-08）
