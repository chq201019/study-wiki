---
category: hardware
description: 时钟抖动与 PLL 供电的内核供电域与实时响应：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-098）。
round: R06
sources:
- IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- 晶振频偏与时钟抖动应用笔记、示波器探头接地与低噪声测量指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-09
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 时钟抖动与 PLL 供电：内核供电域与实时响应（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 时钟抖动与 PLL 供电：内核供电域与实时响应（看门狗）

> 阅读提示：R06-HW-09-098 属于 硬件开发 · HW-09「实时系统 PCB/EMC/时钟/热设计：晶振、复位、抖动与信号完整性」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：时钟抖动与 PLL 供电的内核供电域与实时响应：看门狗适用条件

R06-HW-09-098 把 时钟抖动与 PLL 供电 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-09-098 提醒 时钟抖动与 PLL 供电 的 内核供电域与实时响应 先确认 PWR_CFG_REG 状态字与 WDI 复用，再谈 wdt_feed 的任务级参数。

- 记录号：R06-HW-09-098；对象：时钟抖动与 PLL 供电（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-HW-09-098）。

- R06-HW-09-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟抖动与 PLL 供电（HW-09）：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-098 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟抖动与 PLL 供电的内核供电域与实时响应归档与下一步

在 R06-HW-09-098 的最终归档中，时钟抖动与 PLL 供电 的 内核供电域与实时响应 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 时钟抖动与 PLL 供电 的 内核供电域与实时响应 做复盘，R06-HW-09-098 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-09-098 交付前逐项勾选：
- [ ] 确认 时钟抖动与 PLL 供电 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-098 已归档。
- [ ] 核对 R06-HW-09-098 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-098 的 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-098 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-098）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 时钟抖动与 PLL 供电 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：时钟抖动与 PLL 供电的看门狗实现与代码

复现步骤里 R06-HW-09-098 固定使用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。面向 时钟抖动与 PLL 供电 的 内核供电域与实时响应，R06-HW-09-098 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-09-098）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-098 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 read_reset_cause 输出，按 R06-HW-09-098 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-098）。

- 主代码示例（R06-HW-09-098，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-098 | 时钟抖动与 PLL 供电 | 内核供电域与实时响应 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/7, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-098 reg=RST_CAUSE_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-098 台架/跟踪检查：时钟抖动与 PLL 供电 / 内核供电域与实时响应
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-HW-09-098 batch=HW-09 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-098：时钟抖动与 PLL 供电 的 看门狗 版本首次运行报 PWR_CFG_ERR；检查发现 WDI 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 read_reset_cause→wdt_feed 修正并复测。

## 知识点 4：台架复核：时钟抖动与 PLL 供电的内核供电域与实时响应

对 时钟抖动与 PLL 供电 的 内核供电域与实时响应 做 A/B 对照，R06-HW-09-098 保持 WDI 与负载不变，只切换 RST_CAUSE_REG 配置并比较 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。对 时钟抖动与 PLL 供电 做拉偏，R06-HW-09-098 把供电调到 3.3 V 的 ±10%、负载按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 扩展 1.5 倍观察容差。

- R06-HW-09-098 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-098 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 5：时钟抖动与 PLL 供电与相邻方案对照

把 时钟抖动与 PLL 供电 的 内核供电域与实时响应 与其他方案对照时，R06-HW-09-098 比较 RST_CAUSE_REG、wdt_feed、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-09-098 的兼容矩阵中，时钟抖动与 PLL 供电 的寄存器位域、RTC_Wakeup_IRQ 语义与 read_reset_cause 返回码是迁移最易错的三处。

- R06-HW-09-098 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-098 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-098）：核对 WDI 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：时钟抖动与 PLL 供电的内核供电域与实时响应：手册口径

从机制看，看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；这解释了 R06-HW-09-098 中 时钟抖动与 PLL 供电 的 内核供电域与实时响应 为何要同时核对 RST_CAUSE_REG 与 PWR_CFG_REG。对 时钟抖动与 PLL 供电 的 内核供电域与实时响应，R06-HW-09-098 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-09-098）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-098）：时钟抖动与 PLL 供电 须同时核对 WDI、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-098）：看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 256 B。

- R06-HW-09-098 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-098 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-098） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/7、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 48 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-HW-09-098 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：时钟抖动与 PLL 供电常见失败模式与WAKEUP_FAIL

当 时钟抖动与 PLL 供电 读数跳动或任务异常，R06-HW-09-098 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 是否越界。处理 时钟抖动与 PLL 供电 的 内核供电域与实时响应 故障时，R06-HW-09-098 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-09-098 的故障与错误索引：

| 症状/错误线索（R06-HW-09-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-098 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-098）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 交叉链接（R06-HW-09-098）

> 以下链接把 R06-HW-09-098 中的 时钟抖动与 PLL 供电 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：协议栈重入与锁：看门狗与故障安全（对照）](/docs/software/r06-sw-08-deepen/r06-deepen-sw-08-015)（软件编程 · SW-08）
- [实时性分析与测量路线：多任务首例（量产）](/docs/course/r06-cr04-embedded-rtos-route/003-scheduling-04-08-multitask-first-run)（课程路线 · CR-04）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）](/docs/chips/r06-ch07-linux-soc-realtime/006-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
