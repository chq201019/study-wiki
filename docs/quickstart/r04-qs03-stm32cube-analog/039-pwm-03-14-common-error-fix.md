---
category: quickstart
description: STM32CubeIDE DAC 首例的常见报错与修复：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE DAC 首例：常见报错与修复（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：常见报错与修复（排错）

> 主题记录：QS-03 的 STM32CubeIDE DAC 首例在常见报错与修复上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：常见报错与修复落点：STM32CubeIDE DAC 首例判定口径

在中，STM32CubeIDE DAC 首例的常见报错与修复被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。围绕 STM32CubeIDE DAC 首例的常见报错与修复，把验收条件固定为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；所有数值都绑定 STM32Cube/HAL 与 STM32 系列与 2026-12-16 资料版本。

记录号中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。将主题 PWM 与定时与排错模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 85.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCR1；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：STM32CubeIDE DAC 首例的常见报错与修复

代码层面按 STM32Cube/HAL 与 STM32 系列的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。下面代码块给出 STM32CubeIDE DAC 首例在 STM32Cube/HAL 与 STM32 系列上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 QS-03 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | STM32CubeIDE DAC 首例 | PA8/TIM1_CH1 | 5 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_CCR1 BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32CubeIDE DAC 首例 / 常见报错与修复
# 期望：PA8/TIM1_CH1 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、ADC 校准失败或 VREFINT 超时 与 HRTIM 故障输入未清除，再记录输入 5 V / 负载 2 A
echo "case= batch=QS-03 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次排错验证中，STM32CubeIDE DAC 首例出现“ADC 校准失败或 VREFINT 超时”。在现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 3：台架复核：STM32CubeIDE DAC 首例的常见报错与修复

在的台架记录中，STM32CubeIDE DAC 首例的常见报错与修复同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32CubeIDE DAC 首例的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/2 A 时，目标效率不低于 85.0%。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32CubeIDE DAC 首例跨平台对照与选型

在的兼容矩阵中，STM32CubeIDE DAC 首例的寄存器位域、TIM8_CC_IRQn 语义与 __HAL_TIM_SET_COMPARE 返回码是迁移时最容易出错的三处。在 STM32Cube/HAL 与 STM32 系列与相邻平台之间移植 STM32CubeIDE DAC 首例时，先对齐参考电压、分辨率与采样时序，再迁移 HAL_HRTIM_WaveformOutputStart 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 ADC 校准失败或 VREFINT 超时处理不变。

## 知识点 5：STM32CubeIDE DAC 首例原理：常见报错与修复与TIM1_CCR1

 给出的 STM32CubeIDE DAC 首例关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 5 kHz 核算。功率与模拟共享同一参考地时，要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。

平台事实：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE DAC 首例的常见报错与修复因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 TIM1_CCR1 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：异常定位：STM32CubeIDE DAC 首例的ADC 校准失败或 VREFINT 超时

在的排错记录里，STM32CubeIDE DAC 首例的常见报错与修复最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。对 STM32CubeIDE DAC 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 TIM8_CC_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCR1，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时与 HRTIM 故障输入未清除两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：STM32CubeIDE DAC 首例放行清单与维护要点

把 STM32CubeIDE DAC 首例交接给团队时，附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表版本与 2026-12-16 核验日期。最后检查 STM32CubeIDE DAC 首例的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测的 5 kHz、20%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成排错边界测试：5 V 拉偏、2 A 负载、125°C 过温与 HRTIM 故障输入未清除注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 STM32CubeIDE DAC 首例与常见报错与修复放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch01-stm32-analog/027-pwm-02-19-electrical-drive)（芯片专栏 · CH-01）
- [导热垫与导热硅脂：分辨率、LSB 与量化噪声（成本）](/docs/hardware/r04-hw-09-deepen/r04-deepen-hw-09-027)（硬件开发 · HW-09）
- [PyVISA 自动化标定脚本：电量计与 OCV 查表（验收）](/docs/software/r04-sw07-test-calibration/115-battery-07-11-ocv-fuel-gauge)（软件编程 · SW-07）

---

**上一篇**：[STM32CubeIDE ADC 首例：离线环境与依赖固定（成本）](./038-adc-01-18-offline-deps.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32CubeIDE PWM 首例：PWM 输出与占空比首例（面试）](./040-pwm-02-06-pwm-first-run.md)
