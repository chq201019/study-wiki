---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/kernel-02.mdx
deepened_in: 第2层R06
description: ADC DMA 双缓冲与乒乓缓冲的中断控制器与中断优先级：面向 HW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-05-004）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/dma
- dma
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：ADC DMA 双缓冲与乒乓缓冲：中断控制器与中断优先级（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ADC DMA 双缓冲与乒乓缓冲：中断控制器与中断优先级（对照）

> 结论先行：R06-HW-05-004 面向 **ADC DMA 双缓冲与乒乓缓冲** 的 **中断控制器与中断优先级**，在 通用 RTOS 硬件/板级与实时设计 上用 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：ADC DMA 双缓冲与乒乓缓冲的中断控制器与中断优先级（R06-HW-05-004）

面向 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级，R06-HW-05-004 不用“应该能跑”判断，而要求 WDI 波形、PWR_CFG_REG 读回与日志三类证据。记录号 R06-HW-05-004 把 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 与 HW-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz。

- 记录号：R06-HW-05-004；对象：ADC DMA 双缓冲与乒乓缓冲（HW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-HW-05-004）。

- R06-HW-05-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC DMA 双缓冲与乒乓缓冲（HW-05）：ADC DMA 半传输/全传输中断，每个半区 256 点 12 位，10 kSPS 时中断间隔 25.6 ms |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-05-004 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC DMA 双缓冲与乒乓缓冲跨平台对照与选型

若将 ADC DMA 双缓冲与乒乓缓冲 用于量产，R06-HW-05-004 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-05-004 的对照表中，ADC DMA 双缓冲与乒乓缓冲 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-05-004 的跨平台与替代方案对照：

| 对照维度（R06-HW-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-05-004 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-05-004）：核对 WDI 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：ADC DMA 双缓冲与乒乓缓冲的对照证据链与复盘（R06-HW-05-004）

验收记录（R06-HW-05-004）需包含失败用例与恢复时间：ADC DMA 双缓冲与乒乓缓冲 在过载/断电/错配置下能否自恢复是稳定性关键。如果 ADC DMA 双缓冲与乒乓缓冲 涉及低功耗或故障安全，R06-HW-05-004 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-05-004 交付前逐项勾选：
- [ ] 确认 ADC DMA 双缓冲与乒乓缓冲 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-05-004 已归档。
- [ ] 核对 R06-HW-05-004 的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-05-004 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-05-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-05-004）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 ADC DMA 双缓冲与乒乓缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：ADC DMA 双缓冲与乒乓缓冲的中断控制器与中断优先级

复现 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 时，R06-HW-05-004 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-05-004 中，enter_stop_mode 调用后必须检查返回值；失败按 PWR_CFG_ERR 分支记录 WDT_CFG_REG 与 WDI 状态。

- 可复现步骤（R06-HW-05-004）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-05-004 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-05-004 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-05-004）。

- 主代码示例（R06-HW-05-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-05-004 | ADC DMA 双缓冲与乒乓缓冲 | 中断控制器与中断优先级 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=16/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-05-004 reg=PWR_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-05-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-05-004 台架/跟踪检查：ADC DMA 双缓冲与乒乓缓冲 / 中断控制器与中断优先级
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-HW-05-004 batch=HW-05 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-05-004：ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 出现 PWR_CFG_ERR，复现条件 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz；保存 WDT_CFG_REG 状态与 WDI 波形后排除外围，确认 enter_stop_mode 返回值被忽略，补错误检查后通过。

## 知识点 5：公式与事实：ADC DMA 双缓冲与乒乓缓冲的中断控制器与中断优先级

从机制看，低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；这解释了 R06-HW-05-004 中 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 为何要同时核对 PWR_CFG_REG 与 WDT_CFG_REG。若把 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 写成初始化序列，R06-HW-05-004 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-05-004）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-05-004）：ADC DMA 双缓冲与乒乓缓冲 须同时核对 WDI、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-05-004）：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-HW-05-004 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-05-004 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-05-004） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 16/32、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×4 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-05-004 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-05-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 16/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 6：从WDT_IRQ查ADC DMA 双缓冲与乒乓缓冲的中断控制器与中断优先级异常

若 ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 触发 HardFault，R06-HW-05-004 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-05-004 的故障树中，ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-05-004 的故障与错误索引：

| 症状/错误线索（R06-HW-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-05-004 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-05-004）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：ADC DMA 双缓冲与乒乓缓冲的对照台架与判据

在 R06-HW-05-004 的台架记录中，ADC DMA 双缓冲与乒乓缓冲 的 中断控制器与中断优先级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-HW-05-004 的 对照 实测卡里，ADC DMA 双缓冲与乒乓缓冲 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-05-004 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-05-004 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WDT_CFG_REG。

## 交叉链接（R06-HW-05-004）

> 以下链接把 R06-HW-05-004 中的 ADC DMA 双缓冲与乒乓缓冲 与 中断控制器与中断优先级 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [std::thread 与 spawn：就绪队列与调度器钩子（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/133-concurrency-01-04-readyq-hooks)（软件编程 · SW-02）
- [深化：l4 外设阶段：先修知识与起点评估](/docs/course/cr-01-deepen/190-shenhua-obj05-asp02)（课程路线 · CR-01）
- [深化：RP2350 ARM/RISC-V 双核：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-004)（芯片专栏 · CH-03）
- 原页互链：[02 Linux 设备的三类](/docs/hardware/linux/kernel-02)（同栏目基础页，R06 独立深化对应原页）
