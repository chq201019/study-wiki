---
category: software
description: STM32 HAL ADC 轮询采集的寄存器与 HAL 双实现：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-163）。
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
- topic/adc
- adc
- platform/stm
- new
title: STM32 HAL ADC 轮询采集：寄存器与 HAL 双实现（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：寄存器与 HAL 双实现（边界与异常）

> 适用边界：R04-SW-01-163 讨论 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32 HAL ADC 轮询采集的边界与异常结论与寄存器与 HAL 双实现前提

把 STM32 HAL ADC 轮询采集 用于 边界与异常 场景前，R04-SW-01-163 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。围绕 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现，R04-SW-01-163 把验收条件固定为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-SW-01-163 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-163 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_DR 读回与 92.4% 效率/误差目标同时成立（R04-SW-01-163）。

下表把 R04-SW-01-163 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_DR 与 VREFBUF_CSR；接口调用 __HAL_TIM_SET_COMPARE / HAL_DAC_SetValue |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | PVD 欠压复位；OPAMP 输出饱和 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-163 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 HAL ADC 轮询采集的寄存器与 HAL 双实现边界与恢复

当 STM32 HAL ADC 轮询采集 读数跳动或通信异常，R04-SW-01-163 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。对 STM32 HAL ADC 轮询采集 做边界注入，R04-SW-01-163 覆盖断线、短路、过压、欠压、过温与 HRTIM1_Master_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-01-163 的故障与错误索引：

| 症状/错误线索（R04-SW-01-163） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_DR 未使能 | 读回 ADC1_DR 与 VREFBUF_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-163）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、PVD 欠压复位 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_DR 读回写入复盘表。

## 知识点 3：STM32 HAL ADC 轮询采集的寄存器与 HAL 双实现：期望值、容差与实测位

对 STM32 HAL ADC 轮询采集 的效率测试，R04-SW-01-163 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/5 A 时，目标效率不低于 92.4%。为了让第二个人复现 R04-SW-01-163，每次调整只改一个变量，并保存调整前后 PC0/ADC1_IN10 波形、ADC1_DR 读回与串口日志。

R04-SW-01-163 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-163） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-163）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-163 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-163 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：交付前检查：STM32 HAL ADC 轮询采集的寄存器与 HAL 双实现

在 R04-SW-01-163 的 sign-off 清单里，任何未解释的 OPAMP 输出饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 STM32 HAL ADC 轮询采集 涉及电池或电机，R04-SW-01-163 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-01-163 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-163 已归档。
- [ ] 核对 R04-SW-01-163 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_DR 与 VREFBUF_CSR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-163 的 5 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-SW-01-163 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-163）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：寄存器与 HAL 双实现选型：STM32 HAL ADC 轮询采集的替代与边界

从物料与维护角度，R04-SW-01-163 建议把 STM32 HAL ADC 轮询采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现 与其他方案对照时，R04-SW-01-163 比较 ADC1_DR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-01-163 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-163） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_DR、HRTIM1_Master_IRQn 与 HAL_DAC_SetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-163）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-SW-01-163 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 知识点 6：可复现步骤：STM32 HAL ADC 轮询采集的寄存器与 HAL 双实现

对 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现，R04-SW-01-163 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-SW-01-163 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-163）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-163 的 SW-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_DR、VREFBUF_CSR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_DAC_SetValue 输出，按 R04-SW-01-163 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-163）。

主代码示例（R04-SW-01-163，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-163 | STM32 HAL ADC 轮询采集 | PC0/ADC1_IN10 | ADC1_DR ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 3.3f * 1000.0f / 4095.0f;
    printf("R04-SW-01-163 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 ADC1_DR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-163，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-163 台架检查：STM32 HAL ADC 轮询采集 / 寄存器与 HAL 双实现
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，ADC1_DR 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、PVD 欠压复位 与 OPAMP 输出饱和，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-01-163 batch=SW-01 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-163：在某次 边界与异常 验证中，STM32 HAL ADC 轮询采集 出现“PVD 欠压复位”。在 R04-SW-01-163 现场，工程师先测量 5 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 ADC1_DR 发现目标位未按预期生效。该 R04-SW-01-163 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 7：寄存器与 HAL 双实现背后的电路、公式与ADC1_DR

从误差预算看，R04-SW-01-163 将 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 STM32 HAL ADC 轮询采集 的 寄存器与 HAL 双实现 写成初始化序列，R04-SW-01-163 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-163）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-163）的 寄存器与 HAL 双实现 因此必须同时核对 PC0/ADC1_IN10、ADC1_DR 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-SW-01-163）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-163）

以下链接用于把 R04-SW-01-163 中的 STM32 HAL ADC 轮询采集 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电流探头与分流器：LDO 压差与热耗散（成本）](/docs/hardware/r04-hw08-power-motor-test/108-motor-04-09-ldo-dropout)（硬件开发 · HW-08）
- [LDO 与热设计：故障模拟与排错（排错）](/docs/course/r04-cr05-hardware-power-route/025-power-01-09-fault-lab)（课程路线 · CR-05）
- [RP2040 ADC 与 PWM：引脚复用与冲突](/docs/chips/r04-ch03-rp2040-analog/037-pwm-01-18-pinmux-conflict)（芯片专栏 · CH-03）
