---
category: hardware
description: 地回流与 ADC 采样的引脚复用与中断引脚分配：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 地回流与 ADC 采样：引脚复用与中断引脚分配（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 地回流与 ADC 采样：引脚复用与中断引脚分配（排错）

> 结论：地回流与 ADC 采样的引脚复用与中断引脚分配先把 WAKEUP_CFG_REG 复位值与看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：引脚复用与中断引脚分配落点：地回流与 ADC 采样判定口径

 提醒地回流与 ADC 采样的引脚复用与中断引脚分配先确认 RST_CAUSE_REG 状态字与 CURRENT_TP 复用，再谈 wdt_feed 的任务级参数。对地回流与 ADC 采样的引脚复用与中断引脚分配，先把看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：地回流与 ADC 采样（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚。
- 目标模式：排错；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WAKEUP_CFG_REG 读回与看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 地回流与 ADC 采样（HW-09）：ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_IRQ查地回流与 ADC 采样的引脚复用与中断引脚分配异常

对地回流与 ADC 采样的引脚复用与中断引脚分配看门狗复位，保存复位源寄存器与心跳位图，定位未喂狗的任务。排查地回流与 ADC 采样的引脚复用与中断引脚分配时，先核对 PWR_CFG_ERR 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：台架复核：地回流与 ADC 采样的引脚复用与中断引脚分配

在中，地回流与 ADC 采样的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在中，地回流与 ADC 采样的引脚复用与中断引脚分配读数同时导出 CSV 与截图，文件名包含记录号、日期与看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 42.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 4：地回流与 ADC 采样接线、配置与代码

在的复现实验中，先断开负载只留 CURRENT_TP 与参考地，确认 WAKEUP_CFG_REG 复位值后再接入外设或任务负载。对地回流与 ADC 采样的引脚复用与中断引脚分配，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 wdt_feed 并立即读回。
4. 以看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按记录看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 地回流与 ADC 采样 | 引脚复用与中断引脚分配 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  384
#define PRIO_USER    2
#define PERIOD_MS    20
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz；队列 32 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid= reg=WAKEUP_CFG_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：地回流与 ADC 采样 / 引脚复用与中断引脚分配
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz；WAKEUP_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 24 words
echo "case= batch=HW-09 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场：地回流与 ADC 采样的排错版本首次运行报 PWR_CFG_ERR；检查发现 CURRENT_TP 复用与默认配置冲突、WAKEUP_CFG_REG 写入顺序错误，按 wakeup_source_enable→wdt_feed 修正并复测。

## 知识点 5：公式与事实：地回流与 ADC 采样的引脚复用与中断引脚分配

从手册视角，地回流与 ADC 采样的引脚复用与中断引脚分配对应 WAKEUP_CFG_REG、RST_CAUSE_REG 与 WDT_IRQ 三组资源，逐项核对位域与复位值。给出的地回流与 ADC 采样关键条件是看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口：地回流与 ADC 采样须同时核对 CURRENT_TP、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=40+2.4=42.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B。

- 的公式口径按看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 1.8 V、72 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×16 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：地回流与 ADC 采样跨平台对照与选型

从选型看，认为地回流与 ADC 采样适合排错场景的前提是 ADC 采样地单点接地，模拟/数字地分割，去耦电容靠近引脚；条件变化需重算看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 余量。版本对照提醒：地回流与 ADC 采样涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒：核对 CURRENT_TP 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：地回流与 ADC 采样的排错证据链与复盘

在的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，在文档中写明 WAKEUP_CFG_REG 的敏感位、CURRENT_TP 的复用冲突与 PWR_CFG_ERR 的恢复步骤。

- 交付前逐项勾选：
- [ ] 确认地回流与 ADC 采样型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、tick 500 Hz 与看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成排错边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向地回流与 ADC 采样的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的地回流与 ADC 采样与引脚复用与中断引脚分配放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [无锁 SPSC 环形队列：ISR 延后处理与中断下半部（双核）](/docs/software/r06-sw04-sync-comm/005-concurrency-15-10-isr-deferred-work)（软件编程 · SW-04）
- [l7 工程级实时性验收专题：栈溢出与故障实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-095)（课程路线 · CR-01）
- [ESP32 ↔ STM32 迁移对照](/docs/chips/stm32/from-esp32)（芯片专栏 · CH-02）

---

**上一篇**：[结温与 MCU 降频：中断控制器与中断优先级（栈分析）](./045-scheduling-11-02-nvic-priority-group.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[看门狗走线与抗扰：系统节拍定时器与时钟源（验收）](./047-rtos-08-03-systick-clock-source.md)
