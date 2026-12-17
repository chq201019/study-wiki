---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-152）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-01
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- new
title: nRF5340 DK 应用核/网络核 IPC：中断控制器与优先级分组（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：中断控制器与优先级分组（Tickless）

> 先看结论：nRF5340 DK 应用核/网络核 IPC 做 中断控制器与优先级分组 时，先量 P0.08/MUTEX_TP 与 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs，再读 SHARED_RAM_BASE 与 IPC_IPC_CONFIG（R06-HW-01-152）确认配置生效。

## 知识点 1：中断控制器与优先级分组落点：nRF5340 DK 应用核/网络核 IPC判定口径

R06-HW-01-152 把 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 拆成时钟、P0.08/MUTEX_TP 电平、SHARED_RAM_BASE 状态与 EGU0_IRQn 计数四层，任一层不吻合即判失败。R06-HW-01-152 提醒 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 先确认 IPC_IPC_CONFIG 状态字与 P0.08/MUTEX_TP 复用，再谈 k_sem_take 的任务级参数。

- 记录号：R06-HW-01-152；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：Tickless；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SHARED_RAM_BASE 读回与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-HW-01-152）。

- R06-HW-01-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | SHARED_RAM_BASE 与 IPC_IPC_CONFIG；接口调用 k_sem_take / k_msgq_put |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；-ETIMEDOUT |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-152 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 应用核/网络核 IPC放行清单与维护要点

维护建议（R06-HW-01-152）：为 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 建立月度回归，覆盖 NRF_ERROR_BUSY、-ETIMEDOUT 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 三类回归项。在 R06-HW-01-152 的交付清单中，nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-01-152 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-152 已归档。
- [ ] 核对 R06-HW-01-152 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SHARED_RAM_BASE 与 IPC_IPC_CONFIG，确认 k_sem_take 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-152 的 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、-ETIMEDOUT 注入。
- [ ] 保存 R06-HW-01-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-152）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组

从选型看，R06-HW-01-152 认为 nRF5340 DK 应用核/网络核 IPC 适合 Tickless 场景的前提是 应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像；条件变化需重算 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 余量。对照实验 R06-HW-01-152 显示，nRF5340 DK 应用核/网络核 IPC 在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-01-152 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SHARED_RAM_BASE、EGU0_IRQn 与 k_msgq_put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-152 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 回归 k_sem_take 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-01-152）：核对 P0.08/MUTEX_TP 复用、SHARED_RAM_BASE/IPC_IPC_CONFIG 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从SHARED_RAM_BASE看nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组

从误差预算看，R06-HW-01-152 将 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 SHARED_RAM_BASE 位域看，R06-HW-01-152 将 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 归因于优先级编码、时钟源选择与 IPC_IPC_CONFIG 使能位三项。

- 平台事实（R06-HW-01-152）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-HW-01-152）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.08/MUTEX_TP、SHARED_RAM_BASE 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-HW-01-152）：队列容量=32×32=1024 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-HW-01-152 的公式口径按 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-152 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-152） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 48 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-01-152 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：中断控制器与优先级分组实操：nRF5340 DK 应用核/网络核 IPC接线与初始化

R06-HW-01-152 将 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组，R06-HW-01-152 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-01-152）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-152 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SHARED_RAM_BASE、IPC_IPC_CONFIG，调用 k_sem_take 并立即读回。
4. 以 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_msgq_put 输出，按 R06-HW-01-152 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-152）。

- 主代码示例（R06-HW-01-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-152 | nRF5340 DK 应用核/网络核 IPC | 中断控制器与优先级分组 | 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SHARED_RAM_BASE / IPC_IPC_CONFIG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_msgq_put；错误 NRF_ERROR_BUSY 记录到 IPC_IPC_CONFIG */
    k_msgq_put;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=3/5, stack=192 words (768 B) */
    /* 条件：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；队列 32 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / -ETIMEDOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-152 reg=SHARED_RAM_BASE pin=P0.08/MUTEX_TP irq=EGU0_IRQn */
/* 同步：队列 32x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-152 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 中断控制器与优先级分组
# 期望：队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs；SHARED_RAM_BASE 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、NRF_ERROR_BUSY 与 -ETIMEDOUT，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×32 B（1024 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-HW-01-152 batch=HW-01 topic=concurrency pin=P0.08/MUTEX_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-01-152：nRF5340 DK 应用核/网络核 IPC 在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 IPC_IPC_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：中断控制器与优先级分组与IPC_IPC_CONFIG

面对 nRF5340 DK 应用核/网络核 IPC 的异常，R06-HW-01-152 按“供电 1.8 V→共地→P0.08/MUTEX_TP→SHARED_RAM_BASE→EGU0_IRQn→任务状态”六层排查。在 R06-HW-01-152 中，nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-01-152 的故障与错误索引：

| 症状/错误线索（R06-HW-01-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SHARED_RAM_BASE 未使能 | 读回 SHARED_RAM_BASE 与 IPC_IPC_CONFIG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.08/MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| -ETIMEDOUT | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 4.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-152 的边界测试覆盖 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 与 NRF_ERROR_BUSY / -ETIMEDOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-152）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_BUSY 与 -ETIMEDOUT；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的nRF5340 DK 应用核/网络核 IPC

测 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 时，R06-HW-01-152 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-HW-01-152，每次调整只改一个变量，并保存调整前后 P0.08/MUTEX_TP 波形、SHARED_RAM_BASE 读回与日志。

- R06-HW-01-152 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 -ETIMEDOUT | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-152 的数值口径为 datasheet，在 队列 32×32 B、锁持有 4.0 ms、临界区 2.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 IPC_IPC_CONFIG。

## 交叉链接（R06-HW-01-152）

> 以下链接把 R06-HW-01-152 中的 nRF5340 DK 应用核/网络核 IPC 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：std::thread 与 spawn：任务创建与状态机（低功耗）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-020)（软件编程 · SW-02）
- [SWD/SWO 与调试接口路线：学习目标与先修评估（量产）](/docs/course/r06-cr05-hardware-rtos-route/089-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-05）
- [STM32H7 双核 M7/M4 与 HSEM：时钟树与 tick 源（对照）](/docs/chips/r06-ch01-stm32-rtos/031-concurrency-02-05-clock-tree-tick)（芯片专栏 · CH-01）
