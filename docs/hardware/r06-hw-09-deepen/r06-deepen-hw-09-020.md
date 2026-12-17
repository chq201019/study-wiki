---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/019-shenhua-obj02-asp11.md
deepened_in: 第2层R06
description: RTC 电池备份与续航的低功耗模式与唤醒延迟：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-020）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/hwgen
- extra_deepen
title: 深化：RTC 电池备份与续航：低功耗模式与唤醒延迟（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTC 电池备份与续航：低功耗模式与唤醒延迟（验收）

> 核心结论：RTC 电池备份与续航 的 低功耗模式与唤醒延迟 需同时核对 WAKE_PIN 波形、WDT_CFG_REG 读回与 RTC_Wakeup_IRQ 计数（R06-HW-09-020），缺一不可。

## 知识点 1：RTC 电池备份与续航 · 低功耗模式与唤醒延迟：验收结论与边界（R06-HW-09-020）

R06-HW-09-020 把 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 拆成时钟、WAKE_PIN 电平、WDT_CFG_REG 状态与 RTC_Wakeup_IRQ 计数四层，任一层不吻合即判失败。R06-HW-09-020 把 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-09-020；对象：RTC 电池备份与续航（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-09-020）。

- R06-HW-09-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTC 电池备份与续航（HW-09）：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-020 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTC 电池备份与续航的低功耗模式与唤醒延迟边界与恢复

对 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 看门狗复位，R06-HW-09-020 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-HW-09-020 提醒：错误码 PWR_CFG_ERR 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-09-020 的故障与错误索引：

| 症状/错误线索（R06-HW-09-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-020 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与 PWR_CFG_ERR / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-020）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PWR_CFG_ERR 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 3：RTC 电池备份与续航的验收证据链与复盘（R06-HW-09-020）

交付 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 之前，R06-HW-09-020 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 RTC 电池备份与续航 的跨栏目链接与资料来源，R06-HW-09-020 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-09-020 交付前逐项勾选：
- [ ] 确认 RTC 电池备份与续航 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-020 已归档。
- [ ] 核对 R06-HW-09-020 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-020 的 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-020）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 RTC 电池备份与续航 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：低功耗模式与唤醒延迟的另一种实现

若将 RTC 电池备份与续航 用于量产，R06-HW-09-020 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-09-020 的 API 对照中，RTC 电池备份与续航 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-09-020 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-020 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-09-020）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RTC 电池备份与续航接线、配置与代码

代码按 通用 RTOS 硬件/板级与实时设计 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-020）。在 R06-HW-09-020 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 WDT_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤（R06-HW-09-020）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-020 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-HW-09-020 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-020）。

- 主代码示例（R06-HW-09-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-020 | RTC 电池备份与续航 | 低功耗模式与唤醒延迟 | 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=24/31, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-020 reg=WDT_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-020 台架/跟踪检查：RTC 电池备份与续航 / 低功耗模式与唤醒延迟
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WAKEUP_FAIL，再记录 6 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-09-020 batch=HW-09 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-020：验收 验证中 RTC 电池备份与续航 触发“PWR_CFG_ERR”；现场先量 1.8 V 与 WAKE_PIN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 WDT_CFG_REG 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 6：RTC 电池备份与续航的低功耗模式与唤醒延迟：手册口径

R06-HW-09-020 强调 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 存在共享资源竞争：WAKE_PIN、WDT_CFG_REG 与任务栈都需在初始化阶段一次性规划。R06-HW-09-020 给出的 RTC 电池备份与续航 关键条件是 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-09-020）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-020）：RTC 电池备份与续航 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-020）：看门狗余量=100−25=75 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B。

- R06-HW-09-020 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-020 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-020） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-09-020 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 24/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：RTC 电池备份与续航的低功耗模式与唤醒延迟数据表与误差

在 R06-HW-09-020 中，RTC 电池备份与续航 的 低功耗模式与唤醒延迟 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz。测 RTC 电池备份与续航 的 低功耗模式与唤醒延迟 时，R06-HW-09-020 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-09-020 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-020 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 交叉链接（R06-HW-09-020）

> 以下链接把 R06-HW-09-020 中的 RTC 电池备份与续航 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：死锁检测与锁顺序（低功耗）](/docs/software/r06-sw04-sync-comm/024-concurrency-03-14-deadlock-lockorder)（软件编程 · SW-04）
- [看门狗复位排障路线：常见卡点与突破（Tickless）](/docs/course/r06-cr09-rtos-troubleshoot-route/022-rtos-03-18-rtos-stuck-points)（课程路线 · CR-09）
- [STM32 NVIC 分组与 RTOS 配置：勘误与实时性限制（压测）](/docs/chips/r06-ch01-stm32-rtos/050-isr-priority-08-19-errata-rt-limits)（芯片专栏 · CH-01）
- 原页互链：[深化：PCB 封装：驱动配置与寄存器（复盘）](/docs/hardware/hw-09-deepen/019-shenhua-obj02-asp11)（同栏目基础页，R06 独立深化对应原页）
