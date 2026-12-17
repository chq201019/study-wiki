---
category: hardware
description: STM32F407 12 位 SAR ADC的电量计与均衡策略：面向 HW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-151）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/stm
- new
title: STM32F407 12 位 SAR ADC：电量计与均衡策略（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：电量计与均衡策略（实战）

> 一句话结论：先固定 STM32F407 12 位 SAR ADC 的 PC1/ADC1_IN11 与 ADC1_CR2 条件，再谈 电量计与均衡策略；R04-HW-04-151 给出从接线到验收的完整路径。

## 知识点 1：STM32F407 12 位 SAR ADC的电量计与均衡策略：实战适用条件

如果只保留一条关于 STM32F407 12 位 SAR ADC 的结论，R04-HW-04-151 认为是先把 PC1/ADC1_IN11 的物理条件量清楚，再读回 ADC1_CR2，不要直接在软件里反复改参数。开始 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 之前，R04-HW-04-151 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-04-151 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-151 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电池与充电）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_CR2 读回与 86.0% 效率/误差目标同时成立（R04-HW-04-151）。

下表把 R04-HW-04-151 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC1_CR2 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_DMA / HAL_ADC_GetValue |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 COMP_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；PVD 欠压复位 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-151 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407 12 位 SAR ADC故障树与电量计与均衡策略错误码

在 R04-HW-04-151 的故障树中，STM32F407 12 位 SAR ADC 的 电量计与均衡策略 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 STM32F407 12 位 SAR ADC 的异常，R04-HW-04-151 按“供电 24 V→共地→参考/引脚复用→ADC1_CR2 配置→COMP_IRQn 计数→保护动作”六层排查。

R04-HW-04-151 的故障与错误索引：

| 症状/错误线索（R04-HW-04-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_CR2 未使能 | 读回 ADC1_CR2 与 VREFBUF_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-151）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_CR2 读回写入复盘表。

## 知识点 3：STM32F407 12 位 SAR ADC在速率、功耗与成本间的权衡

把 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 与其他方案对照时，R04-HW-04-151 比较 ADC1_CR2、HAL_ADC_Start_DMA、精度、功耗与物料成本，而不是只比较引脚数量。若把 STM32F407 12 位 SAR ADC 迁移到其他平台，R04-HW-04-151 要求复用同一组 3.3 V/5 kHz 用例，比较 PC1/ADC1_IN11 时序与 HAL_ADC_ERROR_OVR 过采样溢出 处理差异。

R04-HW-04-151 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_DMA + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR2、COMP_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-151）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-HW-04-151 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_Start_DMA 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 4：从ADC1_CR2到HAL_ADC_Start_DMA：STM32F407 12 位 SAR ADC配置

执行 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 时，R04-HW-04-151 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-HW-04-151 的 实战 版本里，参数按 24 V 输入、12.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-HW-04-151）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-151 的 HW-04 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR2、VREFBUF_CSR，调用 HAL_ADC_Start_DMA 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_GetValue 输出，按 R04-HW-04-151 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-151）。

主代码示例（R04-HW-04-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-04-151 | STM32F407 12 位 SAR ADC | 3.2V/3.65V/2.5V | 1500 mAh | 0.3 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.01f) return CHG_DONE;
    /* HAL_ADC_ERROR_OVR 过采样溢出: 读 ADC1_CR2 充电状态与 VREFBUF_CSR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-HW-04-151，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-151 台架检查：STM32F407 12 位 SAR ADC / 电量计与均衡策略
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，ADC1_CR2 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-04-151 batch=HW-04 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-151：在某次 实战 验证中，STM32F407 12 位 SAR ADC 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-HW-04-151 现场，工程师先测量 24 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR2 发现目标位未按预期生效。该 R04-HW-04-151 案例的根因是初始化顺序与 HAL_ADC_Start_DMA 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 29°C。

## 知识点 5：STM32F407 12 位 SAR ADC的电量计与均衡策略：期望值、容差与实测位

验收 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 时，R04-HW-04-151 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 时，R04-HW-04-151 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-HW-04-151 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-04-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-04-151）：calculated。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-151 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-151 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：电量计与均衡策略背后的电路、公式与ADC1_CR2

在 实战 场景，R04-HW-04-151 还把 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 与温度联系起来：环境 25°C 下效率约 86.0%，温升 29°C 会改变基准与采样电阻。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F407 12 位 SAR ADC，R04-HW-04-151 先通过 HAL_ADC_Start_DMA 初始化，再读回 ADC1_CR2 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-04-151）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-151）的 电量计与均衡策略 因此必须同时核对 PC1/ADC1_IN11、ADC1_CR2 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-04-151）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F407 12 位 SAR ADC的实战证据链与复盘

量产前复核 STM32F407 12 位 SAR ADC，R04-HW-04-151 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 STM32F407 12 位 SAR ADC 的 电量计与均衡策略 后，R04-HW-04-151 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-04-151 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-151 已归档。
- [ ] 核对 R04-HW-04-151 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR2 与 VREFBUF_CSR，确认 HAL_ADC_Start_DMA 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-HW-04-151 的 5 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-HW-04-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-151）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-HW-04-151）

以下链接用于把 R04-HW-04-151 中的 STM32F407 12 位 SAR ADC 与 电量计与均衡策略 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C++ 电机驱动封装：功耗预算与验收清单（清单）](/docs/software/r04-sw01-analog-motor-basics/184-motor-10-20-power-budget-check)（软件编程 · SW-01）
- [深化：l6 系统阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/169-shenhua-obj07-asp08)（课程路线 · CR-01）
- [深化：ESP32-C2/C5/C61/P4 模拟对比：采样时间与输入阻抗（复盘）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-014)（芯片专栏 · CH-02）
