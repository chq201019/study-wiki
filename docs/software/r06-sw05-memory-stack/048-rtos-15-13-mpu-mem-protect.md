---
category: software
description: 栈填充诊断实验的MPU 与内存保护：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-091）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/mpu
- mpu
- topic/trace
- trace
- topic/safety
- safety
- platform/rtos
- new
title: 栈填充诊断实验：MPU 与内存保护（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈填充诊断实验：MPU 与内存保护（跟踪）

> 工程提醒：R06-SW-05-091 要求同时留存固件/SDK 版本、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：边界先行：栈填充诊断实验的MPU 与内存保护（R06-SW-05-091）

对 栈填充诊断实验 的 MPU 与内存保护，R06-SW-05-091 先把 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。对 栈填充诊断实验 做 MPU 与内存保护 时，R06-SW-05-091 要求记录对象型号、configTOTAL_HEAP_SIZE 复位值、WDT_TP 外围电路与 跟踪 条件。

- 记录号：R06-SW-05-091；对象：栈填充诊断实验（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-SW-05-091）。

- R06-SW-05-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈填充诊断实验（SW-05）：填充栈 0xA5，运行 1 小时后读水位 64 words，剩余 192 words |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE；接口调用 vTaskDelay / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-091 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：栈填充诊断实验原理：MPU 与内存保护与configUSE_TICKLESS_IDLE

在 跟踪 场景，R06-SW-05-091 把 栈填充诊断实验 的 MPU 与内存保护 与温度、供电波动联系起来，预留 20% 以上时序余量。从手册视角，栈填充诊断实验 的 MPU 与内存保护 对应 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE 与 SysTick_Handler 三组资源，R06-SW-05-091 逐项核对位域与复位值。

- 平台事实（R06-SW-05-091）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-091）：栈填充诊断实验 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-05-091）：看门狗余量=500−125=375 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B。

- R06-SW-05-091 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-091 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-091） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-05-091 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/32，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：栈填充诊断实验与相邻方案对照

对 栈填充诊断实验 的 MPU 与内存保护，R06-SW-05-091 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 栈填充诊断实验 时，R06-SW-05-091 先对齐时钟/优先级与接口电平，再迁移 vTaskDelay 调用。

- R06-SW-05-091 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-091 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-091）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/configUSE_TICKLESS_IDLE 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：栈填充诊断实验的跟踪证据链与复盘（R06-SW-05-091）

归档 栈填充诊断实验 的 MPU 与内存保护 时，R06-SW-05-091 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 栈填充诊断实验 的 MPU 与内存保护 签署验收时，R06-SW-05-091 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-05-091 交付前逐项勾选：
- [ ] 确认 栈填充诊断实验 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-091 已归档。
- [ ] 核对 R06-SW-05-091 的 WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-091 的 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-05-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-091）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈填充诊断实验 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：栈填充诊断实验的MPU 与内存保护边界与恢复

对 栈填充诊断实验 的偶发失败，R06-SW-05-091 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-05-091 的排错记录里，栈填充诊断实验 的 MPU 与内存保护 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-05-091 的故障与错误索引：

| 症状/错误线索（R06-SW-05-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 configUSE_TICKLESS_IDLE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-091 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-091）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：栈填充诊断实验的MPU 与内存保护实测与复核（R06-SW-05-091）

对 栈填充诊断实验 的延迟测试，R06-SW-05-091 以 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-05-091 中，栈填充诊断实验 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-05-091 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-091 的数值口径为 calculated，在 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 configUSE_TICKLESS_IDLE。

## 知识点 7：栈填充诊断实验的跟踪实现与代码

在 R06-SW-05-091 的 跟踪 版本里，参数按 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。执行 栈填充诊断实验 的 MPU 与内存保护 时，R06-SW-05-091 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-05-091）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-091 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE，调用 vTaskDelay 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-05-091 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-091）。

- 主代码示例（R06-SW-05-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-091 | 栈填充诊断实验 | MPU 与内存保护 | 看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    21
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / configUSE_TICKLESS_IDLE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDT_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configUSE_TICKLESS_IDLE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=21/32, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-091 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=SysTick_Handler */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-091 台架/跟踪检查：栈填充诊断实验 / MPU 与内存保护
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-SW-05-091 batch=SW-05 topic=rtos pin=WDT_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-05-091：栈填充诊断实验 的 跟踪 版本首次运行报 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；检查发现 WDT_TP 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 xTaskGetTickCount→vTaskDelay 修正并复测。

## 交叉链接（R06-SW-05-091）

> 以下链接把 R06-SW-05-091 中的 栈填充诊断实验 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：硬件故障与复位根因定位（量产）](/docs/hardware/r06-hw05-dma-bus-cache/133-concurrency-03-20-fault-reset-rootcause)（硬件开发 · HW-05）
- [深化：l5 无线级并发协议栈专题：中英术语与文档阅读（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-122)（课程路线 · CR-01）
- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
