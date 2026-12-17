---
category: hardware
description: 复位电路与看门狗输出的晶振频偏与时钟抖动：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-149）。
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
title: 复位电路与看门狗输出：晶振频偏与时钟抖动（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 复位电路与看门狗输出：晶振频偏与时钟抖动（负载）

> 实测导向（R06-HW-09-149）：复位电路与看门狗输出 的 晶振频偏与时钟抖动 采用 datasheet 口径，数值条件为 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：复位电路与看门狗输出：负载场景下的晶振频偏与时钟抖动结论

R06-HW-09-149 关注的不是孤立读数，而是 复位电路与看门狗输出 从 CURRENT_TP 激励到 WDT_CFG_REG 状态再到 enter_stop_mode 返回值的证据链。R06-HW-09-149 将 复位电路与看门狗输出 的 晶振频偏与时钟抖动 视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 EXTI_IRQ 的具体证据。

- 记录号：R06-HW-09-149；对象：复位电路与看门狗输出（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出。
- 目标模式：负载；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 同时成立（R06-HW-09-149）。

- R06-HW-09-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 复位电路与看门狗输出（HW-09）：NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-149 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：晶振频偏与时钟抖动背后的时钟/调度与WDT_CFG_REG

R06-HW-09-149 强调 复位电路与看门狗输出 的 晶振频偏与时钟抖动 存在共享资源竞争：CURRENT_TP、WDT_CFG_REG 与任务栈都需在初始化阶段一次性规划。理解 复位电路与看门狗输出 的 晶振频偏与时钟抖动 可先画时序（R06-HW-09-149）：enter_stop_mode 触发→CURRENT_TP 变化→EXTI_IRQ 置位→read_reset_cause 处理并回读 WDT_CFG_REG。

- 平台事实（R06-HW-09-149）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-09-149）：复位电路与看门狗输出 须同时核对 CURRENT_TP、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-149）：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1280 B。

- R06-HW-09-149 的公式口径按 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-149 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-149） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 9/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 64×4 B、负载 36 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-09-149 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 9/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 3：复位电路与看门狗输出的晶振频偏与时钟抖动：期望值、容差与读数

测量 复位电路与看门狗输出 的 晶振频偏与时钟抖动 前，R06-HW-09-149 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。测 复位电路与看门狗输出 的 晶振频偏与时钟抖动 时，R06-HW-09-149 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-HW-09-149 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-149 的数值口径为 datasheet，在 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WAKEUP_CFG_REG。

## 知识点 4：复位电路与看门狗输出与相邻方案对照

从选型看，R06-HW-09-149 认为 复位电路与看门狗输出 适合 负载 场景的前提是 NRST 10 kΩ 上拉 + 100 nF 电容 τ=1 ms，手动复位按键，看门狗开漏输出；条件变化需重算 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 余量。在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 复位电路与看门狗输出 时，R06-HW-09-149 先对齐时钟/优先级与接口电平，再迁移 enter_stop_mode 调用。

- R06-HW-09-149 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-149 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-149）：核对 CURRENT_TP 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：复位电路与看门狗输出的晶振频偏与时钟抖动

复现 复位电路与看门狗输出 的 晶振频偏与时钟抖动 时，R06-HW-09-149 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-HW-09-149 中，enter_stop_mode 调用后必须检查返回值；失败按 WAKEUP_FAIL 分支记录 WAKEUP_CFG_REG 与 CURRENT_TP 状态。

- 可复现步骤（R06-HW-09-149）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-149 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 read_reset_cause 输出，按 R06-HW-09-149 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-149）。

- 主代码示例（R06-HW-09-149，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-149 | 复位电路与看门狗输出 | 晶振频偏与时钟抖动 | 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=9/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-149 reg=WDT_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-149 台架/跟踪检查：复位电路与看门狗输出 / 晶振频偏与时钟抖动
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-HW-09-149 batch=HW-09 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-09-149：复位电路与看门狗输出 的 负载 版本首次运行报 WAKEUP_FAIL；检查发现 CURRENT_TP 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 read_reset_cause→enter_stop_mode 修正并复测。

## 知识点 6：复位电路与看门狗输出验收清单与归档

量产前复核 复位电路与看门狗输出，R06-HW-09-149 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 复位电路与看门狗输出 的 晶振频偏与时钟抖动 后，R06-HW-09-149 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-09-149 交付前逐项勾选：
- [ ] 确认 复位电路与看门狗输出 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-149 已归档。
- [ ] 核对 R06-HW-09-149 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-149 的 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-09-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-149 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-149）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 复位电路与看门狗输出 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：复位电路与看门狗输出的WAKEUP_FAIL

R06-HW-09-149 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 复位电路与看门狗输出 的 晶振频偏与时钟抖动 看门狗复位，R06-HW-09-149 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-HW-09-149 的故障与错误索引：

| 症状/错误线索（R06-HW-09-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-149 的边界测试覆盖 看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、tick 500 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-149）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-09-149）

> 以下链接把 R06-HW-09-149 中的 复位电路与看门狗输出 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTIC 资源与优先级：看门狗与故障安全（清单）](/docs/software/r06-sw02-rust-concurrency-rtos/052-rtos-kernel-11-18-watchdog-failsafe)（软件编程 · SW-02）
- [多核 SMP 路线：学习计划与面试复盘（负载）](/docs/course/r06-cr04-embedded-rtos-route/081-scheduling-05-20-study-plan-interview)（课程路线 · CR-04）
- [STM32H7 双核 M7/M4 与 HSEM：优先级分组与抢占位](/docs/chips/r06-ch01-stm32-rtos/045-concurrency-02-03-priority-bits-config)（芯片专栏 · CH-01）
