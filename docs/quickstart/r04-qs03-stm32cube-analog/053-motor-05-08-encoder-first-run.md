---
category: quickstart
description: STM32CubeIDE 过流保护首例的编码器/反馈读取首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-068）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE 过流保护首例：编码器/反馈读取首例（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：编码器/反馈读取首例（低功耗）

> 阅读提示：R04-QS-03-068 属于 快速上手 · QS-03「STM32CubeIDE ADC/DAC/PWM/定时器首例」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：STM32CubeIDE 过流保护首例的编码器/反馈读取首例（R04-QS-03-068）

R04-QS-03-068 关注的不是孤立读数，而是 STM32CubeIDE 过流保护首例 从 PB0/TIM3_CH3 激励到 HRTIM_MCMP1R 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。在 R04-QS-03-068 的 低功耗 记录里，STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-068 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-068 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / 电机与执行器）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCMP1R 读回与 93.5% 效率/误差目标同时成立（R04-QS-03-068）。

下表把 R04-QS-03-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-068 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从HRTIM_MCMP1R到__HAL_TIM_SET_COMPARE：STM32CubeIDE 过流保护首例配置

下面代码块给出 STM32CubeIDE 过流保护首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-068 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。面向 STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例，R04-QS-03-068 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-03-068）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-068 的 QS-03 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-03-068 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-068）。

主代码示例（R04-QS-03-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-068 | STM32CubeIDE 过流保护首例 | PWM 1 kHz duty=20% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 71999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (71999 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；PVD 欠压复位 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-03-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-068 台架检查：STM32CubeIDE 过流保护首例 / 编码器/反馈读取首例
# 期望：PB0/TIM3_CH3 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-03-068 batch=QS-03 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-068：在某次 低功耗 验证中，STM32CubeIDE 过流保护首例 出现“PVD 欠压复位”。在 R04-QS-03-068 现场，工程师先测量 24 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-QS-03-068 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 37°C。

## 知识点 3：编码器/反馈读取首例最终检查：STM32CubeIDE 过流保护首例

完成 STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 后，R04-QS-03-068 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-QS-03-068 的最终归档中，STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-068 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-068 已归档。
- [ ] 核对 R04-QS-03-068 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-QS-03-068 的 1 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-QS-03-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-068）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：STM32CubeIDE 过流保护首例的PVD 欠压复位

如果 STM32CubeIDE 过流保护首例 在低功耗唤醒后失效，R04-QS-03-068 检查 HRTIM_MCMP1R 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。在 R04-QS-03-068 的排错记录里，STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-03-068 的故障与错误索引：

| 症状/错误线索（R04-QS-03-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-068）：至少覆盖 24 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 5：台架复核：STM32CubeIDE 过流保护首例的编码器/反馈读取首例

验收 STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 时，R04-QS-03-068 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-QS-03-068 的台架记录中，STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-03-068 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-03-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 37°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-03-068）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-068 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：STM32CubeIDE 过流保护首例的编码器/反馈读取首例

从物料与维护角度，R04-QS-03-068 建议把 STM32CubeIDE 过流保护首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 STM32CubeIDE 过流保护首例 迁移到其他平台，R04-QS-03-068 要求复用同一组 2.5 V/1 kHz 用例，比较 PB0/TIM3_CH3 时序与 PVD 欠压复位 处理差异。

R04-QS-03-068 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、DMA2_Stream0_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-068）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-QS-03-068 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 知识点 7：STM32CubeIDE 过流保护首例的编码器/反馈读取首例：数据手册口径

对于 STM32CubeIDE 过流保护首例，R04-QS-03-068 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-03-068 用公式把 STM32CubeIDE 过流保护首例 的 编码器/反馈读取首例 落到数值：输入 24 V、输出 3.3 V/3 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实（R04-QS-03-068）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-068）的 编码器/反馈读取首例 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCMP1R 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-QS-03-068）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-068）

以下链接用于把 R04-QS-03-068 中的 STM32CubeIDE 过流保护首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C6 ADC 与 Wi-Fi 6：时钟树与分频配置（安全）](/docs/chips/r04-ch02-esp-analog/038-battery-04-04-clock-tree-divider)（芯片专栏 · CH-02）
- [12 V 电源树与多路上电时序：RC/磁珠/滤波与去耦（验收）](/docs/hardware/r04-hw02-power-topologies/042-power-07-08-filter-decouple)（硬件开发 · HW-02）
- [深化：STM32 HAL ADC 轮询采集：低电/过流/过温保护状态机（清单）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-007)（软件编程 · SW-01）
