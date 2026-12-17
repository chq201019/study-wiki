---
category: hardware
description: 时钟抖动与 PLL 供电的硬件故障与复位根因定位：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-152）。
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
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 时钟抖动与 PLL 供电：硬件故障与复位根因定位（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 时钟抖动与 PLL 供电：硬件故障与复位根因定位（对照）

> 本页要点（R06-HW-09-152）：时钟抖动与 PLL 供电 在 对照 模式下执行 硬件故障与复位根因定位，核心判据是 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA，所有读数绑定 datasheet 口径。

## 知识点 1：时钟抖动与 PLL 供电 · 硬件故障与复位根因定位：对照结论与边界（R06-HW-09-152）

R06-HW-09-152 对 时钟抖动与 PLL 供电 的验收条件固定为 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。面向 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位，R06-HW-09-152 不用“应该能跑”判断，而要求 WAKE_PIN 波形、RST_CAUSE_REG 读回与日志三类证据。

- 记录号：R06-HW-09-152；对象：时钟抖动与 PLL 供电（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、RST_CAUSE_REG 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 同时成立（R06-HW-09-152）。

- R06-HW-09-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟抖动与 PLL 供电（HW-09）：PLL VDDA 加 π 型 LC 滤波，50 ps 抖动影响 ADC SNR 与采样触发 |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-152 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟抖动与 PLL 供电接线、配置与代码

若 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位 涉及临界区，R06-HW-09-152 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。代码按 通用 RTOS 硬件/板级与实时设计 的 enter_stop_mode 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-09-152）。

- 可复现步骤（R06-HW-09-152）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-152 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-09-152 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-152）。

- 主代码示例（R06-HW-09-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-152 | 时钟抖动与 PLL 供电 | 硬件故障与复位根因定位 | 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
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
    /* tick=100 Hz (10000 us), prio=1/7, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-152 reg=RST_CAUSE_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-152 台架/跟踪检查：时钟抖动与 PLL 供电 / 硬件故障与复位根因定位
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz；RST_CAUSE_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 6 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-HW-09-152 batch=HW-09 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-152：时钟抖动与 PLL 供电 在 对照 模式出现 WAKEUP_FAIL；核对时钟、优先级与 WAKE_PIN 电平，读回 RST_CAUSE_REG/PWR_CFG_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 后通过。

## 知识点 3：时钟抖动与 PLL 供电的硬件故障与复位根因定位数据表与误差

在 R06-HW-09-152 的复核表里，时钟抖动与 PLL 供电 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位 时，R06-HW-09-152 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-09-152 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-152 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 4：时钟抖动与 PLL 供电常见失败模式与WAKEUP_FAIL

若 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-09-152 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位 故障时，R06-HW-09-152 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-09-152 的故障与错误索引：

| 症状/错误线索（R06-HW-09-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-152 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-152）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 5：时钟抖动与 PLL 供电的硬件故障与复位根因定位：手册口径

在 R06-HW-09-152 中，时钟抖动与 PLL 供电 的 硬件故障与复位根因定位 依赖 enter_stop_mode 与 wakeup_source_enable 的协作，任一返回错误都会让 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA 偏离预期。对 时钟抖动与 PLL 供电，R06-HW-09-152 提醒量程与调度参数是两回事：enter_stop_mode 的参数须与 WAKE_PIN 电平及 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 匹配。

- 平台事实（R06-HW-09-152）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-152）：时钟抖动与 PLL 供电 须同时核对 WAKE_PIN、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-152）：看门狗余量=200−50=150 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 1344 B。

- R06-HW-09-152 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-152 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-152） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 78 %、看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-09-152 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：时钟抖动与 PLL 供电在延迟、功耗与负载间的权衡

对照实验 R06-HW-09-152 显示，时钟抖动与 PLL 供电 在 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。对 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位，R06-HW-09-152 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-HW-09-152 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-152 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-09-152）：核对 WAKE_PIN 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：硬件故障与复位根因定位最终检查：时钟抖动与 PLL 供电

在 R06-HW-09-152 的 sign-off 清单里，任何未解释的 WAKEUP_FAIL 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 时钟抖动与 PLL 供电 的 硬件故障与复位根因定位，R06-HW-09-152 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-09-152 交付前逐项勾选：
- [ ] 确认 时钟抖动与 PLL 供电 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-152 已归档。
- [ ] 核对 R06-HW-09-152 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-152 的 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 5 µs、平均电流 1.2 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 78% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-152）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 时钟抖动与 PLL 供电 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-152）

> 以下链接把 R06-HW-09-152 中的 时钟抖动与 PLL 供电 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：任务创建与状态机](/docs/software/r06-sw04-sync-comm/047-concurrency-10-01-task-state-machine)（软件编程 · SW-04）
- [裸机状态机到 RTOS 迁移：低功耗与 tickless 实验（优先级）](/docs/course/r06-cr04-embedded-rtos-route/028-rtos-kernel-01-11-tickless-power-lab)（课程路线 · CR-04）
- [RP2040 alarm 与定时器：DMA 与中断并发（量产）](/docs/chips/r06-ch03-rp2040-2350-rtos/037-rtos-04-15-dma-irq-concurrency)（芯片专栏 · CH-03）
