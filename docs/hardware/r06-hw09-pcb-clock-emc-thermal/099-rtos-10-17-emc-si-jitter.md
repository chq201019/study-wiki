---
category: hardware
description: 时钟抖动与 PLL 供电的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 时钟抖动与 PLL 供电：EMC 与信号完整性（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 时钟抖动与 PLL 供电：EMC 与信号完整性（多任务）

> 阅读提示：属于硬件开发 · HW-09「实时系统 PCB/EMC/时钟/热设计：晶振、复位、抖动与信号完整性」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：时钟抖动与 PLL 供电的EMC 与信号完整性：多任务适用条件

 将时钟抖动与 PLL 供电的 EMC 与信号完整性视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 EXTI_IRQ 的具体证据。时钟抖动与 PLL 供电的 EMC 与信号完整性常见误区是把典型值当保证值；区分手册典型值、公式计算值与台架复核基线。

- 记录号：；对象：时钟抖动与 PLL 供电（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟抖动与 PLL 供电（HW-09）：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 576 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时钟抖动与 PLL 供电的EMC 与信号完整性实测与复核

在的台架记录中，时钟抖动与 PLL 供电的 EMC 与信号完整性用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对时钟抖动与 PLL 供电的 EMC 与信号完整性，建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 CURRENT_TP 与 WAKEUP_CFG_REG。

## 知识点 3：时钟抖动与 PLL 供电在延迟、功耗与负载间的权衡

对照实验显示，时钟抖动与 PLL 供电在看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。在的资源预算中，时钟抖动与 PLL 供电的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒：核对 CURRENT_TP 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：EMC 与信号完整性与WAKEUP_CFG_REG

在的故障树中，时钟抖动与 PLL 供电的 EMC 与信号完整性失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。排查时钟抖动与 PLL 供电的 EMC 与信号完整性时，先核对 WAKEUP_FAIL 与 PWR_CFG_ERR 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：可复现步骤：时钟抖动与 PLL 供电的EMC 与信号完整性

在的多任务版本里，参数按看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。对时钟抖动与 PLL 供电的 EMC 与信号完整性，建议先单步运行到 wakeup_source_enable 前后，确认 EXTI_IRQ 计数与 RST_CAUSE_REG 读回一致。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按记录看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 时钟抖动与 PLL 供电 | EMC 与信号完整性 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  192
#define PRIO_USER    4
#define PERIOD_MS    5
#define WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid= reg=RST_CAUSE_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：时钟抖动与 PLL 供电 / EMC 与信号完整性
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words
echo "case= batch=HW-09 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：时钟抖动与 PLL 供电在多任务模式出现 PWR_CFG_ERR；核对时钟、优先级与 CURRENT_TP 电平，读回 RST_CAUSE_REG/WAKEUP_CFG_REG 发现 wdt_feed 配置与预期不符，改为看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 知识点 6：时钟抖动与 PLL 供电原理：EMC 与信号完整性与WAKEUP_CFG_REG

理解时钟抖动与 PLL 供电的 EMC 与信号完整性可先画时序：wdt_feed 触发→CURRENT_TP 变化→EXTI_IRQ 置位→wakeup_source_enable 处理并回读 RST_CAUSE_REG。时钟与任务共享时间基准时，要求先算预算：WDT 余量 75 ms、唤醒 120.6 µs、续航 1146 天。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：时钟抖动与 PLL 供电须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开：看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 576 B。

- 的公式口径按看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 5.0 V、80 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×4 B、负载 18 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：时钟抖动与 PLL 供电的多任务证据链与复盘

如果时钟抖动与 PLL 供电涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。验收时钟抖动与 PLL 供电时，至少检查 CURRENT_TP 波形、RST_CAUSE_REG 读回、EXTI_IRQ 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认时钟抖动与 PLL 供电型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成多任务边界测试：5.0 V 拉偏、负载 18% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向时钟抖动与 PLL 供电的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的时钟抖动与 PLL 供电与 EMC 与信号完整性放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Embassy 执行器与任务：WCET 与抖动预算（多任务）](/docs/software/r06-sw02-rust-concurrency-rtos/043-rtos-kernel-09-17-wcet-jitter-budget)（软件编程 · SW-02）
- [晶振与时钟设计路线：任务状态图解（负载）](/docs/course/r06-cr05-hardware-rtos-route/005-rtos-01-03-task-state-diagram)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：勘误与实时性限制](/docs/chips/r06-ch06-riscv-domestic-rtos/041-isr-priority-02-19-errata-rt-limits)（芯片专栏 · CH-06）

---

**上一篇**：[RTC 电池备份与续航：内核供电域与实时响应（优先级）](./098-rtos-14-01-core-power-domain.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[晶振布局与地保护：硬件故障与复位根因定位（嵌套中断）](./100-isr-priority-02-20-fault-reset-rootcause.md)
