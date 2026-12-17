---
category: software
description: 采样率与混叠的RTOS 任务与中断分层：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-065）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 采样率与混叠：RTOS 任务与中断分层（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 采样率与混叠：RTOS 任务与中断分层（量产）

> 结论先行：R04-SW-03-065 面向 **采样率与混叠** 的 **RTOS 任务与中断分层**，在 FreeRTOS V11 / Zephyr 4.0 实时控制 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：采样率与混叠与RTOS 任务与中断分层

围绕 采样率与混叠 的 RTOS 任务与中断分层，R04-SW-03-065 把验收条件固定为：fs=10 kSPS 时 Nyquist 为 5 kHz；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。对 采样率与混叠 做 RTOS 任务与中断分层 时，R04-SW-03-065 要求记录对象型号、DMA_NDTR 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-03-065 中，本页对象「采样率与混叠」在 SW-03 的关键约束为：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡。R04-SW-03-065 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：采样率与混叠（SW-03 / 模拟采集）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 85.1% 效率/误差目标同时成立（R04-SW-03-065）。

下表把 R04-SW-03-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样率与混叠（SW-03）：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 20 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 队列满丢帧；互斥锁死锁 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 50.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-065 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：采样率与混叠的RTOS 任务与中断分层：期望值、容差与实测位

检查 采样率与混叠 的 RTOS 任务与中断分层 时，R04-SW-03-065 用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 采样率与混叠 的效率测试，R04-SW-03-065 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/3 A 时，目标效率不低于 85.1%。

R04-SW-03-065 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-03-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 16× | 周期 50.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 队列满丢帧 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-03-065）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-065 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：采样率与混叠验收清单与归档

最后检查 采样率与混叠 的跨栏目链接与资料来源，R04-SW-03-065 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 采样率与混叠 的 RTOS 任务与中断分层 后，R04-SW-03-065 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-03-065 交付前逐项勾选：
- [ ] 确认 采样率与混叠 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-065 已归档。
- [ ] 核对 R04-SW-03-065 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 k_timer_start 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-03-065 的 1 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-03-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-065）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 采样率与混叠 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：采样率与混叠的量产版本差异与兼容

从选型看，R04-SW-03-065 认为 采样率与混叠 适合 量产 场景的前提是 fs=10 kSPS 时 Nyquist 为 5 kHz；若条件变化，需重新核算 20 mV 与 23°C 余量。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 采样率与混叠 时，R04-SW-03-065 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。

R04-SW-03-065 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、TIM2_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-065）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-065 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 队列满丢帧 处理不变。

## 知识点 5：从DMA_NDTR看采样率与混叠的RTOS 任务与中断分层

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-03-065 中检查 采样率与混叠 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。对于 采样率与混叠，R04-SW-03-065 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-03-065）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 采样率与混叠（R04-SW-03-065）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-03-065）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：采样率与混叠的RTOS 任务与中断分层边界与恢复

在 R04-SW-03-065 中，采样率与混叠 的 队列满丢帧 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-SW-03-065 的排错记录里，采样率与混叠 的 RTOS 任务与中断分层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-03-065 的故障与错误索引：

| 症状/错误线索（R04-SW-03-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-065）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、队列满丢帧 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 7：从DMA_NDTR到k_timer_start：采样率与混叠配置

R04-SW-03-065 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 采样率与混叠 的 RTOS 任务与中断分层，R04-SW-03-065 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-03-065）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-065 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-03-065 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-065）。

主代码示例（R04-SW-03-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-065 | 采样率与混叠 | 24V->3.3V/3A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 3.3, 3);
        if (eff < 80f) log_warn("R04-SW-03-065 eff=%.1f", eff);
        if (temp_c() > 85) {
            pwm_stop(); /* 队列满丢帧: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-03-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-065 台架检查：采样率与混叠 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、队列满丢帧 与 互斥锁死锁，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-03-065 batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-065：在某次 量产 验证中，采样率与混叠 出现“队列满丢帧”。在 R04-SW-03-065 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-03-065 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 23°C。

## 交叉链接（R04-SW-03-065）

以下链接用于把 R04-SW-03-065 中的 采样率与混叠 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EMI 屏蔽与隔离：台架测量、温升与验收（对照）](/docs/hardware/r04-hw06-sensor-analog/059-power-13-20-bench-thermal)（硬件开发 · HW-06）
- [ADC 采样阶段：中英术语对照（热设计）](/docs/course/r04-cr04-embedded-analog-route/007-power-01-15-bilingual-terms)（课程路线 · CR-04）
- [深化：Pico 2 W 无线电源差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-014)（芯片专栏 · CH-03）
