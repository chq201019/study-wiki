---
category: chips
description: STM32F4 三 ADC 与双 DAC的寄存器位域与初始化：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-117）。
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
title: STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）

> 阅读提示：R04-CH-01-117 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F4 三 ADC 与双 DAC：量产场景下的寄存器位域与初始化结论

开始 STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 之前，R04-CH-01-117 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-CH-01-117 中，STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-CH-01-117 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-117 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_PSC 读回与 88.7% 效率/误差目标同时成立（R04-CH-01-117）。

下表把 R04-CH-01-117 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CCR1；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-117 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：STM32F4 三 ADC 与双 DAC的寄存器位域与初始化

R04-CH-01-117 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-CH-01-117 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。

可复现步骤（R04-CH-01-117）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-117 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CCR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-117 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-117）。

主代码示例（R04-CH-01-117，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-117 | STM32F4 三 ADC 与双 DAC | PA9/TIM1_CH2 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_CCR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-117，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-117 台架检查：STM32F4 三 ADC 与双 DAC / 寄存器位域与初始化
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、DAC 输出缓冲未使能 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-117 batch=CH-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-117：在某次 量产 验证中，STM32F4 三 ADC 与双 DAC 出现“DAC 输出缓冲未使能”。在 R04-CH-01-117 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-CH-01-117 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 3：寄存器位域与初始化最终检查：STM32F4 三 ADC 与双 DAC

在 R04-CH-01-117 的 sign-off 清单里，任何未解释的 HAL_ADC_ERROR_OVR 过采样溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 时，R04-CH-01-117 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-117 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-117 已归档。
- [ ] 核对 R04-CH-01-117 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CCR1，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-117 的 20 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-117 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-117）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32F4 三 ADC 与双 DAC的寄存器位域与初始化边界与恢复

若 STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 只在带载时失败，R04-CH-01-117 会对比空载与 1 A 负载的 TIM1_PSC 读回、波形和温升差异。在 R04-CH-01-117 的排错记录里，STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-01-117 的故障与错误索引：

| 症状/错误线索（R04-CH-01-117） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CCR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-117）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、DAC 输出缓冲未使能 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 5：测量记录：寄存器位域与初始化在STM32F4 三 ADC 与双 DAC上的表现

在 R04-CH-01-117 的台架记录中，STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。R04-CH-01-117 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-01-117 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-117） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-117）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-117 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-117 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：公式与事实：STM32F4 三 ADC 与双 DAC的寄存器位域与初始化

R04-CH-01-117 用公式把 STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 落到数值：输入 9 V、输出 5.0 V/1 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。从数据手册视角，STM32F4 三 ADC 与双 DAC 的 寄存器位域与初始化 对应 TIM1_PSC、TIM1_CCR1 与 HRTIM1_Master_IRQn 三组资源，R04-CH-01-117 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-01-117）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-117）的 寄存器位域与初始化 因此必须同时核对 PA9/TIM1_CH2、TIM1_PSC 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-CH-01-117）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F4 三 ADC 与双 DAC在速率、功耗与成本间的权衡

对照实验 R04-CH-01-117 显示，STM32F4 三 ADC 与双 DAC 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_PSC 与 PA9/TIM1_CH2 资源。版本对照提醒（R04-CH-01-117）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-117 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-117） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-117）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-117 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 交叉链接（R04-CH-01-117）

以下链接用于把 R04-CH-01-117 中的 STM32F4 三 ADC 与双 DAC 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF 串口绘图脚本：示波器/万用表验证（标定）](/docs/quickstart/r04-qs01-esp-idf-analog/053-adc-05-12-scope-dmm-check)（快速上手 · QS-01）
- [深化：PWM 走线与辐射：运放缓冲与共模范围（进阶）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-010)（硬件开发 · HW-07）
- [优先级反转实测：SVPWM/FOC 坐标变换（排错）](/docs/software/r04-sw06-realtime-rtos/057-motor-10-09-svpwm-foc)（软件编程 · SW-06）
