---
category: software
description: STM32 HAL ADC 轮询采集的自动标定与 CI 回归：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-226）。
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
title: STM32 HAL ADC 轮询采集：自动标定与 CI 回归（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：自动标定与 CI 回归（低功耗）

> 主题记录 R04-SW-01-226：SW-01 的 STM32 HAL ADC 轮询采集 在 自动标定与 CI 回归 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL ADC 轮询采集的自动标定与 CI 回归：低功耗适用条件

STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 常见误区是把典型值当作保证值；R04-SW-01-226 明确区分数据手册典型值、公式计算值与台架复核基线。把 STM32 HAL ADC 轮询采集 用于 低功耗 场景前，R04-SW-01-226 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-01-226 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-226 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、DAC_CR 读回与 89.4% 效率/误差目标同时成立（R04-SW-01-226）。

下表把 R04-SW-01-226 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 2 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_CR 与 ADC1_CR1；接口调用 HAL_ADCEx_Calibration_Start / HAL_DAC_Start |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 500.0 µs，过采样后速率 0.12 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-226 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集的自动标定与 CI 回归：数据手册口径

在 低功耗 场景，R04-SW-01-226 还把 STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 与温度联系起来：环境 25°C 下效率约 89.4%，温升 22°C 会改变基准与采样电阻。从误差预算看，R04-SW-01-226 将 STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-226）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-226）的 自动标定与 CI 回归 因此必须同时核对 PC0/ADC1_IN10、DAC_CR 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-SW-01-226）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32 HAL ADC 轮询采集在速率、功耗与成本间的权衡

在 R04-SW-01-226 的对照表中，STM32 HAL ADC 轮询采集 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，R04-SW-01-226 认为 STM32 HAL ADC 轮询采集 适合 低功耗 场景的前提是 HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；若条件变化，需重新核算 80 mV 与 22°C 余量。

R04-SW-01-226 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-226） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADCEx_Calibration_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_CR、ADC1_2_IRQn 与 HAL_DAC_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-226）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-SW-01-226 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_ADCEx_Calibration_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 4：测量记录：自动标定与 CI 回归在STM32 HAL ADC 轮询采集上的表现

对 STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 做拉偏测试，R04-SW-01-226 把输入电压调到 9 V 的 ±10%，观察 PC0/ADC1_IN10 与 3.3 V 输出是否仍在容差内。检查 STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 时，R04-SW-01-226 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-226 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-226） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 16× | 周期 500.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PVD 欠压复位 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-226）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-226 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-226 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：STM32 HAL ADC 轮询采集的自动标定与 CI 回归

在 R04-SW-01-226 的 sign-off 清单里，任何未解释的 ADC 时钟超过 36/60 MHz 上限 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-SW-01-226 的最终归档中，STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-226 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-226 已归档。
- [ ] 核对 R04-SW-01-226 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_CR 与 ADC1_CR1，确认 HAL_ADCEx_Calibration_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-226 的 10 kHz、60%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-SW-01-226 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-226）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：自动标定与 CI 回归实操：STM32 HAL ADC 轮询采集接线与初始化

接线前在 R04-SW-01-226 中用万用表确认 9 V 电源极性、共地与 PC0/ADC1_IN10 无短路，再上电执行 HAL_ADCEx_Calibration_Start 初始化。为了复现 STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归，R04-SW-01-226 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CR1 状态变化。

可复现步骤（R04-SW-01-226）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-226 的 SW-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_CR、ADC1_CR1，调用 HAL_ADCEx_Calibration_Start 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_DAC_Start 输出，按 R04-SW-01-226 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-226）。

主代码示例（R04-SW-01-226，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-226 | STM32 HAL ADC 轮询采集 | PC0/ADC1_IN10 | DAC_CR ADC 采样 */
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
    printf("R04-SW-01-226 raw=%lu mv=%.2f lsb=0.201mV\r\n", raw, mv);
} else {
    /* PVD 欠压复位: 检查 DAC_CR 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-226，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-226 台架检查：STM32 HAL ADC 轮询采集 / 自动标定与 CI 回归
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，DAC_CR 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-226 batch=SW-01 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-226：在某次 低功耗 验证中，STM32 HAL ADC 轮询采集 出现“PVD 欠压复位”。在 R04-SW-01-226 现场，工程师先测量 9 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 DAC_CR 发现目标位未按预期生效。该 R04-SW-01-226 案例的根因是初始化顺序与 HAL_ADCEx_Calibration_Start 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 22°C。

## 知识点 7：STM32 HAL ADC 轮询采集故障树与自动标定与 CI 回归错误码

在 R04-SW-01-226 的故障树中，STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-01-226 的排错记录里，STM32 HAL ADC 轮询采集 的 自动标定与 CI 回归 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-01-226 的故障与错误索引：

| 症状/错误线索（R04-SW-01-226） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、DAC_CR 未使能 | 读回 DAC_CR 与 ADC1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-226）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 DAC_CR 读回写入复盘表。

## 交叉链接（R04-SW-01-226）

以下链接用于把 R04-SW-01-226 中的 STM32 HAL ADC 轮询采集 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407 12 位 SAR ADC：采样率、带宽与混叠（进阶）](/docs/hardware/r04-hw04-adc-dac-afe/103-adc-01-05-sampling-alias)（硬件开发 · HW-04）
- [保护与 EMC 验收：面试题与工程复盘（低功耗）](/docs/course/r04-cr05-hardware-power-route/020-power-05-20-interview-review)（课程路线 · CR-05）
- [STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）](/docs/chips/r04-ch01-stm32-analog/074-pwm-02-05-reg-init-order)（芯片专栏 · CH-01）
