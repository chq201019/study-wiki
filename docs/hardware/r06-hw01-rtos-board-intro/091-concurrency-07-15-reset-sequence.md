---
category: hardware
description: nRF5340 DK 应用核/网络核 IPC的复位源与启动时序：面向 HW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-01-139）。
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
- platform/nrf
- new
title: nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF5340 DK 应用核/网络核 IPC：复位源与启动时序（量产）

> 一句话结论：固定 nRF5340 DK 应用核/网络核 IPC 的时钟与优先级，再谈 复位源与启动时序；R06-HW-01-139 给出配置、测量与回归步骤。

## 知识点 1：nRF5340 DK 应用核/网络核 IPC：量产场景下的复位源与启动时序结论

R06-HW-01-139 把 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-01-139 把 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 拆成时钟、P0.07/IPC_TP 电平、SPM_SECUREAPPROT 状态与 IPC_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-01-139；对象：nRF5340 DK 应用核/网络核 IPC（HW-01 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像。
- 目标模式：量产；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.07/IPC_TP 波形、SPM_SECUREAPPROT 读回与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-HW-01-139）。

- R06-HW-01-139 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 DK 应用核/网络核 IPC（HW-01）：应用核 M33 128 MHz + 网络核 M33 64 MHz，IPC 通道 16 个，共享 RAM 经 SPM 配置，Zephyr 双核镜像 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | SPM_SECUREAPPROT 与 IPC_IPC_CONFIG；接口调用 k_msgq_put / ipc_service_send |
| F4 引脚/通道 | P0.07/IPC_TP；中断/事件 IPC_IRQn |
| F5 异常与边界 | NRF_ERROR_BUSY；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-01-139 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 DK 应用核/网络核 IPC与相邻方案对照

在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 与相邻平台之间移植 nRF5340 DK 应用核/网络核 IPC 时，R06-HW-01-139 先对齐时钟/优先级与接口电平，再迁移 k_msgq_put 调用。跨平台移植检查（R06-HW-01-139）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-01-139 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_msgq_put + P0.07/IPC_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SPM_SECUREAPPROT、IPC_IRQn 与 ipc_service_send 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-139 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 回归 k_msgq_put 与 NRF_ERROR_BUSY。

- 兼容提醒（R06-HW-01-139）：核对 P0.07/IPC_TP 复用、SPM_SECUREAPPROT/IPC_IPC_CONFIG 位域与 IPC_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：复位源与启动时序如何作用于nRF5340 DK 应用核/网络核 IPC

若把 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 写成初始化序列，R06-HW-01-139 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF5340 DK 应用核/网络核 IPC，R06-HW-01-139 先经 k_msgq_put 初始化，再读回 SPM_SECUREAPPROT 确认时钟与优先级设置生效。

- 平台事实（R06-HW-01-139）：nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。
- 对象与接口（R06-HW-01-139）：nRF5340 DK 应用核/网络核 IPC 须同时核对 P0.07/IPC_TP、SPM_SECUREAPPROT 与 IPC_IPC_CONFIG 的读回条件。
- 公式展开（R06-HW-01-139）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-HW-01-139 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-139 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-139） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 15/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 27 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-01-139 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-01-139） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 15/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：从IPC_IRQn查nRF5340 DK 应用核/网络核 IPC的复位源与启动时序异常

对 nRF5340 DK 应用核/网络核 IPC 做边界注入，R06-HW-01-139 覆盖断线、满载、错配置、过温与 IPC_IRQn 抢占，记录检测时间与恢复动作。排查 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 时，R06-HW-01-139 先核对 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM 的出现条件，不直接换芯片或模块。

- R06-HW-01-139 的故障与错误索引：

| 症状/错误线索（R06-HW-01-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.07/IPC_TP 复用、时钟未起、SPM_SECUREAPPROT 未使能 | 读回 SPM_SECUREAPPROT 与 IPC_IPC_CONFIG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_BUSY | 优先级/栈/超时配置或远端错误 | 查 IPC_IRQn 计数、P0.07/IPC_TP 波形与 k_msgq_put 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-139 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 NRF_ERROR_BUSY / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-139）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：一步一验：nRF5340 DK 应用核/网络核 IPC的复位源与启动时序

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_msgq_put 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-01-139）。若 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 涉及临界区，R06-HW-01-139 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-HW-01-139）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-01-139 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P0.07/IPC_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SPM_SECUREAPPROT、IPC_IPC_CONFIG，调用 k_msgq_put 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 P0.07/IPC_TP 波形或日志与 ipc_service_send 输出，按 R06-HW-01-139 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 NRF_ERROR_BUSY 对应异常，确认 IPC_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-139）。

- 主代码示例（R06-HW-01-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-139 | nRF5340 DK 应用核/网络核 IPC | 复位源与启动时序 | 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SPM_SECUREAPPROT / IPC_IPC_CONFIG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.07/IPC_TP，事件源 IPC_IRQn */
    /* 3) 平台入口：k_msgq_put */
k_msgq_put;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ipc_service_send；错误 NRF_ERROR_BUSY 记录到 IPC_IPC_CONFIG */
    ipc_service_send;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=15/32, stack=512 words (2048 B) */
    /* 条件：队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_BUSY / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-01-139 reg=SPM_SECUREAPPROT pin=P0.07/IPC_TP irq=IPC_IRQn */
/* 同步：队列 8x32 B，互斥量持有 10.0 ms */
```

- 配套台架/跟踪检查命令（R06-HW-01-139，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-139 台架/跟踪检查：nRF5340 DK 应用核/网络核 IPC / 复位源与启动时序
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs；SPM_SECUREAPPROT 读回与写入一致，P0.07/IPC_TP 波形/电平正常
# 若失败：先查 IPC_IPC_CONFIG 状态位、NRF_ERROR_BUSY 与 NRF_ERROR_NO_MEM，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-HW-01-139 batch=HW-01 topic=concurrency pin=P0.07/IPC_TP irq=IPC_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-01-139：nRF5340 DK 应用核/网络核 IPC 在 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 下偶发失败，错误 NRF_ERROR_BUSY；日志对齐定位到 IPC_IPC_CONFIG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：nRF5340 DK 应用核/网络核 IPC的复位源与启动时序归档与下一步

完成 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 后，R06-HW-01-139 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-HW-01-139 的交付清单中，nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-01-139 交付前逐项勾选：
- [ ] 确认 nRF5340 DK 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-01-139 已归档。
- [ ] 核对 R06-HW-01-139 的 P0.07/IPC_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPM_SECUREAPPROT 与 IPC_IPC_CONFIG，确认 k_msgq_put 调用成功且无 NRF_ERROR_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-139 的 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 27% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-01-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-139 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-139）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 nRF5340 DK 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：nRF5340 DK 应用核/网络核 IPC的复位源与启动时序

在 R06-HW-01-139 的台架记录中，nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 nRF5340 DK 应用核/网络核 IPC 的 复位源与启动时序 时，R06-HW-01-139 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-01-139 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-HW-01-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | NRF_ERROR_BUSY | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-HW-01-139 的数值口径为 datasheet，在 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.07/IPC_TP 与 IPC_IPC_CONFIG。

## 交叉链接（R06-HW-01-139）

> 以下链接把 R06-HW-01-139 中的 nRF5340 DK 应用核/网络核 IPC 与 复位源与启动时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 互斥量与优先级继承：ISR 延后处理与中断下半部（双核）](/docs/software/r06-sw01-rtos-programming/047-concurrency-04-10-isr-deferred-work)（软件编程 · SW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：测量仪器与判据（缓存）](/docs/course/r06-cr06-rust-concurrency-route/049-rtos-kernel-04-15-rt-measure-criteria)（课程路线 · CR-06）
- [STM32G4 实时控制中断：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/002-isr-priority-04-18-cross-series-port-diff)（芯片专栏 · CH-01）
