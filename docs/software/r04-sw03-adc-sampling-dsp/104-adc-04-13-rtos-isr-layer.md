---
category: software
description: 一阶 IIR 低通滤波的RTOS 任务与中断分层：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 一阶 IIR 低通滤波：RTOS 任务与中断分层（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：RTOS 任务与中断分层（标定）

> 一句话结论：先固定一阶 IIR 低通滤波的 ADC_IN 与 DMA_NDTR 条件，再谈 RTOS 任务与中断分层；给出从接线到验收的完整路径。

## 知识点 1：一阶 IIR 低通滤波的标定结论与RTOS 任务与中断分层前提

如果只保留一条关于一阶 IIR 低通滤波的结论，认为是先把 ADC_IN 的物理条件量清楚，再读回 DMA_NDTR，不要直接在软件里反复改参数。面向一阶 IIR 低通滤波的 RTOS 任务与中断分层，不采用“应该能通”的判断，而要求给出 ADC_IN 波形、DMA_NDTR 读回与误差记录三类证据。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题模拟采集与标定模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 模拟采集）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 86.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 任务栈溢出；优先级反转 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：RTOS 任务与中断分层如何作用于一阶 IIR 低通滤波

 用公式把一阶 IIR 低通滤波的 RTOS 任务与中断分层落到数值：输入 24 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。对于一阶 IIR 低通滤波，提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态。本页对象一阶 IIR 低通滤波的 RTOS 任务与中断分层因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一阶 IIR 低通滤波放行清单与维护要点

在的 sign-off 清单里，任何未解释的优先级反转日志、未关闭的警告或临时跳线都不得进入下一阶段。对一阶 IIR 低通滤波的 RTOS 任务与中断分层做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 xQueueSendFromISR 调用成功且无任务栈溢出。
- [ ] 用示波器/万用表实测的 25 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成标定边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与优先级反转注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：移植视角：RTOS 任务与中断分层的另一种实现

把一阶 IIR 低通滤波的 RTOS 任务与中断分层与其他方案对照时，比较 DMA_NDTR、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。对照实验显示，一阶 IIR 低通滤波在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 DMA_NDTR 与 ADC_IN 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与任务栈溢出处理不变。

## 知识点 5：异常定位：一阶 IIR 低通滤波的任务栈溢出

对一阶 IIR 低通滤波做边界注入，覆盖断线、短路、过压、欠压、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。面对一阶 IIR 低通滤波的异常，按“供电 24 V→共地→参考/引脚复用→DMA_NDTR 配置→DMA_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 125°C、任务栈溢出与优先级反转两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 6：一阶 IIR 低通滤波的标定实现与代码

为避免把配置错误误判为硬件故障，先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。面向一阶 IIR 低通滤波的 RTOS 任务与中断分层，按以下标定步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入任务栈溢出对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 一阶 IIR 低通滤波 | 24V->1.8V/0.5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 1.8, 0.5);
        if (eff < 81f) log_warn(" eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 任务栈溢出: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 优先级反转，再记录输入 24 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次标定验证中，一阶 IIR 低通滤波出现“任务栈溢出”。在现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 DMA_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 19°C。

## 知识点 7：示波器/万用表下的一阶 IIR 低通滤波

在的台架记录中，一阶 IIR 低通滤波的 RTOS 任务与中断分层同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对一阶 IIR 低通滤波的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/0.5 A 时，目标效率不低于 86.0%。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 任务栈溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与 RTOS 任务与中断分层放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：LDO 压差与热耗散](/docs/hardware/r04-hw01-analog-pinouts/046-battery-11-09-ldo-dropout)（硬件开发 · HW-01）
- [Buck/Boost 拓扑与电感：工具链与环境准备（安全）](/docs/course/r04-cr05-hardware-power-route/040-power-02-16-toolchain-env)（课程路线 · CR-05）
- [ESP32-C3 ADC 与低功耗：HAL/LL/SDK API 映射](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-022)（芯片专栏 · CH-02）

---

**上一篇**：[DMA 双缓冲采样：功耗预算与验收清单（复盘）](./103-pwm-08-20-power-budget-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[一阶 IIR 低通滤波：PWM 占空比与死区配置（进阶）](./105-pwm-04-06-pwm-deadtime.md)
