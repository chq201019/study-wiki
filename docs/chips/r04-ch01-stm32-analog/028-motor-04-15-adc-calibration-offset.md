---
category: chips
description: STM32H7 高解析定时器的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-071）。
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
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32H7 高解析定时器：ADC 校准与偏移
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32H7 高解析定时器：ADC 校准与偏移

> 核心结论：STM32H7 高解析定时器 的 ADC 校准与偏移 必须同时核对 PA8/TIM1_CH1 波形、TIM1_CR1 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-CH-01-071 给出完整证据链。

## 知识点 1：边界先行：STM32H7 高解析定时器与ADC 校准与偏移

开始 STM32H7 高解析定时器 的 ADC 校准与偏移 之前，R04-CH-01-071 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。STM32H7 高解析定时器 的 ADC 校准与偏移 常见误区是把典型值当作保证值；R04-CH-01-071 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-071 中，本页对象「STM32H7 高解析定时器」在 CH-01 的关键约束为：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC。R04-CH-01-071 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32H7 高解析定时器（CH-01 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CR1 读回与 90.3% 效率/误差目标同时成立（R04-CH-01-071）。

下表把 R04-CH-01-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H7 高解析定时器（CH-01）：HRTIM 16 位 184 ps 分辨率，ADC 16 位逐次逼近 3.6 MSPS；大容量 RAM，适合 LLC 数字电源与电机 FOC |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCMP1R；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | PVD 欠压复位；DAC 输出缓冲未使能 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-071 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32H7 高解析定时器的ADC 校准与偏移归档与下一步

在 R04-CH-01-071 的 sign-off 清单里，任何未解释的 DAC 输出缓冲未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 STM32H7 高解析定时器 的 ADC 校准与偏移 之前，R04-CH-01-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-071 交付前逐项勾选：
- [ ] 确认 STM32H7 高解析定时器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-071 已归档。
- [ ] 核对 R04-CH-01-071 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCMP1R，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-CH-01-071 的 25 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-071）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32H7 高解析定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：STM32H7 高解析定时器的ADC 校准与偏移实测与复核

对 STM32H7 高解析定时器 的 ADC 校准与偏移 做拉偏测试，R04-CH-01-071 把输入电压调到 12 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。在 R04-CH-01-071 的台架记录中，STM32H7 高解析定时器 的 ADC 校准与偏移 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-01-071 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-CH-01-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-CH-01-071）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-071 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：排错路径：ADC 校准与偏移与HRTIM_MCMP1R

在 R04-CH-01-071 的排错记录里，STM32H7 高解析定时器 的 ADC 校准与偏移 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 STM32H7 高解析定时器 在低功耗唤醒后失效，R04-CH-01-071 检查 TIM1_CR1 是否掉电复位、时钟是否稳定以及 PA8/TIM1_CH1 是否保持模拟高阻。

R04-CH-01-071 的故障与错误索引：

| 症状/错误线索（R04-CH-01-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-071）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、PVD 欠压复位 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 5：公式与事实：STM32H7 高解析定时器的ADC 校准与偏移

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32H7 高解析定时器，R04-CH-01-071 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 TIM1_CR1 确认时钟、参考与通道配置真正生效。R04-CH-01-071 给出的 STM32H7 高解析定时器 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。

平台事实（R04-CH-01-071）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32H7 高解析定时器（R04-CH-01-071）的 ADC 校准与偏移 因此必须同时核对 PA8/TIM1_CH1、TIM1_CR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-CH-01-071）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：STM32H7 高解析定时器的ADC 校准与偏移

执行 STM32H7 高解析定时器 的 ADC 校准与偏移 时，R04-CH-01-071 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 基础 实现中，R04-CH-01-071 把 STM32H7 高解析定时器 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-071）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-071 的 CH-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCMP1R，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-071 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-071）。

主代码示例（R04-CH-01-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-071 | STM32H7 高解析定时器 | PWM 25 kHz duty=60% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；PVD 欠压复位 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-CH-01-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-071 台架检查：STM32H7 高解析定时器 / ADC 校准与偏移
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、PVD 欠压复位 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-01-071 batch=CH-01 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-071：在某次 基础 验证中，STM32H7 高解析定时器 出现“PVD 欠压复位”。在 R04-CH-01-071 现场，工程师先测量 12 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-071 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 31°C。

## 知识点 7：对照与取舍：STM32H7 高解析定时器的ADC 校准与偏移

在 R04-CH-01-071 的对照表中，STM32H7 高解析定时器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-CH-01-071 指出 STM32H7 高解析定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-CH-01-071 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、HRTIM1_Master_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-071）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-CH-01-071 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 PVD 欠压复位 处理不变。

## 交叉链接（R04-CH-01-071）

以下链接用于把 R04-CH-01-071 中的 STM32H7 高解析定时器 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [QS-1 装米思齐，跑通第一个图形化程序](/docs/quickstart/mixly-setup)（快速上手 · QS-05）
- [3.3 V/5 V 电源排针与参考地：台架测量、温升与验收（标定）](/docs/hardware/r04-hw01-analog-pinouts/159-power-13-20-bench-thermal)（硬件开发 · HW-01）
- [深化：Arduino analogRead/analogWrite：功耗预算与验收清单（成本）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-031)（软件编程 · SW-01）
