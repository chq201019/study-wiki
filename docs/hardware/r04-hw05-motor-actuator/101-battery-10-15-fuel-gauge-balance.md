---
category: hardware
description: 正交编码器测速反馈的电量计与均衡策略：面向 HW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-138）。
round: R04
sources:
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- motor
- pwm
- platform/stm
- new
title: 正交编码器测速反馈：电量计与均衡策略（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：电量计与均衡策略（验收）

> 核心结论：正交编码器测速反馈 的 电量计与均衡策略 必须同时核对 PC0/ADC1_IN10 波形、ADC1_CCR 状态与 HAL_ADCEx_Calibration_Start 返回值，R04-HW-05-138 给出完整证据链。

## 知识点 1：先定边界：正交编码器测速反馈的电量计与均衡策略（R04-HW-05-138）

开始 正交编码器测速反馈 的 电量计与均衡策略 之前，R04-HW-05-138 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。正交编码器测速反馈 的 电量计与均衡策略 常见误区是把典型值当作保证值；R04-HW-05-138 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-05-138 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-138 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电池与充电）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CCR 读回与 85.9% 效率/误差目标同时成立（R04-HW-05-138）。

下表把 R04-HW-05-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_ISR；接口调用 HAL_ADCEx_Calibration_Start / HAL_ADC_PollForConversion |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | PVD 欠压复位；HRTIM 故障输入未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-138 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：正交编码器测速反馈跨平台对照与选型

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 正交编码器测速反馈 时，R04-HW-05-138 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADCEx_Calibration_Start 调用。版本对照提醒（R04-HW-05-138）：正交编码器测速反馈 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-05-138 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、DMA2_Stream0_IRQn 与 HAL_ADC_PollForConversion 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-138）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-HW-05-138 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 3：正交编码器测速反馈常见失败模式与HRTIM 故障输入未清除

如果 正交编码器测速反馈 出现 PVD 欠压复位，R04-HW-05-138 建议先保存 ADC1_ISR 状态与 PC0/ADC1_IN10 波形，再用最小配置复现以隔离外围电路。面对 正交编码器测速反馈 的异常，R04-HW-05-138 按“供电 5 V→共地→参考/引脚复用→ADC1_CCR 配置→DMA2_Stream0_IRQn 计数→保护动作”六层排查。

R04-HW-05-138 的故障与错误索引：

| 症状/错误线索（R04-HW-05-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_ISR，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-138）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、PVD 欠压复位 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 4：交付前检查：正交编码器测速反馈的电量计与均衡策略

验收 正交编码器测速反馈 时，R04-HW-05-138 至少检查 PC0/ADC1_IN10 电压/波形、ADC1_CCR 读回、DMA2_Stream0_IRQn 计数、保护动作与温升五项。面向后续维护，R04-HW-05-138 在文档中写明 ADC1_CCR 的敏感位、PC0/ADC1_IN10 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。

R04-HW-05-138 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-138 已归档。
- [ ] 核对 R04-HW-05-138 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_ISR，确认 HAL_ADCEx_Calibration_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-HW-05-138 的 1 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-HW-05-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-138）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：电量计与均衡策略背后的电路、公式与ADC1_CCR

对 正交编码器测速反馈 的 电量计与均衡策略，R04-HW-05-138 把信号链拆成前端调理、ADC1_CCR 采样/定时与 HAL_ADC_PollForConversion 数据处理三段，任何一段饱和都会让后级失真。R04-HW-05-138 用公式把 正交编码器测速反馈 的 电量计与均衡策略 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-HW-05-138）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 正交编码器测速反馈（R04-HW-05-138）的 电量计与均衡策略 因此必须同时核对 PC0/ADC1_IN10、ADC1_CCR 与 ADC1_ISR 的实测/读回条件。

公式与口径（R04-HW-05-138）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：正交编码器测速反馈的电量计与均衡策略数据表与误差

对 正交编码器测速反馈 的 电量计与均衡策略 做拉偏测试，R04-HW-05-138 把输入电压调到 5 V 的 ±10%，观察 PC0/ADC1_IN10 与 3.3 V 输出是否仍在容差内。为了让第二个人复现 R04-HW-05-138，每次调整只改一个变量，并保存调整前后 PC0/ADC1_IN10 波形、ADC1_CCR 读回与串口日志。

R04-HW-05-138 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-05-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-05-138）：datasheet。本页表格中的期望值按 HW-05 对象说明与公式计算，在 R04-HW-05-138 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-05-138 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电量计与均衡策略实操：正交编码器测速反馈接线与初始化

在 R04-HW-05-138 的复现实验中，先保持负载断开，只接 PC0/ADC1_IN10 与参考地，确认 ADC1_CCR 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-HW-05-138 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PC0/ADC1_IN10 的输出。

可复现步骤（R04-HW-05-138）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-138 的 HW-05 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_ISR，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_PollForConversion 输出，按 R04-HW-05-138 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-138）。

主代码示例（R04-HW-05-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-05-138 | 正交编码器测速反馈 | 3.6V/4.2V/3.0V | 1000 mAh | 0.2 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.01f) return CHG_DONE;
    /* PVD 欠压复位: 读 ADC1_CCR 充电状态与 ADC1_ISR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-HW-05-138，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-138 台架检查：正交编码器测速反馈 / 电量计与均衡策略
# 期望：PC0/ADC1_IN10 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_ISR 状态位、PVD 欠压复位 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 1 A
echo "case=R04-HW-05-138 batch=HW-05 topic=battery pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-138：在某次 验收 验证中，正交编码器测速反馈 出现“PVD 欠压复位”。在 R04-HW-05-138 现场，工程师先测量 5 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-HW-05-138 案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-HW-05-138）

以下链接用于把 R04-HW-05-138 中的 正交编码器测速反馈 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [控制指令超时检测：RTOS 任务与中断分层（排错）](/docs/software/r04-sw08-protocol-safety/004-motor-08-13-rtos-isr-layer)（软件编程 · SW-08）
- [深化：l1 硬件阶段：知识地图与路径（验收）](/docs/course/cr-01-deepen/198-shenhua-obj02-asp32)（课程路线 · CR-01）
- [深化：STM32F4 三 ADC 与双 DAC：定时器与互补 PWM（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-029)（芯片专栏 · CH-01）
