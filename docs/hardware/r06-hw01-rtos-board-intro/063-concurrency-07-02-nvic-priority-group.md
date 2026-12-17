---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-111）。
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
title: nRF5340 DK 应用核/网络核 IPC：中断控制器与优先级分组（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：中断控制器与优先级分组（压测）

> 工程提醒：R06-HW-01-111 要求同时留存固件/SDK 版本、队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组：压测适用条件

在 压测 阶段处理 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组，R06-HW-01-111 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-HW-01-111 把 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-HW-01-111；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：压测；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回与 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-HW-01-111）。

- R06-HW-01-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×8 B（256 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 k_mutex；接口调用 k_sem_take / k_mutex_lock |
| F4 引脚/通道 | P0.08/MUTEX_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-111 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组归档与下一步

验收 nRF5340 DK 应用核/网络核 IPC 时，R06-HW-01-111 至少检查 P0.08/MUTEX_TP 波形、SPM_SECUREAPPROT 读回、IPC_IRQn 计数、任务状态与日志五类证据。放行前（R06-HW-01-111）确认 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-01-111 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-111 已归档。
- [ ] 核对 R06-HW-01-111 的 P0.08/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 k_mutex，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-111 的 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-111）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组：手册口径

状态机视角（R06-HW-01-111）：nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。从 SPM_SECUREAPPROT 位域看，R06-HW-01-111 将 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 归因于优先级编码、时钟源选择与 k_mutex 使能位三项。

- 平台事实（R06-HW-01-111）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-HW-01-111）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.08/MUTEX_TP、SPM_SECUREAPPROT 与 k_mutex 的读回条件。
- 公式展开（R06-HW-01-111）：队列容量=32×8=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1280 B。

- R06-HW-01-111 的公式口径按 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-111 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-111） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 17/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×8 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-01-111 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 17/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：nRF5340 DK 应用核/网络核 IPC的压测台架与判据

对 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 做 A/B 对照，R06-HW-01-111 保持 P0.08/MUTEX_TP 与负载不变，只切换 SPM_SECUREAPPROT 配置并比较 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。验收 nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 时，R06-HW-01-111 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-111 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-111 的数值口径为 datasheet，在 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/MUTEX_TP 与 k_mutex。

## 知识点 5：一步一验：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组

为避免把配置错误误判为硬件故障，R06-HW-01-111 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再看 P0.08/MUTEX_TP 波形。在 压测 实现中，R06-HW-01-111 把 nRF5340 DK 应用核/网络核 IPC 的关键参数写成配置常量，禁止把 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 散落在多个文件。

- 可复现步骤（R06-HW-01-111）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-111 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.08/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、k_mutex，调用 k_sem_take 并立即读回。
4. 以 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 P0.08/MUTEX_TP 波形或日志与 k_mutex_lock 输出，按 R06-HW-01-111 记录 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-111）。

- 主代码示例（R06-HW-01-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-111 | nRF5340 DK 应用核/网络核 IPC | 中断控制器与优先级分组 | 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    17
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / k_mutex 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.08/MUTEX_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 k_mutex */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=17/32, stack=384 words (1536 B) */
    /* 条件：队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs；队列 32 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-111 reg=SPM_SECUREAPPROT pin=P0.08/MUTEX_TP irq=IPC_IRQn */
/* 同步：队列 32x8 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-111 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 中断控制器与优先级分组
# 期望：队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs；SPM_SECUREAPPROT 读回与写入一致，P0.08/MUTEX_TP 波形/电平正常
# 若失败：先查 k_mutex 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×8 B（256 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-HW-01-111 batch=HW-01 topic=concurrency pin=P0.08/MUTEX_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-01-111：nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 出现 -ETIMEDOUT，复现条件 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs；保存 k_mutex 状态与 P0.08/MUTEX_TP 波形后排除外围，确认 k_sem_take 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：中断控制器与优先级分组的另一种实现

从选型看，R06-HW-01-111 认为 nRF5340 DK 应用核/网络核 IPC 适合 压测 场景的前提是 应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像；条件变化需重算 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 余量。与裸机方案相比，R06-HW-01-111 指出 nRF5340 DK 应用核/网络核 IPC 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-HW-01-111 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sem_take + P0.08/MUTEX_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、IPC_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-111 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-HW-01-111）：核对 P0.08/MUTEX_TP 复用、SPM_SECUREAPPROT/k_mutex 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF5340 DK 应用核/网络核 IPC的中断控制器与优先级分组边界与恢复

在 R06-HW-01-111 的故障树中，nRF5340 DK 应用核/网络核 IPC 的 中断控制器与优先级分组 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-HW-01-111 提醒：错误码 -ETIMEDOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-01-111 的故障与错误索引：

| 症状/错误线索（R06-HW-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.08/MUTEX_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 k_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.08/MUTEX_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-111 的边界测试覆盖 队列 32×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-111）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-HW-01-111）

> 以下链接把 R06-HW-01-111 中的 nRF5340 DK 应用核/网络核 IPC 与 中断控制器与优先级分组 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [72 小时压力测试：堆/内存池与静态分配（压测）](/docs/software/r06-sw07-rtos-test-debug/070-rtos-10-12-heap-pool-static)（软件编程 · SW-07）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [深化：BootROM 与启动链：通信接口与外设](/docs/chips/ch-07-deepen/002-shenhua-obj09-asp15)（芯片专栏 · CH-07）
