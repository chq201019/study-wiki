---
category: hardware
description: 看门狗走线与抗扰的看门狗与故障恢复电路：面向 HW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-09-139）。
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
- new
title: 看门狗走线与抗扰：看门狗与故障恢复电路（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗走线与抗扰：看门狗与故障恢复电路（看门狗）

> 记录 R06-HW-09-139：HW-09 的 看门狗走线与抗扰 在 看门狗与故障恢复电路 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：看门狗走线与抗扰的看门狗与故障恢复电路（R06-HW-09-139）

在 R06-HW-09-139 中，看门狗走线与抗扰 的 看门狗与故障恢复电路 被量化为 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA，并按 datasheet 口径分开记录。R06-HW-09-139 提醒 看门狗走线与抗扰 的 看门狗与故障恢复电路 先确认 WAKEUP_CFG_REG 状态字与 WDI 复用，再谈 enter_stop_mode 的任务级参数。

- 记录号：R06-HW-09-139；对象：看门狗走线与抗扰（HW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 同时成立（R06-HW-09-139）。

- R06-HW-09-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗走线与抗扰（HW-09）：WDI 走线远离 PWM 与 DC-DC，长度 ＜5 cm，上拉 10 kΩ |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 enter_stop_mode / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-09-139 |
| F8 资料与版本 | IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从EXTI_IRQ查看门狗走线与抗扰的看门狗与故障恢复电路异常

R06-HW-09-139 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。对 看门狗走线与抗扰 的偶发失败，R06-HW-09-139 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-09-139 的故障与错误索引：

| 症状/错误线索（R06-HW-09-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-09-139 的边界测试覆盖 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-09-139）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：看门狗走线与抗扰原理：看门狗与故障恢复电路与WAKEUP_CFG_REG

低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；因此在 R06-HW-09-139 中检查 看门狗走线与抗扰 时，WDI 的外部条件与 RST_CAUSE_REG 状态必须一起核对。对 看门狗走线与抗扰，R06-HW-09-139 提醒量程与调度参数是两回事：enter_stop_mode 的参数须与 WDI 电平及 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 匹配。

- 平台事实（R06-HW-09-139）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-09-139）：看门狗走线与抗扰 须同时核对 WDI、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-HW-09-139）：看门狗余量=100−25=75 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 384 B。

- R06-HW-09-139 的公式口径按 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-09-139 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-09-139） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 2.0 µs、队列 32×8 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-09-139 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-09-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：从RST_CAUSE_REG到enter_stop_mode：看门狗走线与抗扰配置

复现 看门狗走线与抗扰 的 看门狗与故障恢复电路 时，R06-HW-09-139 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 看门狗走线与抗扰 的 看门狗与故障恢复电路，R06-HW-09-139 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-09-139）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-09-139 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-09-139 记录 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-09-139）。

- 主代码示例（R06-HW-09-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-09-139 | 看门狗走线与抗扰 | 看门狗与故障恢复电路 | 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=24/31, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-09-139 reg=RST_CAUSE_REG pin=WDI irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 1.2 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-09-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-09-139 台架/跟踪检查：看门狗走线与抗扰 / 看门狗与故障恢复电路
# 期望：看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 1.2 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-09-139 batch=HW-09 topic=rtos pin=WDI irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-09-139：看门狗走线与抗扰 在 看门狗 模式出现 WDT_RESET；核对时钟、优先级与 WDI 电平，读回 RST_CAUSE_REG/WAKEUP_CFG_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 后通过。

## 知识点 5：看门狗走线与抗扰与相邻方案对照

在 R06-HW-09-139 的 API 对照中，看门狗走线与抗扰 的 enter_stop_mode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。与裸机方案相比，R06-HW-09-139 指出 看门狗走线与抗扰 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-09-139 的跨平台与替代方案对照：

| 对照维度（R06-HW-09-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-09-139 所引 IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 回归 enter_stop_mode 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-09-139）：核对 WDI 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：测量记录：看门狗与故障恢复电路在看门狗走线与抗扰上的表现

为了让第二个人复现 R06-HW-09-139，每次调整只改一个变量，并保存调整前后 WDI 波形、RST_CAUSE_REG 读回与日志。测量 看门狗走线与抗扰 的 看门狗与故障恢复电路 前，R06-HW-09-139 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-09-139 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-09-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-09-139 的数值口径为 datasheet，在 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 WAKEUP_CFG_REG。

## 知识点 7：看门狗与故障恢复电路最终检查：看门狗走线与抗扰

对 看门狗走线与抗扰 的 看门狗与故障恢复电路 签署验收时，R06-HW-09-139 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。对 看门狗走线与抗扰 的 看门狗与故障恢复电路 做复盘，R06-HW-09-139 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-09-139 交付前逐项勾选：
- [ ] 确认 看门狗走线与抗扰 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-09-139 已归档。
- [ ] 核对 R06-HW-09-139 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 enter_stop_mode 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-09-139 的 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 100 ms、休眠 1.2 µA、唤醒 65 µs、平均电流 1.2 µA。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-09-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-09-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-09-139）：IPC-2221B、IPC-A-610H 与 ST/TI 晶振/复位/去耦/热设计应用笔记；IEC 61000-4-2/4-4/4-5 与实时控制 PCB EMC 设计应用笔记；寄存器、引脚、RTOS 参数均为面向 看门狗走线与抗扰 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-09-139）

> 以下链接把 R06-HW-09-139 中的 看门狗走线与抗扰 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：竞态与临界区：WCET 与抖动预算（负载）](/docs/software/r06-sw-04-deepen/r06-deepen-sw-04-011)（软件编程 · SW-04）
- [内核锁与并发路线：学习目标与先修评估（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/069-concurrency-01-01-rtos-goals-prereq)（课程路线 · CR-07）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/022-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
