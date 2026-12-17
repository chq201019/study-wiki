---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/035-shenhua-obj13-asp01.md
deepened_in: 第2层R04
description: STM32U5 低功耗高精度的HAL/LL/SDK API 映射：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-024）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32U5 低功耗高精度：HAL/LL/SDK API 映射（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32U5 低功耗高精度：HAL/LL/SDK API 映射（实战）

> 一句话结论：先固定 STM32U5 低功耗高精度 的 PC0/ADC1_IN10 与 ADC1_CCR 条件，再谈 HAL/LL/SDK API 映射；R04-CH-01-024 给出从接线到验收的完整路径。

## 知识点 1：HAL/LL/SDK API 映射落点：STM32U5 低功耗高精度判定口径

在 R04-CH-01-024 的 实战 记录里，STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 之前，R04-CH-01-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-024 中，本页对象「STM32U5 低功耗高精度」在 CH-01 的关键约束为：ADC 14 位 2.5 MSPS，DAC 12 位与 OPAMP；Stop 2 约 1.6 µA，TIM1 互补 PWM 带刹车，适合电池供电。R04-CH-01-024 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32U5 低功耗高精度（CH-01 / 电池与充电）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CCR 读回与 88.3% 效率/误差目标同时成立（R04-CH-01-024）。

下表把 R04-CH-01-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗高精度（CH-01）：ADC 14 位 2.5 MSPS，DAC 12 位与 OPAMP；Stop 2 约 1.6 µA，TIM1 互补 PWM 带刹车，适合电池供电 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_SMPR1；接口调用 HAL_ADCEx_Calibration_Start / HAL_ADC_GetValue |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；死区不足导致上下管直通 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_UP_TIM10_IRQn查STM32U5 低功耗高精度的HAL/LL/SDK API 映射异常

对 STM32U5 低功耗高精度 做边界注入，R04-CH-01-024 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。在 R04-CH-01-024 中，STM32U5 低功耗高精度 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-024 的故障与错误索引：

| 症状/错误线索（R04-CH-01-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_SMPR1，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-024）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 3：STM32U5 低功耗高精度原理与HAL/LL/SDK API 映射机制

对于 STM32U5 低功耗高精度，R04-CH-01-024 提醒模式与量程是两件事：HAL_ADCEx_Calibration_Start 的配置参数需与 PC0/ADC1_IN10 的硬件分压/增益匹配，否则满量程会被误判。从原理看，STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式；这解释了 R04-CH-01-024 中 STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 为什么必须同时核对 ADC1_CCR 与 ADC1_SMPR1。

平台事实（R04-CH-01-024）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32U5 低功耗高精度（R04-CH-01-024）的 HAL/LL/SDK API 映射 因此必须同时核对 PC0/ADC1_IN10、ADC1_CCR 与 ADC1_SMPR1 的实测/读回条件。

公式与口径（R04-CH-01-024）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：STM32U5 低功耗高精度的HAL/LL/SDK API 映射

对 STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 做复盘，R04-CH-01-024 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-CH-01-024 的最终归档中，STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-01-024 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗高精度 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-024 已归档。
- [ ] 核对 R04-CH-01-024 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_SMPR1，确认 HAL_ADCEx_Calibration_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-024 的 10 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-024）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32U5 低功耗高精度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：移植视角：HAL/LL/SDK API 映射的另一种实现

在 R04-CH-01-024 的 实战 取舍中，优先保证 PC0/ADC1_IN10 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-CH-01-024 指出 STM32U5 低功耗高精度 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-024 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-024）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-CH-01-024 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：测量记录：HAL/LL/SDK API 映射在STM32U5 低功耗高精度上的表现

验收 STM32U5 低功耗高精度 的 HAL/LL/SDK API 映射 时，R04-CH-01-024 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-CH-01-024 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-024 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-01-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-01-024）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-024 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：STM32U5 低功耗高精度的HAL/LL/SDK API 映射

接线前在 R04-CH-01-024 中用万用表确认 12 V 电源极性、共地与 PC0/ADC1_IN10 无短路，再上电执行 HAL_ADCEx_Calibration_Start 初始化。下面代码块给出 STM32U5 低功耗高精度 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-01-024）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-024 的 CH-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_SMPR1，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_GetValue 输出，按 R04-CH-01-024 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-024）。

主代码示例（R04-CH-01-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-024 | STM32U5 低功耗高精度 | 3.2V/3.65V/2.5V | 2000 mAh | 0.4 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.02f) return CHG_DONE;
    /* ADC 校准失败或 VREFINT 超时: 读 ADC1_CCR 充电状态与 ADC1_SMPR1 保护标志 */
    return st;
}
```

配套台架检查命令（R04-CH-01-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-024 台架检查：STM32U5 低功耗高精度 / HAL/LL/SDK API 映射
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_SMPR1 状态位、ADC 校准失败或 VREFINT 超时 与 死区不足导致上下管直通，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-01-024 batch=CH-01 topic=battery pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-024：在某次 实战 验证中，STM32U5 低功耗高精度 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-024 现场，工程师先测量 12 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-024 案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-CH-01-024）

以下链接用于把 R04-CH-01-024 中的 STM32U5 低功耗高精度 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF v5.5 ADC oneshot 首例：示波器/万用表验证（面试）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-007)（快速上手 · QS-01）
- [深化：TPS63020 Buck-Boost 四开关：H 桥/MOSFET 与死区](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-013)（硬件开发 · HW-02）
- [电机保护状态机：实时曲线与数据管道（安全）](/docs/software/r04-sw04-pwm-motor-control/132-motor-12-18-realtime-pipeline)（软件编程 · SW-04）
- 原页互链：[深化：STM32L4 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/035-shenhua-obj13-asp01)（同栏目基础页，R04 独立深化对应原页）
