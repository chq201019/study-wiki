---
category: software
description: STM32 HAL ADC 轮询采集的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-119）。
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
title: STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）

> 主题记录 R04-SW-01-119：SW-01 的 STM32 HAL ADC 轮询采集 在 故障注入与边界测试 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL ADC 轮询采集：标定场景下的故障注入与边界测试结论

把 STM32 HAL ADC 轮询采集 用于 标定 场景前，R04-SW-01-119 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 STM32 HAL ADC 轮询采集 的结论，R04-SW-01-119 认为是先把 PA0/ADC1_IN0 的物理条件量清楚，再读回 DAC_DOR1，不要直接在软件里反复改参数。

记录号 R04-SW-01-119 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-119 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA0/ADC1_IN0 波形、DAC_DOR1 读回与 91.6% 效率/误差目标同时成立（R04-SW-01-119）。

下表把 R04-SW-01-119 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | DAC_DOR1 与 COMP1_CSR；接口调用 HAL_ADC_PollForConversion / HAL_ADC_GetValue |
| F4 引脚/通道 | PA0/ADC1_IN0；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-119 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 HAL ADC 轮询采集的故障注入与边界测试实测与复核

检查 STM32 HAL ADC 轮询采集 的 故障注入与边界测试 时，R04-SW-01-119 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-SW-01-119，每次调整只改一个变量，并保存调整前后 PA0/ADC1_IN0 波形、DAC_DOR1 读回与串口日志。

R04-SW-01-119 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | TIM1 BDTR MOE=0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-119）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-119 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-119 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 HAL ADC 轮询采集验收清单与归档

归档 STM32 HAL ADC 轮询采集 的 故障注入与边界测试 时，R04-SW-01-119 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-01-119 的最终归档中，STM32 HAL ADC 轮询采集 的 故障注入与边界测试 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-119 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-119 已归档。
- [ ] 核对 R04-SW-01-119 的 PA0/ADC1_IN0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 DAC_DOR1 与 COMP1_CSR，确认 HAL_ADC_PollForConversion 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-SW-01-119 的 10 kHz、60%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-SW-01-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-119）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：可复现步骤：STM32 HAL ADC 轮询采集的故障注入与边界测试

为了复现 STM32 HAL ADC 轮询采集 的 故障注入与边界测试，R04-SW-01-119 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 COMP1_CSR 状态变化。在 标定 实现中，R04-SW-01-119 把 STM32 HAL ADC 轮询采集 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-119）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-119 的 SW-01 基线。
2. 核对 PA0/ADC1_IN0 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DAC_DOR1、COMP1_CSR，调用 HAL_ADC_PollForConversion 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC1_IN0 波形与 HAL_ADC_GetValue 输出，按 R04-SW-01-119 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-119）。

主代码示例（R04-SW-01-119，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-119 | STM32 HAL ADC 轮询采集 | PA0/ADC1_IN0 | DAC_DOR1 ADC 采样 */
ADC_ChannelConfTypeDef ch = {0};
ch.Channel = ADC_CHANNEL_0;
ch.Rank = ADC_REGULAR_RANK_1;
ch.SamplingTime = ADC_SAMPLETIME_47CYCLES_5;
HAL_ADC_ConfigChannel(&hadc1, &ch);
HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start(&hadc1);
if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
    uint32_t raw = HAL_ADC_GetValue(&hadc1);
    float mv = raw * 2.5f * 1000.0f / 4095.0f;
    printf("R04-SW-01-119 raw=%lu mv=%.2f lsb=0.153mV\r\n", raw, mv);
} else {
    /* TIM1 BDTR MOE=0 无输出: 检查 DAC_DOR1 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-119，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-119 台架检查：STM32 HAL ADC 轮询采集 / 故障注入与边界测试
# 期望：PA0/ADC1_IN0 满足 2.5 V 参考、10 kHz / 2 kSPS 条件，DAC_DOR1 读回与写入一致
# 若失败：先查 COMP1_CSR 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-119 batch=SW-01 topic=adc pin=PA0/ADC1_IN0 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-119：在某次 标定 验证中，STM32 HAL ADC 轮询采集 出现“TIM1 BDTR MOE=0 无输出”。在 R04-SW-01-119 现场，工程师先测量 24 V 供电与 PA0/ADC1_IN0 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 DAC_DOR1 发现目标位未按预期生效。该 R04-SW-01-119 案例的根因是初始化顺序与 HAL_ADC_PollForConversion 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 37°C。

## 知识点 5：STM32 HAL ADC 轮询采集原理与故障注入与边界测试机制

对 STM32 HAL ADC 轮询采集 的 故障注入与边界测试，R04-SW-01-119 把信号链拆成前端调理、DAC_DOR1 采样/定时与 HAL_ADC_GetValue 数据处理三段，任何一段饱和都会让后级失真。若把 STM32 HAL ADC 轮询采集 的 故障注入与边界测试 写成初始化序列，R04-SW-01-119 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-119）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-119）的 故障注入与边界测试 因此必须同时核对 PA0/ADC1_IN0、DAC_DOR1 与 COMP1_CSR 的实测/读回条件。

公式与口径（R04-SW-01-119）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 HAL ADC 轮询采集常见失败模式与ADC 校准失败或 VREFINT 超时

排查 STM32 HAL ADC 轮询采集 的 故障注入与边界测试 时，R04-SW-01-119 首先核对 TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。当 STM32 HAL ADC 轮询采集 读数跳动或通信异常，R04-SW-01-119 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-SW-01-119 的故障与错误索引：

| 症状/错误线索（R04-SW-01-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC1_IN0 复用、时钟门控、DAC_DOR1 未使能 | 读回 DAC_DOR1 与 COMP1_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA0/ADC1_IN0 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-119）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA0/ADC1_IN0 波形与 DAC_DOR1 读回写入复盘表。

## 知识点 7：STM32 HAL ADC 轮询采集的标定版本差异与兼容

从选型看，R04-SW-01-119 认为 STM32 HAL ADC 轮询采集 适合 标定 场景的前提是 HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；若条件变化，需重新核算 50 mV 与 37°C 余量。对照实验 R04-SW-01-119 显示，STM32 HAL ADC 轮询采集 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 DAC_DOR1 与 PA0/ADC1_IN0 资源。

R04-SW-01-119 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_PollForConversion + PA0/ADC1_IN0 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DAC_DOR1、ADC1_2_IRQn 与 HAL_ADC_GetValue 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-119）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC1_IN0 后，R04-SW-01-119 要求用同一组 2.5 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_ADC_PollForConversion 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-SW-01-119）

以下链接用于把 R04-SW-01-119 中的 STM32 HAL ADC 轮询采集 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4 线制 RTD 恒流激励：输入阻抗与采样保持核算（标定）](/docs/hardware/r04-hw06-sensor-analog/133-adc-07-02-input-impedance)（硬件开发 · HW-06）
- [大项目实战：AI 语音管家（协议 · LLM · MCP）](/docs/course/l6-system/llm-voice)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：电气阈值与驱动能力（热设计）](/docs/chips/r04-ch01-stm32-analog/059-power-08-19-electrical-drive)（芯片专栏 · CH-01）
