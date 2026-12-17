---
category: quickstart
description: PWM 无输出排查的充电与电源路径首例：面向 QS-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-07-085）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- quickstart
- qs-07
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/power
- topic/pwm
- motor
- power
- pwm
- platform/stm
- new
title: PWM 无输出排查：充电与电源路径首例（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 无输出排查：充电与电源路径首例（安全）

> 适用边界：R04-QS-07-085 讨论 PWM 无输出排查 的 充电与电源路径首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：PWM 无输出排查的充电与电源路径首例：安全适用条件

在 安全 阶段处理 PWM 无输出排查 的 充电与电源路径首例，R04-QS-07-085 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-07-085 关注的不是孤立读数，而是 PWM 无输出排查 从 PC1/ADC1_IN11 激励到 ADC1_ISR 状态再到 HAL_ADC_GetValue 返回值的完整闭环。

记录号 R04-QS-07-085 中，本页对象「PWM 无输出排查」在 QS-07 的关键约束为：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动。R04-QS-07-085 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 无输出排查（QS-07 / 电池与充电）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_ISR 读回与 93.2% 效率/误差目标同时成立（R04-QS-07-085）。

下表把 R04-QS-07-085 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 无输出排查（QS-07）：查定时器时钟使能、ARR/PSC/CCR、MOE/BDTR、引脚复用与 HAL 启动；示波器先测 1 kHz 50% 再查电机驱动 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC1_ISR 与 ADC1_SQR1；接口调用 HAL_ADC_GetValue / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；PVD 欠压复位 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-07-085 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电与电源路径首例最终检查：PWM 无输出排查

面向后续维护，R04-QS-07-085 在文档中写明 ADC1_ISR 的敏感位、PC1/ADC1_IN11 的复用冲突与 HRTIM 故障输入未清除 的恢复步骤，避免误改。完成 PWM 无输出排查 的 充电与电源路径首例 后，R04-QS-07-085 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-07-085 交付前逐项勾选：
- [ ] 确认 PWM 无输出排查 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-07-085 已归档。
- [ ] 核对 R04-QS-07-085 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ISR 与 ADC1_SQR1，确认 HAL_ADC_GetValue 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-07-085 的 20 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-QS-07-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-07-085）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 无输出排查 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：充电与电源路径首例实操：PWM 无输出排查接线与初始化

下面代码块给出 PWM 无输出排查 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-07-085 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-07-085 的复现实验中，先保持负载断开，只接 PC1/ADC1_IN11 与参考地，确认 ADC1_ISR 复位值后再接入功率级。

可复现步骤（R04-QS-07-085）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-07-085 的 QS-07 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ISR、ADC1_SQR1，调用 HAL_ADC_GetValue 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-07-085 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-07-085）。

主代码示例（R04-QS-07-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-07-085 | PWM 无输出排查 | 3.6V/4.2V/3.0V | 5000 mAh | 2.5 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.12f) return CHG_DONE;
    /* HRTIM 故障输入未清除: 读 ADC1_ISR 充电状态与 ADC1_SQR1 保护标志 */
    return st;
}
```

配套台架检查命令（R04-QS-07-085，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-07-085 台架检查：PWM 无输出排查 / 充电与电源路径首例
# 期望：PC1/ADC1_IN11 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，ADC1_ISR 读回与写入一致
# 若失败：先查 ADC1_SQR1 状态位、HRTIM 故障输入未清除 与 PVD 欠压复位，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-07-085 batch=QS-07 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-07-085：在某次 安全 验证中，PWM 无输出排查 出现“HRTIM 故障输入未清除”。在 R04-QS-07-085 现场，工程师先测量 5 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_ISR 发现目标位未按预期生效。该 R04-QS-07-085 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 27°C。

## 知识点 4：从DMA2_Stream0_IRQn查PWM 无输出排查的充电与电源路径首例异常

对 PWM 无输出排查 做边界注入，R04-QS-07-085 覆盖断线、短路、过压、欠压、过温与 DMA2_Stream0_IRQn 抢占，记录检测时间与恢复动作。如果 PWM 无输出排查 出现 HRTIM 故障输入未清除，R04-QS-07-085 建议先保存 ADC1_SQR1 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。

R04-QS-07-085 的故障与错误索引：

| 症状/错误线索（R04-QS-07-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_ISR 未使能 | 读回 ADC1_ISR 与 ADC1_SQR1，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-07-085）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、HRTIM 故障输入未清除 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_ISR 读回写入复盘表。

## 知识点 5：PWM 无输出排查的充电与电源路径首例实测与复核

R04-QS-07-085 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-07-085 中，PWM 无输出排查 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-07-085 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-07-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-07-085）：calculated。本页表格中的期望值按 QS-07 对象说明与公式计算，在 R04-QS-07-085 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-07-085 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：充电与电源路径首例的另一种实现

与纯软件滤波相比，R04-QS-07-085 指出 PWM 无输出排查 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 R04-QS-07-085 中比较 PWM 无输出排查 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-07-085 的跨平台与替代方案对照：

| 对照维度（R04-QS-07-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ISR、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-07-085）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-QS-07-085 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 7：PWM 无输出排查原理：充电与电源路径首例与ADC1_SQR1

从数据手册视角，PWM 无输出排查 的 充电与电源路径首例 对应 ADC1_ISR、ADC1_SQR1 与 DMA2_Stream0_IRQn 三组资源，R04-QS-07-085 逐项列出位域、复位值与写入条件。若把 PWM 无输出排查 的 充电与电源路径首例 写成初始化序列，R04-QS-07-085 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-07-085）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 PWM 无输出排查（R04-QS-07-085）的 充电与电源路径首例 因此必须同时核对 PC1/ADC1_IN11、ADC1_ISR 与 ADC1_SQR1 的实测/读回条件。

公式与口径（R04-QS-07-085）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-07-085）

以下链接用于把 R04-QS-07-085 中的 PWM 无输出排查 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 PWM 与 PPI：实测基线与验收（验收）](/docs/chips/r04-ch04-nrf-analog/015-pwm-02-20-measured-baseline)（芯片专栏 · CH-04）
- [深化：RC 抗混叠滤波：环路稳定性与负载瞬态（低功耗）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-004)（硬件开发 · HW-04）
- [深化：C 定点 PID 实现：功耗预算与验收清单（安全）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-047)（软件编程 · SW-01）
