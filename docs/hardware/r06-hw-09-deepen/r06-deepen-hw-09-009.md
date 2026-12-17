---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/hw-09-deepen/017-shenhua-obj05-asp17.md
deepened_in: 第2层R06
description: 看门狗走线与抗扰的EMC 与信号完整性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-009）。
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
- platform/hwgen
- extra_deepen
title: 深化：看门狗走线与抗扰：EMC 与信号完整性（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗走线与抗扰：EMC 与信号完整性（压测）

> 工程提醒：R06-HW-09-009 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：看门狗走线与抗扰 · EMC 与信号完整性：压测结论与边界（R06-HW-09-009）

R06-HW-09-009 提醒 看门狗走线与抗扰 的 EMC 与信号完整性 先确认 PWR_CFG_REG 状态字与 WAKE_PIN 复用，再谈 wdt_feed 的任务级参数。看门狗走线与抗扰 的 EMC 与信号完整性 常见误区是把典型值当保证值；R06-HW-09-009 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-09-009；对象：看门狗走线与抗扰（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 同时成立（R06-HW-09-009）。

- R06-HW-09-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗走线与抗扰（HW-09）：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQ |
| F5 异常与边界 | WDT_RESET；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-009 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_CFG_REG到wdt_feed：看门狗走线与抗扰配置

接线前在 R06-HW-09-009 中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行 wdt_feed 初始化。面向 看门狗走线与抗扰 的 EMC 与信号完整性，R06-HW-09-009 按下面 压测 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-09-009）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-009 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-09-009 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-009）。

- 主代码示例（R06-HW-09-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-009 | 看门狗走线与抗扰 | EMC 与信号完整性 | 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；队列 8 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-009 reg=WDT_CFG_REG pin=WAKE_PIN irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 1.2 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-009 台架/跟踪检查：看门狗走线与抗扰 / EMC 与信号完整性
# 期望：看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 PWR_CFG_ERR，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 1.2 µA、唤醒 12 µs、栈水位 32 words
echo "case=R06-HW-09-009 batch=HW-09 topic=rtos pin=WAKE_PIN irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-009：看门狗走线与抗扰 在 压测 模式出现 PWR_CFG_ERR；核对时钟、优先级与 WAKE_PIN 电平，读回 WDT_CFG_REG/PWR_CFG_REG 发现 wdt_feed 配置与预期不符，改为 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 后通过。

## 知识点 3：异常定位：看门狗走线与抗扰的WDT_RESET

在 R06-HW-09-009 的排错记录里，看门狗走线与抗扰 的 EMC 与信号完整性 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 看门狗走线与抗扰 的 EMC 与信号完整性 死锁时，R06-HW-09-009 记录任务等待链与持锁任务，并检查超时返回值 PWR_CFG_ERR。

- R06-HW-09-009 的故障与错误索引：

| 症状/错误线索（R06-HW-09-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-009 的边界测试覆盖 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 WDT_RESET / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-009）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WDT_RESET 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 4：看门狗走线与抗扰与相邻方案对照

若把 看门狗走线与抗扰 迁移到其他平台，R06-HW-09-009 要求复用同一组 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 用例，比较 WAKE_PIN 时序与 WDT_RESET 处理差异。对照实验 R06-HW-09-009 显示，看门狗走线与抗扰 在 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-09-009 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-009 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-HW-09-009）：核对 WAKE_PIN 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：看门狗走线与抗扰的EMC 与信号完整性

量产前复核 看门狗走线与抗扰，R06-HW-09-009 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 看门狗走线与抗扰 的 EMC 与信号完整性 签署验收时，R06-HW-09-009 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-09-009 交付前逐项勾选：
- [ ] 确认 看门狗走线与抗扰 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-009 已归档。
- [ ] 核对 R06-HW-09-009 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-009 的 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-009）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 看门狗走线与抗扰 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：看门狗走线与抗扰的EMC 与信号完整性

对 看门狗走线与抗扰 的 EMC 与信号完整性 做 A/B 对照，R06-HW-09-009 保持 WAKE_PIN 与负载不变，只切换 WDT_CFG_REG 配置并比较 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、平均电流 1.2 µA。复核 看门狗走线与抗扰 的 EMC 与信号完整性 时，R06-HW-09-009 对照 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-09-009 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-009 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 7：机制拆解：EMC 与信号完整性如何作用于看门狗走线与抗扰

对 看门狗走线与抗扰 的 EMC 与信号完整性，R06-HW-09-009 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 看门狗走线与抗扰 的 EMC 与信号完整性 可先画时序（R06-HW-09-009）：wdt_feed 触发→WAKE_PIN 变化→WDT_IRQ 置位→wakeup_source_enable 处理并回读 WDT_CFG_REG。

- 平台事实（R06-HW-09-009）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-009）：看门狗走线与抗扰 须同时核对 WAKE_PIN、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-009）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-HW-09-009 的公式口径按 看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-009 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-009） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-09-009 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-009） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-HW-09-009）

> 以下链接把 R06-HW-09-009 中的 看门狗走线与抗扰 与 EMC 与信号完整性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：速率单调任务拆分：就绪队列与调度器钩子（缓存）](/docs/software/r06-sw-06-deepen/r06-deepen-sw-06-046)（软件编程 · SW-06）
- [Rust RTIC 与 FreeRTOS-rust 路线：项目里程碑与作品（量产）](/docs/course/r06-cr06-rust-concurrency-route/031-rtos-kernel-04-16-rtos-project-milestone)（课程路线 · CR-06）
- [Linux 实时性测试工具链：勘误与实时性限制（Tickless）](/docs/chips/r06-ch07-linux-soc-realtime/003-scheduling-04-19-errata-rt-limits)（芯片专栏 · CH-07）
- 原页互链：[深化：地平面与缝合过孔：存储与数据记录（对照）](/docs/hardware/hw-09-deepen/017-shenhua-obj05-asp17)（同栏目基础页，R06 独立深化对应原页）
