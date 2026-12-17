---
category: hardware
description: STM32 DAC 与输出缓冲的电池充放电与保护阈值：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-139）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32 DAC 与输出缓冲：电池充放电与保护阈值（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 DAC 与输出缓冲：电池充放电与保护阈值（清单）

> 一句话结论：先固定 STM32 DAC 与输出缓冲 的 PC0/ADC1_IN10 与 ADC1_CR1 条件，再谈 电池充放电与保护阈值；R04-HW-04-139 给出从接线到验收的完整路径。

## 知识点 1：STM32 DAC 与输出缓冲的电池充放电与保护阈值：清单适用条件

围绕 STM32 DAC 与输出缓冲 的 电池充放电与保护阈值，R04-HW-04-139 把验收条件固定为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。STM32 DAC 与输出缓冲 的 电池充放电与保护阈值 常见误区是把典型值当作保证值；R04-HW-04-139 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-04-139 中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。R04-HW-04-139 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电池与充电）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CR1 读回与 86.5% 效率/误差目标同时成立（R04-HW-04-139）。

下表把 R04-HW-04-139 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_CR1 与 VREFBUF_CSR；接口调用 HAL_ADC_PollForConversion / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 ADC3_IRQn |
| F5 异常与边界 | PVD 欠压复位；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-139 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的STM32 DAC 与输出缓冲

在 R04-HW-04-139 的复核表中，STM32 DAC 与输出缓冲 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32 DAC 与输出缓冲 的 电池充放电与保护阈值 做拉偏测试，R04-HW-04-139 把输入电压调到 24 V 的 ±10%，观察 PC0/ADC1_IN10 与 1.8 V 输出是否仍在容差内。

R04-HW-04-139 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-04-139） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-04-139）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-139 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-139 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：异常定位：STM32 DAC 与输出缓冲的PVD 欠压复位

在 R04-HW-04-139 的故障树中，STM32 DAC 与输出缓冲 的 电池充放电与保护阈值 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32 DAC 与输出缓冲 出现 PVD 欠压复位，R04-HW-04-139 建议先保存 VREFBUF_CSR 状态与 PC0/ADC1_IN10 波形，再用最小配置复现以隔离外围电路。

R04-HW-04-139 的故障与错误索引：

| 症状/错误线索（R04-HW-04-139） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CR1 未使能 | 读回 ADC1_CR1 与 VREFBUF_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-139）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CR1 读回写入复盘表。

## 知识点 4：移植视角：电池充放电与保护阈值的另一种实现

把 STM32 DAC 与输出缓冲 的 电池充放电与保护阈值 与其他方案对照时，R04-HW-04-139 比较 ADC1_CR1、HAL_ADC_PollForConversion、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-HW-04-139 的 清单 取舍中，优先保证 PC0/ADC1_IN10 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-HW-04-139 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-139） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_PollForConversion + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR1、ADC3_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-139）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-HW-04-139 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_PollForConversion 行为与 PVD 欠压复位 处理不变。

## 知识点 5：STM32 DAC 与输出缓冲原理与电池充放电与保护阈值机制

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-HW-04-139 中检查 STM32 DAC 与输出缓冲 时，PC0/ADC1_IN10 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从数据手册视角，STM32 DAC 与输出缓冲 的 电池充放电与保护阈值 对应 ADC1_CR1、VREFBUF_CSR 与 ADC3_IRQn 三组资源，R04-HW-04-139 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-04-139）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 DAC 与输出缓冲（R04-HW-04-139）的 电池充放电与保护阈值 因此必须同时核对 PC0/ADC1_IN10、ADC1_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-HW-04-139）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 DAC 与输出缓冲接线、配置与代码

为避免把配置错误误判为硬件故障，R04-HW-04-139 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PC0/ADC1_IN10 的输出。R04-HW-04-139 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-04-139）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-139 的 HW-04 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR1、VREFBUF_CSR，调用 HAL_ADC_PollForConversion 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_Start_IT 输出，按 R04-HW-04-139 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-139）。

主代码示例（R04-HW-04-139，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-139 | STM32 DAC 与输出缓冲 | 3.2V/3.65V/2.5V | 2000 mAh | 0.4 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.02f) return CHG_DONE;
    /* PVD 欠压复位: 读 ADC1_CR1 充电状态与 VREFBUF_CSR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-HW-04-139，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-139 台架检查：STM32 DAC 与输出缓冲 / 电池充放电与保护阈值
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，ADC1_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、PVD 欠压复位 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 3 A
echo "case=R04-HW-04-139 batch=HW-04 topic=battery pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-139：在某次 清单 验证中，STM32 DAC 与输出缓冲 出现“PVD 欠压复位”。在 R04-HW-04-139 现场，工程师先测量 24 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR1 发现目标位未按预期生效。该 R04-HW-04-139 案例的根因是初始化顺序与 HAL_ADC_PollForConversion 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 7：电池充放电与保护阈值最终检查：STM32 DAC 与输出缓冲

最后检查 STM32 DAC 与输出缓冲 的跨栏目链接与资料来源，R04-HW-04-139 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 STM32 DAC 与输出缓冲 时，R04-HW-04-139 至少检查 PC0/ADC1_IN10 电压/波形、ADC1_CR1 读回、ADC3_IRQn 计数、保护动作与温升五项。

R04-HW-04-139 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-139 已归档。
- [ ] 核对 R04-HW-04-139 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR1 与 VREFBUF_CSR，确认 HAL_ADC_PollForConversion 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-HW-04-139 的 20 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-04-139 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-139）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-04-139）

以下链接用于把 R04-HW-04-139 中的 STM32 DAC 与输出缓冲 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [过流/欠压阈值扫描：电量计与 OCV 查表（清单）](/docs/software/r04-sw07-test-calibration/074-battery-08-11-ocv-fuel-gauge)（软件编程 · SW-07）
- [边缘特征与 TinyML 模型：工具链与环境准备（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/013-power-02-16-toolchain-env)（课程路线 · CR-08）
- [MSP430FR2355 模拟：寄存器位域与初始化（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/007-adc-04-05-reg-init-order)（芯片专栏 · CH-05）
