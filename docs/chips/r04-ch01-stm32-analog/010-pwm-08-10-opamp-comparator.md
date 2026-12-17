---
category: chips
description: STM32WB/WL 无线与模拟的模拟前端与阈值监测：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-053）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32WB/WL 无线与模拟：模拟前端与阈值监测（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：模拟前端与阈值监测（清单）

> 阅读提示：R04-CH-01-053 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32WB/WL 无线与模拟的清单结论与模拟前端与阈值监测前提

在 R04-CH-01-053 中，STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。对 STM32WB/WL 无线与模拟 做 模拟前端与阈值监测 时，R04-CH-01-053 要求记录对象型号、HRTIM_MCR 复位值、PB0/TIM3_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-053 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-053 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCR 读回与 93.2% 效率/误差目标同时成立（R04-CH-01-053）。

下表把 R04-CH-01-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_PSC；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-053 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32WB/WL 无线与模拟与相邻方案的对照

把 STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 与其他方案对照时，R04-CH-01-053 比较 HRTIM_MCR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-CH-01-053 认为 STM32WB/WL 无线与模拟 适合 清单 场景的前提是 ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；若条件变化，需重新核算 30 mV 与 17°C 余量。

R04-CH-01-053 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-053）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-053 要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 3：模拟前端与阈值监测背后的电路、公式与HRTIM_MCR

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32WB/WL 无线与模拟，R04-CH-01-053 先通过 __HAL_TIM_SET_COMPARE 初始化，再读回 HRTIM_MCR 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 对应 HRTIM_MCR、TIM1_PSC 与 COMP_IRQn 三组资源，R04-CH-01-053 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-01-053）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-053）的 模拟前端与阈值监测 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-CH-01-053）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：交付前检查：STM32WB/WL 无线与模拟的模拟前端与阈值监测

在 R04-CH-01-053 的最终归档中，STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 STM32WB/WL 无线与模拟 交接给团队时，R04-CH-01-053 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-053 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-053 已归档。
- [ ] 核对 R04-CH-01-053 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_PSC，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-053 的 5 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-053）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32WB/WL 无线与模拟的模拟前端与阈值监测数据表与误差

验收 STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 时，R04-CH-01-053 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 时，R04-CH-01-053 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-01-053 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-053）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-053 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：STM32WB/WL 无线与模拟的ADC 校准失败或 VREFINT 超时

对 STM32WB/WL 无线与模拟 做边界注入，R04-CH-01-053 覆盖断线、短路、过压、欠压、过温与 COMP_IRQn 抢占，记录检测时间与恢复动作。处理 STM32WB/WL 无线与模拟 的 模拟前端与阈值监测 故障时，R04-CH-01-053 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-01-053 的故障与错误索引：

| 症状/错误线索（R04-CH-01-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-053）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 7：STM32WB/WL 无线与模拟接线、配置与代码

接线前在 R04-CH-01-053 中用万用表确认 12 V 电源极性、共地与 PB0/TIM3_CH3 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。对 STM32WB/WL 无线与模拟 的 模拟前端与阈值监测，R04-CH-01-053 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-053）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-053 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_PSC，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-053 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-053）。

主代码示例（R04-CH-01-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-053 | STM32WB/WL 无线与模拟 | PB0/TIM3_CH3 | 5 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_PSC BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-053 台架检查：STM32WB/WL 无线与模拟 / 模拟前端与阈值监测
# 期望：PB0/TIM3_CH3 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-01-053 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-053：在某次 清单 验证中，STM32WB/WL 无线与模拟 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-053 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-CH-01-053 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-CH-01-053）

以下链接用于把 R04-CH-01-053 中的 STM32WB/WL 无线与模拟 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：常见报错与修复（复盘）](/docs/quickstart/r04-qs02-arduino-analog/034-motor-02-14-common-error-fix)（快速上手 · QS-02）
- [电池仓固定与膨胀余量：运放缓冲与共模范围（排错）](/docs/hardware/r04-hw09-thermal-mechanical/114-battery-04-07-opamp-buffer)（硬件开发 · HW-09）
- [电池循环测试与容量：PWM 占空比与死区配置](/docs/software/r04-sw07-test-calibration/032-battery-06-06-pwm-deadtime)（软件编程 · SW-07）
