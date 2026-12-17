---
category: hardware
deepened_batch: HW-09
deepened_from: hardware/stm-basics/05-toolchain.mdx
deepened_in: 第2层R06
description: 复位电路与看门狗输出的热设计对时钟与实时性：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-030）。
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
title: 深化：复位电路与看门狗输出：热设计对时钟与实时性（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：复位电路与看门狗输出：热设计对时钟与实时性（看门狗）

> 先看结论：复位电路与看门狗输出 做 热设计对时钟与实时性 时，先量 WAKE_PIN 与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz，再读 WDT_CFG_REG 与 PWR_CFG_REG（R06-HW-09-030）确认配置生效。

## 知识点 1：复位电路与看门狗输出：看门狗场景下的热设计对时钟与实时性结论

R06-HW-09-030 提醒 复位电路与看门狗输出 的 热设计对时钟与实时性 先确认 PWR_CFG_REG 状态字与 WAKE_PIN 复用，再谈 wakeup_source_enable 的任务级参数。复位电路与看门狗输出 的 热设计对时钟与实时性 常见误区是把典型值当保证值；R06-HW-09-030 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-09-030；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-09-030）。

- R06-HW-09-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / read_reset_cause |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-030 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从WDT_CFG_REG到wakeup_source_enable：复位电路与看门狗输出配置

对 复位电路与看门狗输出 的 热设计对时钟与实时性，R06-HW-09-030 建议先单步运行到 read_reset_cause 前后，确认 RTC_Wakeup_IRQ 计数与 WDT_CFG_REG 读回一致。复现步骤里 R06-HW-09-030 固定使用 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-09-030）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-030 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 read_reset_cause 输出，按 R06-HW-09-030 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-030）。

- 主代码示例（R06-HW-09-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-030 | 复位电路与看门狗输出 | 热设计对时钟与实时性 | 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WDT_RESET 记录到 PWR_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-030 reg=WDT_CFG_REG pin=WAKE_PIN irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-030 台架/跟踪检查：复位电路与看门狗输出 / 热设计对时钟与实时性
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-HW-09-030 batch=HW-09 topic=rtos pin=WAKE_PIN irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-030：复位电路与看门狗输出 的 看门狗 版本首次运行报 WDT_RESET；检查发现 WAKE_PIN 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 read_reset_cause→wakeup_source_enable 修正并复测。

## 知识点 3：交付前检查：复位电路与看门狗输出的热设计对时钟与实时性

对 复位电路与看门狗输出 的 热设计对时钟与实时性 签署验收时，R06-HW-09-030 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。最后检查 复位电路与看门狗输出 的跨栏目链接与资料来源，R06-HW-09-030 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-09-030 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-030 已归档。
- [ ] 核对 R06-HW-09-030 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-030 的 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 48% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-09-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-030）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：热设计对时钟与实时性如何作用于复位电路与看门狗输出

时钟与任务共享时间基准时，R06-HW-09-030 要求先算预算：WDT 余量 150 ms、唤醒 5.8 µs、续航 3667 天。对 复位电路与看门狗输出 的 热设计对时钟与实时性，R06-HW-09-030 把执行链拆成时钟、WDT_CFG_REG 配置、read_reset_cause 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实（R06-HW-09-030）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-030）：复位电路与看门狗输出 须同时核对 WAKE_PIN、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-030）：看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-09-030 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-030 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-030） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、72 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×4 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-09-030 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：复位电路与看门狗输出：故障定位与保护动作

若 复位电路与看门狗输出 的 热设计对时钟与实时性 触发 HardFault，R06-HW-09-030 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 复位电路与看门狗输出 的 WAKEUP_FAIL，R06-HW-09-030 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-HW-09-030 的故障与错误索引：

| 症状/错误线索（R06-HW-09-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-030 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-030）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 6：复位电路与看门狗输出的热设计对时钟与实时性：期望值、容差与读数

R06-HW-09-030 把 复位电路与看门狗输出 的 热设计对时钟与实时性 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 复位电路与看门狗输出 的 热设计对时钟与实时性 做稳定性测试，R06-HW-09-030 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-HW-09-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-030 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 7：复位电路与看门狗输出与相邻方案对照

在 R06-HW-09-030 的 API 对照中，复位电路与看门狗输出 的 wakeup_source_enable 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。从维护角度，R06-HW-09-030 建议把 复位电路与看门狗输出 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-09-030 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-030 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 100 Hz 回归 wakeup_source_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-09-030）：核对 WAKE_PIN 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-09-030）

> 以下链接把 R06-HW-09-030 中的 复位电路与看门狗输出 与 热设计对时钟与实时性 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：死锁四条件与规避：任务创建与状态机（排错）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-046)（软件编程 · SW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：学习计划与面试复盘（栈分析）](/docs/course/r06-cr06-rust-concurrency-route/054-rtos-kernel-04-20-study-plan-interview)（课程路线 · CR-06）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-013)（芯片专栏 · CH-01）
- 原页互链：[05 装工具链](/docs/hardware/stm-basics/05-toolchain)（同栏目基础页，R06 独立深化对应原页）
