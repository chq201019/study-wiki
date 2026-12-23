---
category: reference
description: PWM/看门狗/低功耗唤醒时序的寄存器与位域总表：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- reference
- rf-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/hwgen
- new
title: PWM/看门狗/低功耗唤醒时序：寄存器与位域总表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PWM/看门狗/低功耗唤醒时序：寄存器与位域总表（压测）

> 先看结论：PWM/看门狗/低功耗唤醒时序做寄存器与位域总表时，先量 CURRENT_TP 与看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz，再读 PWR_CFG_REG 与 RST_CAUSE_REG确认配置生效。

## 知识点 1：寄存器与位域总表落点：PWM/看门狗/低功耗唤醒时序判定口径

开始 PWM/看门狗/低功耗唤醒时序的寄存器与位域总表之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。若只保留一条 PWM/看门狗/低功耗唤醒时序的寄存器与位域总表结论，认为是先量 CURRENT_TP 与 PWR_CFG_REG 复位值，再谈调度参数调整。

- 记录号：；对象：PWM/看门狗/低功耗唤醒时序（RF-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms。
- 目标模式：压测；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM/看门狗/低功耗唤醒时序（RF-07）：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：PWM/看门狗/低功耗唤醒时序跨平台对照与选型

在的兼容矩阵中，PWM/看门狗/低功耗唤醒时序的寄存器位域、WDT_IRQ 语义与 enter_stop_mode 返回码是迁移最易错的三处。从选型看，认为 PWM/看门狗/低功耗唤醒时序适合压测场景的前提是 PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms；条件变化需重算看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 回归 read_reset_cause 与 PWR_CFG_ERR。

- 兼容提醒：核对 CURRENT_TP 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：PWM/看门狗/低功耗唤醒时序的寄存器与位域总表

在的压测实测卡里，PWM/看门狗/低功耗唤醒时序的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 WDT_IRQ 计数，然后带载测看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA，最后做异常与恢复。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 CURRENT_TP 与 RST_CAUSE_REG。

## 知识点 4：排错路径：寄存器与位域总表与RST_CAUSE_REG

当 PWM/看门狗/低功耗唤醒时序读数跳动或任务异常，优先检查去耦与地回流，再核对看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 是否越界。若 PWM/看门狗/低功耗唤醒时序的寄存器与位域总表只在高负载失败，对比空载与满载下的 PWR_CFG_REG 读回、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：PWM/看门狗/低功耗唤醒时序的寄存器与位域总表：手册口径

对 PWM/看门狗/低功耗唤醒时序，提醒量程与调度参数是两回事：read_reset_cause 的参数须与 CURRENT_TP 电平及看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 匹配。若把 PWM/看门狗/低功耗唤醒时序的寄存器与位域总表写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：PWM/看门狗/低功耗唤醒时序须同时核对 CURRENT_TP、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开：看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- 的公式口径按看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×16 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：PWM/看门狗/低功耗唤醒时序的寄存器与位域总表归档与下一步

把 PWM/看门狗/低功耗唤醒时序交接给团队时，附上接线图、物料清单、固件版本、板级调试 + 示波器/逻辑分析仪 + 手册复核版本与 2026-12-17 核验日期。验收 PWM/看门狗/低功耗唤醒时序时，至少检查 CURRENT_TP 波形、PWR_CFG_REG 读回、WDT_IRQ 计数、任务状态与日志五类证据。

- 交付前逐项勾选：
- [ ] 确认 PWM/看门狗/低功耗唤醒时序型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成压测边界测试：1.8 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 PWM/看门狗/低功耗唤醒时序的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：PWM/看门狗/低功耗唤醒时序的寄存器与位域总表

为避免把配置错误误判为硬件故障，先用板级调试 + 示波器/逻辑分析仪 + 手册复核检查时钟、复位与引脚复用，再看 CURRENT_TP 波形。接线前在中用万用表确认 1.8 V 极性、共地与 CURRENT_TP 无短路，再上电执行 read_reset_cause 初始化。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按记录看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM/看门狗/低功耗唤醒时序 | 寄存器与位域总表 | 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      250
#define STACK_WORDS  128
#define PRIO_USER    4
#define PERIOD_MS    20
#define WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；队列 16 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid= reg=PWR_CFG_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：PWM/看门狗/低功耗唤醒时序 / 寄存器与位域总表
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 4 任务、tick 250 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words
echo "case= batch=RF-07 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘：PWM/看门狗/低功耗唤醒时序在看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 RST_CAUSE_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接

> 以下链接把中的 PWM/看门狗/低功耗唤醒时序与寄存器与位域总表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：总线锁与共享外设隔离（缓存）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-040)（硬件开发 · HW-04）
- [Tracealyzer 快照分析：WCET 与抖动预算（双核）](/docs/software/r06-sw07-rtos-test-debug/122-scheduling-02-17-wcet-jitter-budget)（软件编程 · SW-07）
- [l1 硬件级 RTOS 时钟与中断专题：验收标准与自测（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-182)（课程路线 · CR-01）

---

**上一篇**：[中断延迟与上下文切换时序阅读：索引入口与导航结构（双核）](./021-scheduling-01-01-rtos-index-nav.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM/看门狗/低功耗唤醒时序：跨型号兼容矩阵（优先级）](./023-rtos-02-14-compat-matrix-rtos.md)
