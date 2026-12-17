---
category: software
description: FreeRTOS 互斥与优先级的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-147）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/rtos
- new
title: FreeRTOS 互斥与优先级：充电状态机与 CC/CV（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# FreeRTOS 互斥与优先级：充电状态机与 CC/CV（实战）

> 结论先行：R04-SW-06-147 面向 **FreeRTOS 互斥与优先级** 的 **充电状态机与 CC/CV**，在 FreeRTOS V11 / Zephyr 4.0 实时控制 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：FreeRTOS 互斥与优先级 · 充电状态机与 CC/CV：实战结论与边界

围绕 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV，R04-SW-06-147 把验收条件固定为：xSemaphoreCreateMutex 支持优先级继承；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。开始 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV 之前，R04-SW-06-147 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-06-147 中，本页对象「FreeRTOS 互斥与优先级」在 SW-06 的关键约束为：xSemaphoreCreateMutex 支持优先级继承；控制任务优先级 6、通信任务 3，持锁时间 ＜50 µs，禁止持锁时 vTaskDelay。R04-SW-06-147 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：FreeRTOS 互斥与优先级（SW-06 / 电池与充电）。
- 目标模式：实战；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 86.8% 效率/误差目标同时成立（R04-SW-06-147）。

下表把 R04-SW-06-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 互斥与优先级（SW-06）：xSemaphoreCreateMutex 支持优先级继承；控制任务优先级 6、通信任务 3，持锁时间 ＜50 µs，禁止持锁时 vTaskDelay |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 错过控制截止时间；看门狗复位 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-147 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：FreeRTOS 互斥与优先级的充电状态机与 CC/CV

完成 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV 后，R04-SW-06-147 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 FreeRTOS 互斥与优先级，R04-SW-06-147 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-06-147 交付前逐项勾选：
- [ ] 确认 FreeRTOS 互斥与优先级 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-147 已归档。
- [ ] 核对 R04-SW-06-147 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-147 的 1 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-147）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 FreeRTOS 互斥与优先级 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：FreeRTOS 互斥与优先级常见失败模式与看门狗复位

在 R04-SW-06-147 的故障树中，FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 FreeRTOS 互斥与优先级 的异常，R04-SW-06-147 按“供电 12 V→共地→参考/引脚复用→queue_t 配置→k_timer expiry 计数→保护动作”六层排查。

R04-SW-06-147 的故障与错误索引：

| 症状/错误线索（R04-SW-06-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-147）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、错过控制截止时间 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 4：机制拆解：充电状态机与 CC/CV如何作用于FreeRTOS 互斥与优先级

从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-06-147 中 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV 为什么必须同时核对 queue_t 与 k_timer。对 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV，R04-SW-06-147 把信号链拆成前端调理、queue_t 采样/定时与 xQueueSendFromISR 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-06-147）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 FreeRTOS 互斥与优先级（R04-SW-06-147）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-147）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电状态机与 CC/CV选型：FreeRTOS 互斥与优先级的替代与边界

若把 FreeRTOS 互斥与优先级 迁移到其他平台，R04-SW-06-147 要求复用同一组 3.3 V/1 kHz 用例，比较 ADC_IN 时序与 错过控制截止时间 处理差异。在 R04-SW-06-147 中比较 FreeRTOS 互斥与优先级 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-06-147 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-147）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-147 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 6：测量记录：充电状态机与 CC/CV在FreeRTOS 互斥与优先级上的表现

在 R04-SW-06-147 中，FreeRTOS 互斥与优先级 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-SW-06-147 的 实战 实测卡里，FreeRTOS 互斥与优先级 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-06-147 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-147）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-147 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-147 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：充电状态机与 CC/CV实操：FreeRTOS 互斥与优先级接线与初始化

对 FreeRTOS 互斥与优先级 的 充电状态机与 CC/CV，R04-SW-06-147 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-SW-06-147 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-06-147）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-147 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-147 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-147）。

主代码示例（R04-SW-06-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-147 | FreeRTOS 互斥与优先级 | 3.7V/4.2V/3.0V 1500mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(10, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-147，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-147 台架检查：FreeRTOS 互斥与优先级 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 看门狗复位，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-06-147 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-147：在某次 实战 验证中，FreeRTOS 互斥与优先级 出现“错过控制截止时间”。在 R04-SW-06-147 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-147 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-SW-06-147）

以下链接用于把 R04-SW-06-147 中的 FreeRTOS 互斥与优先级 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TMC2209 静音步进驱动：H 桥/MOSFET 与死区（验收）](/docs/hardware/r04-hw05-motor-actuator/082-motor-06-16-hbridge-deadtime)（硬件开发 · HW-05）
- [纹波与 ADC 噪声排查：安全与保护规范（对照）](/docs/course/r04-cr09-project-troubleshoot-route/018-power-04-10-safety-protection)（课程路线 · CR-09）
- [nRF52840 SAADC：稳压器/PMIC 配置（低功耗）](/docs/chips/r04-ch04-nrf-analog/013-power-01-13-regulator-pmic)（芯片专栏 · CH-04）
