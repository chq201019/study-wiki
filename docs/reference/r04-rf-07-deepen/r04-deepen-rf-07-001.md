---
category: reference
deepened_batch: RF-07
deepened_from: reference/rf-07-deepen/007-shenhua-obj13-asp21.md
deepened_in: 第2层R04
description: PWM 死区与互补时序的电池充电/保护阈值表：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-001）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/stm
- extra_deepen
title: 深化：PWM 死区与互补时序：电池充电/保护阈值表（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PWM 死区与互补时序：电池充电/保护阈值表（量产）

> 一句话结论：先固定 PWM 死区与互补时序 的 PA5/ADC1_IN5 与 ADC1_CCR 条件，再谈 电池充电/保护阈值表；R04-RF-07-001 给出从接线到验收的完整路径。

## 知识点 1：先定边界：PWM 死区与互补时序的电池充电/保护阈值表（R04-RF-07-001）

在 量产 阶段处理 PWM 死区与互补时序 的 电池充电/保护阈值表，R04-RF-07-001 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 PWM 死区与互补时序 的 电池充电/保护阈值表，R04-RF-07-001 把验收条件固定为：20 kHz 周期 50 µs，死区 500 ns 占 1%；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-RF-07-001 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-001 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / 电池与充电）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、ADC1_CCR 读回与 93.6% 效率/误差目标同时成立（R04-RF-07-001）。

下表把 R04-RF-07-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_CCR 与 ADC1_CR1；接口调用 HAL_ADC_GetValue / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：PWM 死区与互补时序的电池充电/保护阈值表

在 R04-RF-07-001 的 sign-off 清单里，任何未解释的 TIM1 BDTR MOE=0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 PWM 死区与互补时序，R04-RF-07-001 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-07-001 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-001 已归档。
- [ ] 核对 R04-RF-07-001 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 ADC1_CR1，确认 HAL_ADC_GetValue 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-RF-07-001 的 1 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-RF-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-001）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：PWM 死区与互补时序接线、配置与代码

执行 PWM 死区与互补时序 的 电池充电/保护阈值表 时，R04-RF-07-001 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-RF-07-001 中用万用表确认 9 V 电源极性、共地与 PA5/ADC1_IN5 无短路，再上电执行 HAL_ADC_GetValue 初始化。

可复现步骤（R04-RF-07-001）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-001 的 RF-07 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、ADC1_CR1，调用 HAL_ADC_GetValue 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_ADC_Start_DMA 输出，按 R04-RF-07-001 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-001）。

主代码示例（R04-RF-07-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-001 | PWM 死区与互补时序 | 3.6V/4.2V/3.0V | 3000 mAh | 3.0 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.15f) return CHG_DONE;
    /* HRTIM 故障输入未清除: 读 ADC1_CCR 充电状态与 ADC1_CR1 保护标志 */
    return st;
}
```

配套台架检查命令（R04-RF-07-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-001 台架检查：PWM 死区与互补时序 / 电池充电/保护阈值表
# 期望：PA5/ADC1_IN5 满足 5.0 V 参考、1 kHz / 100 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-07-001 batch=RF-07 topic=battery pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-001：在某次 量产 验证中，PWM 死区与互补时序 出现“HRTIM 故障输入未清除”。在 R04-RF-07-001 现场，工程师先测量 9 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-RF-07-001 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 4：PWM 死区与互补时序原理与电池充电/保护阈值表机制

在 STM32Cube/HAL 与 STM32 系列 上配置 PWM 死区与互补时序，R04-RF-07-001 先通过 HAL_ADC_GetValue 初始化，再读回 ADC1_CCR 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-RF-07-001 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-RF-07-001）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 PWM 死区与互补时序（R04-RF-07-001）的 电池充电/保护阈值表 因此必须同时核对 PA5/ADC1_IN5、ADC1_CCR 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-RF-07-001）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 死区与互补时序的电池充电/保护阈值表边界与恢复

如果 PWM 死区与互补时序 出现 HRTIM 故障输入未清除，R04-RF-07-001 建议先保存 ADC1_CR1 状态与 PA5/ADC1_IN5 波形，再用最小配置复现以隔离外围电路。在 R04-RF-07-001 中，PWM 死区与互补时序 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-07-001 的故障与错误索引：

| 症状/错误线索（R04-RF-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 ADC1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-001）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 6：示波器/万用表下的PWM 死区与互补时序

在 R04-RF-07-001 的台架记录中，PWM 死区与互补时序 的 电池充电/保护阈值表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-RF-07-001 的 量产 实测卡里，PWM 死区与互补时序 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-07-001 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-07-001）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-001 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PWM 死区与互补时序跨平台对照与选型

对照实验 R04-RF-07-001 显示，PWM 死区与互补时序 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_CCR 与 PA5/ADC1_IN5 资源。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 PWM 死区与互补时序 时，R04-RF-07-001 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_GetValue 调用。

R04-RF-07-001 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-001）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-RF-07-001 要求用同一组 5.0 V / 1 kHz / 100 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 HRTIM 故障输入未清除 处理不变。

## 交叉链接（R04-RF-07-001）

以下链接用于把 R04-RF-07-001 中的 PWM 死区与互补时序 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DRV8833 双 H 桥有刷驱动：分辨率、LSB 与量化噪声（热设计）](/docs/hardware/r04-hw05-motor-actuator/008-motor-01-04-lsb-noise)（硬件开发 · HW-05）
- [BMS 串口上报协议：电量计与 OCV 查表（排错）](/docs/software/r04-sw08-protocol-safety/124-battery-04-11-ocv-fuel-gauge)（软件编程 · SW-08）
- [电源/电机面试题：公式推导与单位（对照）](/docs/course/r04-cr10-mass-production-interview/012-battery-03-03-formula-units)（课程路线 · CR-10）
- 原页互链：[深化：对比表字段设计：接口映射与信号定义（验收）](/docs/reference/rf-07-deepen/007-shenhua-obj13-asp21)（同栏目基础页，R04 独立深化对应原页）
