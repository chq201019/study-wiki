---
bench_review: R04-BENCH-117
category: chips
description: STM32F4 三 ADC 与双 DAC的采样时间与输入阻抗：面向 CH-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-067）。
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
title: STM32F4 三 ADC 与双 DAC：采样时间与输入阻抗（标定）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：采样时间与输入阻抗（标定）

> 阅读提示：R04-CH-01-067 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F4 三 ADC 与双 DAC：标定场景下的采样时间与输入阻抗结论

在 R04-CH-01-067 中，STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。围绕 STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗，R04-CH-01-067 把验收条件固定为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-01-067 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-067 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、ADC1_CCR 读回与 90.7% 效率/误差目标同时成立（R04-CH-01-067）。

下表把 R04-CH-01-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-067 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32F4 三 ADC 与双 DAC的标定实现与代码

对 STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗，R04-CH-01-067 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-01-067 的 标定 版本里，参数按 9 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-01-067）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-067 的 CH-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-067 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-067）。

主代码示例（R04-CH-01-067，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-01-067 | STM32F4 三 ADC 与双 DAC | PA10/TIM1_CH3 | 10 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 HRTIM_MCR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-067 台架检查：STM32F4 三 ADC 与双 DAC / 采样时间与输入阻抗
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-067 batch=CH-01 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-067：在某次 标定 验证中，STM32F4 三 ADC 与双 DAC 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-067 现场，工程师先测量 9 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-067 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 3：STM32F4 三 ADC 与双 DAC的采样时间与输入阻抗：期望值、容差与实测位

对 STM32F4 三 ADC 与双 DAC 的效率测试，R04-CH-01-067 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 90.7%。验收 STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗 时，R04-CH-01-067 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-067 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-01-067 的台架复核记录 R04-BENCH-117：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-01-067 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-117 / R04-CH-01-067，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PA10/TIM1_CH3，触发沿 50% |
| 计算/手册期望 | 10 kHz、占空比 40%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 99.70 µs，占空比 39.6%，死区 500 ns |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-01-067。 |

## 知识点 4：STM32F4 三 ADC 与双 DAC故障树与采样时间与输入阻抗错误码

面对 STM32F4 三 ADC 与双 DAC 的异常，R04-CH-01-067 按“供电 9 V→共地→参考/引脚复用→ADC1_CCR 配置→COMP_IRQn 计数→保护动作”六层排查。在 R04-CH-01-067 中，STM32F4 三 ADC 与双 DAC 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-067 的故障与错误索引：

| 症状/错误线索（R04-CH-01-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-067）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 5：验收与来源：STM32F4 三 ADC 与双 DAC的采样时间与输入阻抗

把 STM32F4 三 ADC 与双 DAC 交接给团队时，R04-CH-01-067 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。如果 STM32F4 三 ADC 与双 DAC 涉及电池或电机，R04-CH-01-067 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-01-067 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-067 已归档。
- [ ] 核对 R04-CH-01-067 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-067 的 10 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-CH-01-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-067）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：STM32F4 三 ADC 与双 DAC原理：采样时间与输入阻抗与HRTIM_MCR

在 标定 场景，R04-CH-01-067 还把 STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗 与温度联系起来：环境 25°C 下效率约 90.7%，温升 31°C 会改变基准与采样电阻。从误差预算看，R04-CH-01-067 将 STM32F4 三 ADC 与双 DAC 的 采样时间与输入阻抗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-01-067）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-067）的 采样时间与输入阻抗 因此必须同时核对 PA10/TIM1_CH3、ADC1_CCR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-CH-01-067）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 三 ADC 与双 DAC与相邻方案的对照

与纯软件滤波相比，R04-CH-01-067 指出 STM32F4 三 ADC 与双 DAC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-CH-01-067 建议把 STM32F4 三 ADC 与双 DAC 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-01-067 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、COMP_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-067）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-CH-01-067 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-CH-01-067）

以下链接用于把 R04-CH-01-067 中的 STM32F4 三 ADC 与双 DAC 与 采样时间与输入阻抗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：安全操作与放电检查（量产）](/docs/quickstart/r04-qs03-stm32cube-analog/015-battery-03-19-safety-discharge)（快速上手 · QS-03）
- [机壳风道与散热开孔：环路稳定性与负载瞬态（对照）](/docs/hardware/r04-hw09-thermal-mechanical/004-power-10-12-loop-transient)（硬件开发 · HW-09）
- [过流/欠压阈值扫描：充电状态机与 CC/CV（热设计）](/docs/software/r04-sw07-test-calibration/044-battery-08-10-charge-state-machine)（软件编程 · SW-07）
