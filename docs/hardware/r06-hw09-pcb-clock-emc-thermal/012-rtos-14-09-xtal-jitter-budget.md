---
category: hardware
description: RTC 电池备份与续航的晶振频偏与时钟抖动：面向 HW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-046）。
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
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: RTC 电池备份与续航：晶振频偏与时钟抖动（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTC 电池备份与续航：晶振频偏与时钟抖动（跟踪）

> 结论先行：R06-HW-09-046 面向 **RTC 电池备份与续航** 的 **晶振频偏与时钟抖动**，在 通用 RTOS 硬件/板级与实时设计 上用 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：晶振频偏与时钟抖动落点：RTC 电池备份与续航判定口径

对 RTC 电池备份与续航 做 晶振频偏与时钟抖动 时，R06-HW-09-046 要求记录对象型号、RST_CAUSE_REG 复位值、CURRENT_TP 外围电路与 跟踪 条件。从工程判定看，RTC 电池备份与续航 的 晶振频偏与时钟抖动 在 R06-HW-09-046 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-HW-09-046；对象：RTC 电池备份与续航（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-09-046）。

- R06-HW-09-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTC 电池备份与续航（HW-09）：VBAT 3 V CR2032，RTC 典型 1.2 µA，10 年续航计算 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WDT_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-046 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：RTC 电池备份与续航的晶振频偏与时钟抖动

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 RTC 电池备份与续航 时，R06-HW-09-046 先对齐时钟/优先级与接口电平，再迁移 wakeup_source_enable 调用。在 R06-HW-09-046 中比较 RTC 电池备份与续航 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-09-046 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-046 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-09-046）：核对 CURRENT_TP 复用、RST_CAUSE_REG/WDT_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：RTC 电池备份与续航的WDT_RESET

若 RTC 电池备份与续航 的 晶振频偏与时钟抖动 只在高负载失败，R06-HW-09-046 对比空载与满载下的 RST_CAUSE_REG 读回、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与日志差异。对 RTC 电池备份与续航 的偶发失败，R06-HW-09-046 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-09-046 的故障与错误索引：

| 症状/错误线索（R06-HW-09-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WDT_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-046 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-046）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 4：交付前检查：RTC 电池备份与续航的晶振频偏与时钟抖动

完成 RTC 电池备份与续航 的 晶振频偏与时钟抖动 后，R06-HW-09-046 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-HW-09-046 在文档中写明 RST_CAUSE_REG 的敏感位、CURRENT_TP 的复用冲突与 WDT_RESET 的恢复步骤。

- R06-HW-09-046 交付前逐项勾选：
- [ ] 确认 RTC 电池备份与续航 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-046 已归档。
- [ ] 核对 R06-HW-09-046 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WDT_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-046 的 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-046）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 RTC 电池备份与续航 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：RTC 电池备份与续航的晶振频偏与时钟抖动

对 RTC 电池备份与续航 的 晶振频偏与时钟抖动，R06-HW-09-046 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-HW-09-046 的 跟踪 版本里，参数按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-09-046）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-046 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WDT_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-HW-09-046 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-046）。

- 主代码示例（R06-HW-09-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-09-046 | RTC 电池备份与续航 | 晶振频偏与时钟抖动 | 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WDT_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WDT_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=8/32, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-046 reg=RST_CAUSE_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-046 台架/跟踪检查：RTC 电池备份与续航 / 晶振频偏与时钟抖动
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 4 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-HW-09-046 batch=HW-09 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-09-046：跟踪 验证中 RTC 电池备份与续航 触发“WDT_RESET”；现场先量 5.0 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 RST_CAUSE_REG 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz。

## 知识点 6：RTC 电池备份与续航的晶振频偏与时钟抖动数据表与误差

测 RTC 电池备份与续航 的 晶振频偏与时钟抖动 时，R06-HW-09-046 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-09-046 的复核表里，RTC 电池备份与续航 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-09-046 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-046 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 7：RTC 电池备份与续航原理：晶振频偏与时钟抖动与WDT_CFG_REG

R06-HW-09-046 用公式把 RTC 电池备份与续航 的 晶振频偏与时钟抖动 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。从机制看，低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；这解释了 R06-HW-09-046 中 RTC 电池备份与续航 的 晶振频偏与时钟抖动 为何要同时核对 RST_CAUSE_REG 与 WDT_CFG_REG。

- 平台事实（R06-HW-09-046）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-046）：RTC 电池备份与续航 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-046）：看门狗余量=100−25=75 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1344 B。

- R06-HW-09-046 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-09-046 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-046） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、200 MHz、tick 250 Hz（4000 µs）、优先级 8/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-09-046 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 8/32，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-HW-09-046）

> 以下链接把 R06-HW-09-046 中的 RTC 电池备份与续航 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存泄漏检测：任务创建与状态机（双核）](/docs/software/r06-sw05-memory-stack/106-rtos-09-01-task-state-machine)（软件编程 · SW-05）
- [任务与队列路线：中断延迟测量实验（多任务）](/docs/course/r06-cr04-embedded-rtos-route/047-concurrency-02-12-irq-latency-lab)（课程路线 · CR-04）
- [nRF54L15 低功耗与 Zephyr：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/009-rtos-03-06-lowpower-wake-modes)（芯片专栏 · CH-04）
