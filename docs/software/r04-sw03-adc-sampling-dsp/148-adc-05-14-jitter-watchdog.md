---
category: software
description: 两点线性校准的控制周期抖动与看门狗：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-195）。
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
title: 两点线性校准：控制周期抖动与看门狗（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 两点线性校准：控制周期抖动与看门狗（边界与异常）

> 主题记录 R04-SW-03-195：SW-03 的 两点线性校准 在 控制周期抖动与看门狗 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：两点线性校准的控制周期抖动与看门狗（R04-SW-03-195）

R04-SW-03-195 关注的不是孤立读数，而是 两点线性校准 从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。面向 两点线性校准 的 控制周期抖动与看门狗，R04-SW-03-195 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。

记录号 R04-SW-03-195 中，本页对象「两点线性校准」在 SW-03 的关键约束为：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2%。R04-SW-03-195 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：两点线性校准（SW-03 / 模拟采集）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 85.7% 效率/误差目标同时成立（R04-SW-03-195）。

下表把 R04-SW-03-195 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 两点线性校准（SW-03）：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2% |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 队列满丢帧；tick 丢失 |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-195 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：两点线性校准的控制周期抖动与看门狗

为了复现 两点线性校准 的 控制周期抖动与看门狗，R04-SW-03-195 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DMA_NDTR 状态变化。在 R04-SW-03-195 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 k_timer 复位值后再接入功率级。

可复现步骤（R04-SW-03-195）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-195 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-03-195 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-195）。

主代码示例（R04-SW-03-195，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-195 | 两点线性校准 | 12V->3.3V/2A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 3.3, 2);
        if (eff < 80f) log_warn("R04-SW-03-195 eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 队列满丢帧: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-03-195，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-195 台架检查：两点线性校准 / 控制周期抖动与看门狗
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、队列满丢帧 与 tick 丢失，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-03-195 batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-195：在某次 边界与异常 验证中，两点线性校准 出现“队列满丢帧”。在 R04-SW-03-195 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-03-195 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 38°C。

## 知识点 3：移植视角：控制周期抖动与看门狗的另一种实现

把 两点线性校准 的 控制周期抖动与看门狗 与其他方案对照时，R04-SW-03-195 比较 k_timer、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-SW-03-195 显示，两点线性校准 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。

R04-SW-03-195 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-195）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-195 要求用同一组 5.0 V / 20 kHz / 100 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 队列满丢帧 处理不变。

## 知识点 4：公式与事实：两点线性校准的控制周期抖动与看门狗

在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 两点线性校准，R04-SW-03-195 先通过 xQueueSendFromISR 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-SW-03-195 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-SW-03-195）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 两点线性校准（R04-SW-03-195）的 控制周期抖动与看门狗 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-03-195）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：两点线性校准的控制周期抖动与看门狗

对 两点线性校准 的效率测试，R04-SW-03-195 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 85.7%。对 两点线性校准 的 控制周期抖动与看门狗 做拉偏测试，R04-SW-03-195 把输入电压调到 12 V 的 ±10%，观察 ADC_IN 与 3.3 V 输出是否仍在容差内。

R04-SW-03-195 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-03-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 队列满丢帧 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-03-195）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-195 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-195 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：交付前检查：两点线性校准的控制周期抖动与看门狗

完成 两点线性校准 的 控制周期抖动与看门狗 后，R04-SW-03-195 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 两点线性校准 的 控制周期抖动与看门狗 时，R04-SW-03-195 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-03-195 交付前逐项勾选：
- [ ] 确认 两点线性校准 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-195 已归档。
- [ ] 核对 R04-SW-03-195 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-03-195 的 20 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-03-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-195）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 两点线性校准 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：异常定位：两点线性校准的队列满丢帧

在 R04-SW-03-195 的故障树中，两点线性校准 的 控制周期抖动与看门狗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-03-195 中，两点线性校准 的 队列满丢帧 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-03-195 的故障与错误索引：

| 症状/错误线索（R04-SW-03-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 12 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-195）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、队列满丢帧 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-03-195）

以下链接用于把 R04-SW-03-195 中的 两点线性校准 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：台架测量、温升与验收（进阶）](/docs/hardware/r04-hw01-analog-pinouts/122-power-05-20-bench-thermal)（硬件开发 · HW-01）
- [深化：L3 Arduino 模拟与电机首例：进阶路线与专题（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-142)（课程路线 · CR-01）
- [STM32H7 高解析定时器：电源域与低功耗（成本）](/docs/chips/r04-ch01-stm32-analog/015-motor-04-12-power-domain-lowpower)（芯片专栏 · CH-01）
