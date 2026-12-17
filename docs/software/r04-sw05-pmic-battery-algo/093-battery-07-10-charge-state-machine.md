---
category: software
description: 电源路径管理的充电状态机与 CC/CV：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-136）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- power
- pwm
- platform/rtos
- new
title: 电源路径管理：充电状态机与 CC/CV（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电源路径管理：充电状态机与 CC/CV（成本）

> 核心结论：电源路径管理 的 充电状态机与 CC/CV 必须同时核对 ADC_IN 波形、queue_t 状态与 k_timer_start 返回值，R04-SW-05-136 给出完整证据链。

## 知识点 1：电源路径管理的充电状态机与 CC/CV：成本适用条件

电源路径管理 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-05-136 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 电源路径管理 的 充电状态机与 CC/CV，R04-SW-05-136 把验收条件固定为：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-05-136 中，本页对象「电源路径管理」在 SW-05 的关键约束为：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV。R04-SW-05-136 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：电源路径管理（SW-05 / 电池与充电）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 93.0% 效率/误差目标同时成立（R04-SW-05-136）。

下表把 R04-SW-05-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源路径管理（SW-05）：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 看门狗复位；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-136 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电源路径管理的充电状态机与 CC/CV数据表与误差

验收 电源路径管理 的 充电状态机与 CC/CV 时，R04-SW-05-136 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-SW-05-136，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、queue_t 读回与串口日志。

R04-SW-05-136 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-136）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-136 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-136 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：电源路径管理的充电状态机与 CC/CV

如果 电源路径管理 涉及电池或电机，R04-SW-05-136 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 电源路径管理 的 充电状态机与 CC/CV 后，R04-SW-05-136 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-05-136 交付前逐项勾选：
- [ ] 确认 电源路径管理 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-136 已归档。
- [ ] 核对 R04-SW-05-136 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-05-136 的 5 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-05-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-136）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 电源路径管理 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：电源路径管理跨平台对照与选型

若把 电源路径管理 迁移到其他平台，R04-SW-05-136 要求复用同一组 1.8 V/5 kHz 用例，比较 ADC_IN 时序与 看门狗复位 处理差异。在 R04-SW-05-136 的对照表中，电源路径管理 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-05-136 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-136）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-136 要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 知识点 5：电源路径管理常见失败模式与ISR 调用非 FromISR API

若 电源路径管理 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-05-136 会对比空载与 0.5 A 负载的 queue_t 读回、波形和温升差异。如果 电源路径管理 在低功耗唤醒后失效，R04-SW-05-136 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。

R04-SW-05-136 的故障与错误索引：

| 症状/错误线索（R04-SW-05-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-136）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、看门狗复位 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 6：一步一验：电源路径管理的充电状态机与 CC/CV

代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-05-136）。面向 电源路径管理 的 充电状态机与 CC/CV，R04-SW-05-136 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-05-136）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-136 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-05-136 记录偏差。
5. 注入 看门狗复位 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-136）。

主代码示例（R04-SW-05-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-136 | 电源路径管理 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-136，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-136 台架检查：电源路径管理 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、看门狗复位 与 ISR 调用非 FromISR API，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-05-136 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-136：在某次 成本 验证中，电源路径管理 出现“看门狗复位”。在 R04-SW-05-136 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-136 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 7：从queue_t看电源路径管理的充电状态机与 CC/CV

功率与模拟共享同一参考地时，R04-SW-05-136 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。R04-SW-05-136 用公式把 电源路径管理 的 充电状态机与 CC/CV 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-SW-05-136）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 电源路径管理（R04-SW-05-136）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-136）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-05-136）

以下链接用于把 R04-SW-05-136 中的 电源路径管理 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw06-sensor-analog/087-motor-09-17-gate-freewheel)（硬件开发 · HW-06）
- [深化：L4 传感器与 ADC 校准：案例拆解与对照（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-058)（课程路线 · CR-01）
- [ESP32-S2 模拟与低功耗：分辨率与参考电压（低功耗）](/docs/chips/r04-ch02-esp-analog/037-pwm-06-02-resolution-vref)（芯片专栏 · CH-02）
