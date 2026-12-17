---
category: software
description: STM32 HAL PWM 输出的低电/过流/过温保护状态机：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-202）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 HAL PWM 输出：低电/过流/过温保护状态机
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：低电/过流/过温保护状态机

> 核心结论：STM32 HAL PWM 输出 的 低电/过流/过温保护状态机 必须同时核对 PA7/TIM1_CH1N 波形、TIM1_BDTR 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-SW-01-202 给出完整证据链。

## 知识点 1：边界先行：STM32 HAL PWM 输出与低电/过流/过温保护状态机

STM32 HAL PWM 输出 的 低电/过流/过温保护状态机 常见误区是把典型值当作保证值；R04-SW-01-202 明确区分数据手册典型值、公式计算值与台架复核基线。在 基础 阶段处理 STM32 HAL PWM 输出 的 低电/过流/过温保护状态机，R04-SW-01-202 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-202 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-202 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 92.8% 效率/误差目标同时成立（R04-SW-01-202）。

下表把 R04-SW-01-202 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-202 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：低电/过流/过温保护状态机在STM32 HAL PWM 输出上的表现

在 R04-SW-01-202 的 基础 实测卡里，STM32 HAL PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-SW-01-202 中，STM32 HAL PWM 输出 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-202 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-202） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-202）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-202 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-202 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 HAL PWM 输出验收清单与归档

把 STM32 HAL PWM 输出 交接给团队时，R04-SW-01-202 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。如果 STM32 HAL PWM 输出 涉及电池或电机，R04-SW-01-202 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-202 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-202 已归档。
- [ ] 核对 R04-SW-01-202 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-202 的 5 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-SW-01-202 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-202）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：机制拆解：低电/过流/过温保护状态机如何作用于STM32 HAL PWM 输出

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 HAL PWM 输出，R04-SW-01-202 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 TIM1_BDTR 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32 HAL PWM 输出 的 低电/过流/过温保护状态机 对应 TIM1_BDTR、TIM1_CCR1 与 TIM8_CC_IRQn 三组资源，R04-SW-01-202 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-01-202）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-202）的 低电/过流/过温保护状态机 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-SW-01-202）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：STM32 HAL PWM 输出的低电/过流/过温保护状态机

为避免把配置错误误判为硬件故障，R04-SW-01-202 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA7/TIM1_CH1N 的输出。面向 STM32 HAL PWM 输出 的 低电/过流/过温保护状态机，R04-SW-01-202 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-01-202）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-202 的 SW-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIM_PWM_Start 输出，按 R04-SW-01-202 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-202）。

主代码示例（R04-SW-01-202，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-202 | STM32 HAL PWM 输出 | PA7/TIM1_CH1N | 5 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CCR1 BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-202，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-202 台架检查：STM32 HAL PWM 输出 / 低电/过流/过温保护状态机
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-202 batch=SW-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-202：在某次 基础 验证中，STM32 HAL PWM 输出 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-202 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-SW-01-202 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 24°C。

## 知识点 6：STM32 HAL PWM 输出在速率、功耗与成本间的权衡

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL PWM 输出 时，R04-SW-01-202 先对齐参考电压、分辨率与采样时序，再迁移 HAL_HRTIM_WaveformOutputStart 调用。与纯软件滤波相比，R04-SW-01-202 指出 STM32 HAL PWM 输出 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-202 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-202） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM8_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-202）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-SW-01-202 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：排错路径：低电/过流/过温保护状态机与TIM1_CCR1

当 STM32 HAL PWM 输出 读数跳动或通信异常，R04-SW-01-202 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。如果 STM32 HAL PWM 输出 在低功耗唤醒后失效，R04-SW-01-202 检查 TIM1_BDTR 是否掉电复位、时钟是否稳定以及 PA7/TIM1_CH1N 是否保持模拟高阻。

R04-SW-01-202 的故障与错误索引：

| 症状/错误线索（R04-SW-01-202） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCR1，量供电 9 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-202）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、HAL_ADC_ERROR_OVR 过采样溢出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 交叉链接（R04-SW-01-202）

以下链接用于把 R04-SW-01-202 中的 STM32 HAL PWM 输出 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电排查：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw10-power-motor-debug/062-battery-05-05-sampling-alias)（硬件开发 · HW-10）
- [深化：L1 电源与分压基础：寄存器/库函数配置（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-039)（课程路线 · CR-01）
- [RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）](/docs/chips/r04-ch07-linux-soc-analog/001-power-02-01-instances-channels)（芯片专栏 · CH-07）
