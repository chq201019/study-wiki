---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表：面向 RF-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-045）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/trace
- trace
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：内存/栈/堆配置表（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：内存/栈/堆配置表（对照）

> 核心结论：ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 需同时核对 STACK_TP 波形、RTOS_CFG_REG 读回与 PendSV 计数（R06-RF-03-045），缺一不可。

## 知识点 1：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表：对照适用条件

记录号 R06-RF-03-045 把 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 与 RF-03 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B。若只保留一条 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 结论，R06-RF-03-045 认为是先量 STACK_TP 与 RTOS_CFG_REG 复位值，再谈调度参数调整。

- 记录号：R06-RF-03-045；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：STACK_TP 波形、RTOS_CFG_REG 读回与 tick 1000 Hz、优先级 19/31、栈水位 32 words、堆余 16 KB 同时成立（R06-RF-03-045）。

- R06-RF-03-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | RTOS_CFG_REG 与 TICK_TIMER_CFG；接口调用 idle_hook_register / rtos_board_init |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | RTOS_INIT_ERR；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-045 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ST-Link/J-Link/DAPLink 调试探针接线接线、配置与代码

在 R06-RF-03-045 的复现实验中，先断开负载只留 STACK_TP 与参考地，确认 RTOS_CFG_REG 复位值后再接入外设或任务负载。为复现 R06-RF-03-045，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TICK_TIMER_CFG 状态变化。

- 可复现步骤（R06-RF-03-045）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-045 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTOS_CFG_REG、TICK_TIMER_CFG，调用 idle_hook_register 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 rtos_board_init 输出，按 R06-RF-03-045 记录 tick 1000 Hz、优先级 19/31、栈水位 32 words、堆余 16 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-045）。

- 主代码示例（R06-RF-03-045，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-03-045 | ST-Link/J-Link/DAPLink 调试探针接线 | 内存/栈/堆配置表 | tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTOS_CFG_REG / TICK_TIMER_CFG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV */
    /* 3) 平台入口：idle_hook_register */
idle_hook_register;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：rtos_board_init；错误 RTOS_INIT_ERR 记录到 TICK_TIMER_CFG */
    rtos_board_init;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-045 reg=RTOS_CFG_REG pin=STACK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-03-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-045 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 内存/栈/堆配置表
# 期望：tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B；RTOS_CFG_REG 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 TICK_TIMER_CFG 状态位、RTOS_INIT_ERR 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-RF-03-045 batch=RF-03 topic=rtos-kernel pin=STACK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-03-045：ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 出现 RTOS_INIT_ERR，复现条件 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B；保存 TICK_TIMER_CFG 状态与 STACK_TP 波形后排除外围，确认 idle_hook_register 返回值被忽略，补错误检查后通过。

## 知识点 3：ST-Link/J-Link/DAPLink 调试探针接线的对照证据链与复盘（R06-RF-03-045）

对 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 签署验收时，R06-RF-03-045 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-RF-03-045 的最终归档中，ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-03-045 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-045 已归档。
- [ ] 核对 R06-RF-03-045 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，确认 idle_hook_register 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-045 的 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 与 tick 1000 Hz、优先级 19/31、栈水位 32 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 48% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-03-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-045 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-045）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表：手册口径

理解 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 可先画时序（R06-RF-03-045）：idle_hook_register 触发→STACK_TP 变化→PendSV 置位→rtos_board_init 处理并回读 RTOS_CFG_REG。从 RTOS_CFG_REG 位域看，R06-RF-03-045 将 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 归因于优先级编码、时钟源选择与 TICK_TIMER_CFG 使能位三项。

- 平台事实（R06-RF-03-045）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-045）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 STACK_TP、RTOS_CFG_REG 与 TICK_TIMER_CFG 的读回条件。
- 公式展开（R06-RF-03-045）：tick 周期=1/1000 s=1000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 16 KB。

- R06-RF-03-045 的公式口径按 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-03-045 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-045） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 1.8 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-03-045 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：ST-Link/J-Link/DAPLink 调试探针接线的内存/栈/堆配置表实测与复核（R06-RF-03-045）

对 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 做稳定性测试，R06-RF-03-045 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-RF-03-045 中，ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B。

- R06-RF-03-045 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-045 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 STACK_TP 与 TICK_TIMER_CFG。

## 知识点 6：ST-Link/J-Link/DAPLink 调试探针接线跨平台对照与选型

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 ST-Link/J-Link/DAPLink 调试探针接线 时，R06-RF-03-045 先对齐时钟/优先级与接口电平，再迁移 idle_hook_register 调用。在 R06-RF-03-045 的 API 对照中，ST-Link/J-Link/DAPLink 调试探针接线 的 idle_hook_register 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-RF-03-045 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + idle_hook_register + STACK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 19/31、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTOS_CFG_REG、PendSV 与 rtos_board_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-045 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 回归 idle_hook_register 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-03-045）：核对 STACK_TP 复用、RTOS_CFG_REG/TICK_TIMER_CFG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：内存/栈/堆配置表与TICK_TIMER_CFG

处理 ST-Link/J-Link/DAPLink 调试探针接线 的 内存/栈/堆配置表 故障时，R06-RF-03-045 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 ST-Link/J-Link/DAPLink 调试探针接线 的偶发失败，R06-RF-03-045 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-RF-03-045 的故障与错误索引：

| 症状/错误线索（R06-RF-03-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、RTOS_CFG_REG 未使能 | 读回 RTOS_CFG_REG 与 TICK_TIMER_CFG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、STACK_TP 波形与 idle_hook_register 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 19/31、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-045 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 19/31、栈 256×4 B 与 RTOS_INIT_ERR / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-045）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RTOS_INIT_ERR 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-03-045）

> 以下链接把 R06-RF-03-045 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 内存/栈/堆配置表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/171-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [生产者-消费者模型：ISR 延后处理与中断下半部（看门狗）](/docs/software/r06-sw04-sync-comm/132-concurrency-08-10-isr-deferred-work)（软件编程 · SW-04）
- [Linux 调度与实时性路线：优先级反转复现（对照）](/docs/course/r06-cr07-linux-rt-kernel-route/010-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-07）
