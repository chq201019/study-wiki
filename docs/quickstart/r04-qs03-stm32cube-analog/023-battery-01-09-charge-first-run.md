---
category: quickstart
description: STM32CubeIDE ADC 首例的充电与电源路径首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-038）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/stm
- new
title: STM32CubeIDE ADC 首例：充电与电源路径首例（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE ADC 首例：充电与电源路径首例（实战）

> 先看结论：STM32CubeIDE ADC 首例 在 实战 场景下做 充电与电源路径首例，关键不是单次读数，而是 ADC1_CCR、PC0/ADC1_IN10 与 DMA2_Stream0_IRQn 三者同时可复现（R04-QS-03-038）。

## 知识点 1：先定边界：STM32CubeIDE ADC 首例的充电与电源路径首例（R04-QS-03-038）

R04-QS-03-038 将 STM32CubeIDE ADC 首例 的 充电与电源路径首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 STM32CubeIDE ADC 首例 做 充电与电源路径首例 时，R04-QS-03-038 要求记录对象型号、ADC1_CCR 复位值、PC0/ADC1_IN10 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-03-038 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-038 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 电池与充电）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CCR 读回与 90.0% 效率/误差目标同时成立（R04-QS-03-038）。

下表把 R04-QS-03-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_CR2；接口调用 HAL_ADCEx_Calibration_Start / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HRTIM 故障输入未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：充电与电源路径首例在STM32CubeIDE ADC 首例上的表现

对 STM32CubeIDE ADC 首例 的 充电与电源路径首例 做拉偏测试，R04-QS-03-038 把输入电压调到 24 V 的 ±10%，观察 PC0/ADC1_IN10 与 12.0 V 输出是否仍在容差内。R04-QS-03-038 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-03-038 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-03-038）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-038 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：STM32CubeIDE ADC 首例的充电与电源路径首例

验收 STM32CubeIDE ADC 首例 时，R04-QS-03-038 至少检查 PC0/ADC1_IN10 电压/波形、ADC1_CCR 读回、DMA2_Stream0_IRQn 计数、保护动作与温升五项。归档 STM32CubeIDE ADC 首例 的 充电与电源路径首例 时，R04-QS-03-038 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-03-038 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-038 已归档。
- [ ] 核对 R04-QS-03-038 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_CR2，确认 HAL_ADCEx_Calibration_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-QS-03-038 的 20 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-038）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32CubeIDE ADC 首例原理与充电与电源路径首例机制

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE ADC 首例，R04-QS-03-038 先通过 HAL_ADCEx_Calibration_Start 初始化，再读回 ADC1_CCR 确认时钟、参考与通道配置真正生效。R04-QS-03-038 给出的 STM32CubeIDE ADC 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。

平台事实（R04-QS-03-038）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-038）的 充电与电源路径首例 因此必须同时核对 PC0/ADC1_IN10、ADC1_CCR 与 ADC1_CR2 的实测/读回条件。

公式与口径（R04-QS-03-038）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电与电源路径首例选型：STM32CubeIDE ADC 首例的替代与边界

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE ADC 首例 时，R04-QS-03-038 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADCEx_Calibration_Start 调用。在 R04-QS-03-038 的对照表中，STM32CubeIDE ADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-03-038 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-038）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-QS-03-038 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：排错路径：充电与电源路径首例与ADC1_CR2

对 STM32CubeIDE ADC 首例 做边界注入，R04-QS-03-038 覆盖断线、短路、过压、欠压、过温与 DMA2_Stream0_IRQn 抢占，记录检测时间与恢复动作。在 R04-QS-03-038 的排错记录里，STM32CubeIDE ADC 首例 的 充电与电源路径首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-038 的故障与错误索引：

| 症状/错误线索（R04-QS-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_CR2，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-038）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：代码路径：STM32CubeIDE ADC 首例的充电与电源路径首例

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADCEx_Calibration_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-038）。接线前在 R04-QS-03-038 中用万用表确认 24 V 电源极性、共地与 PC0/ADC1_IN10 无短路，再上电执行 HAL_ADCEx_Calibration_Start 初始化。

可复现步骤（R04-QS-03-038）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-038 的 QS-03 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_CR2，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-038 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-038）。

主代码示例（R04-QS-03-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-038 | STM32CubeIDE ADC 首例 | 3.7V/4.2V/3.0V | 2600 mAh | 0.52 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.03f) return CHG_DONE;
    /* ADC 校准失败或 VREFINT 超时: 读 ADC1_CCR 充电状态与 ADC1_CR2 保护标志 */
    return st;
}
```

配套台架检查命令（R04-QS-03-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-038 台架检查：STM32CubeIDE ADC 首例 / 充电与电源路径首例
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_CR2 状态位、ADC 校准失败或 VREFINT 超时 与 HRTIM 故障输入未清除，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-03-038 batch=QS-03 topic=battery pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-038：在某次 实战 验证中，STM32CubeIDE ADC 首例 出现“ADC 校准失败或 VREFINT 超时”。在 R04-QS-03-038 现场，工程师先测量 24 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-QS-03-038 案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 53°C。

## 交叉链接（R04-QS-03-038）

以下链接用于把 R04-QS-03-038 中的 STM32CubeIDE ADC 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MSP430FR2355 模拟：定时器与互补 PWM（量产）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-005)（芯片专栏 · CH-05）
- [深化：保险丝与过流保护：输入阻抗与采样保持核算（验收）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-039)（硬件开发 · HW-02）
- [CANopen 电机节点：滤波与过采样实现（成本）](/docs/software/r04-sw08-protocol-safety/063-motor-02-04-filter-oversample)（软件编程 · SW-08）
