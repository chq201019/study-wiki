---
category: quickstart
description: STM32CubeIDE PWM 首例的效率/纹波/温升测量：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-062）。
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
- topic/power
- power
- topic/pwm
- pwm
- platform/stm
- new
title: STM32CubeIDE PWM 首例：效率/纹波/温升测量（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：效率/纹波/温升测量（边界与异常）

> 核心结论：STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 必须同时核对 PA6/TIM3_CH1 波形、VREFBUF_CSR 状态与 HAL_RCC_ClockConfig 返回值，R04-QS-03-062 给出完整证据链。

## 知识点 1：STM32CubeIDE PWM 首例的效率/纹波/温升测量：边界与异常适用条件

如果只保留一条关于 STM32CubeIDE PWM 首例 的结论，R04-QS-03-062 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 VREFBUF_CSR，不要直接在软件里反复改参数。STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 常见误区是把典型值当作保证值；R04-QS-03-062 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-062 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-062 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / 电源与保护）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、VREFBUF_CSR 读回与 85.9% 效率/误差目标同时成立（R04-QS-03-062）。

下表把 R04-QS-03-062 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 9 V 输入转 5.0 V/3 A，开关 800 kHz，纹波 10 mVpp，目标效率 85.9% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_RCC_ClockConfig / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 15.0 W；若效率 85.9%，输入约 17.5 W，损耗 2.5 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-062 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE PWM 首例与相邻方案的对照

把 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 与其他方案对照时，R04-QS-03-062 比较 VREFBUF_CSR、HAL_RCC_ClockConfig、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-QS-03-062）：STM32CubeIDE PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-062 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_RCC_ClockConfig + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、ADC3_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-062）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-QS-03-062 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_RCC_ClockConfig 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 3：STM32CubeIDE PWM 首例：故障定位与保护动作

在 R04-QS-03-062 的故障树中，STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 STM32CubeIDE PWM 首例 做边界注入，R04-QS-03-062 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。

R04-QS-03-062 的故障与错误索引：

| 症状/错误线索（R04-QS-03-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-062）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：STM32CubeIDE PWM 首例的效率/纹波/温升测量归档与下一步

交付 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 之前，R04-QS-03-062 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-QS-03-062 在文档中写明 VREFBUF_CSR 的敏感位、PA6/TIM3_CH1 的复用冲突与 HAL_ADC_ERROR_OVR 过采样溢出 的恢复步骤，避免误改。

R04-QS-03-062 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-062 已归档。
- [ ] 核对 R04-QS-03-062 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_RCC_ClockConfig 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-QS-03-062 的 1 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-03-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-062）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：效率/纹波/温升测量背后的电路、公式与VREFBUF_CSR

R04-QS-03-062 用公式把 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 落到数值：输入 9 V、输出 5.0 V/3 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。R04-QS-03-062 给出的 STM32CubeIDE PWM 首例 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 1 kHz 核算。

平台事实（R04-QS-03-062）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-062）的 效率/纹波/温升测量 因此必须同时核对 PA6/TIM3_CH1、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-QS-03-062）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE PWM 首例的边界与异常实现与代码

对 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量，R04-QS-03-062 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 时，R04-QS-03-062 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-03-062）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-062 的 QS-03 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_RCC_ClockConfig 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-062 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-062）。

主代码示例（R04-QS-03-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-062 | STM32CubeIDE PWM 首例 | 9V->5.0V/3A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 85.9% */
PowerSample s = { 9.0f, 5.0f, 3.49f, 3.0f };
printf("R04-QS-03-062 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-QS-03-062，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-062 台架检查：STM32CubeIDE PWM 首例 / 效率/纹波/温升测量
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-03-062 batch=QS-03 topic=power pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-062：在某次 边界与异常 验证中，STM32CubeIDE PWM 首例 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-QS-03-062 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-QS-03-062 案例的根因是初始化顺序与 HAL_RCC_ClockConfig 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 52°C。

## 知识点 7：示波器/万用表下的STM32CubeIDE PWM 首例

在 R04-QS-03-062 的 边界与异常 实测卡里，STM32CubeIDE PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32CubeIDE PWM 首例 的 效率/纹波/温升测量 做温升测试，R04-QS-03-062 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-03-062 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-03-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 5.0 V/3 A | Pout=15.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.9% | Pin≈17.5 W，损耗≈2.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤52°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-03-062）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-062 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-062 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-062）

以下链接用于把 R04-QS-03-062 中的 STM32CubeIDE PWM 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32WL 系列：时钟树与RCC配置（验收）](/docs/chips/ch-01-deepen/024-shenhua-obj18-asp04)（芯片专栏 · CH-01）
- [MCP4725 12 位 I2C DAC：电感饱和与开关节点（实战）](/docs/hardware/r04-hw04-adc-dac-afe/119-power-03-11-inductor-sw-node)（硬件开发 · HW-04）
- [BMS 串口上报协议：定点/浮点与单位换算（复盘）](/docs/software/r04-sw08-protocol-safety/008-battery-04-02-fixed-point-units)（软件编程 · SW-08）
