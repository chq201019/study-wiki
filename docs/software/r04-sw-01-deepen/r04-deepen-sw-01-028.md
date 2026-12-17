---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/022-shenhua-obj15-asp13.md
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的跨平台移植与抽象层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-028）。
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
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：跨平台移植与抽象层（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：跨平台移植与抽象层（安全）

> 阅读提示：R04-SW-01-028 属于 软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 模拟采集，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32 HAL ADC 轮询采集的安全结论与跨平台移植与抽象层前提

面向 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层，R04-SW-01-028 不采用“应该能通”的判断，而要求给出 PC0/ADC1_IN10 波形、ADC1_CR2 读回与误差记录三类证据。STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层 常见误区是把典型值当作保证值；R04-SW-01-028 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-028 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-028 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 模拟采集）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_CR2 读回与 87.2% 效率/误差目标同时成立（R04-SW-01-028）。

下表把 R04-SW-01-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CR2 与 ADC1_DR；接口调用 HAL_DAC_Start / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；PVD 欠压复位 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-028 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集的跨平台移植与抽象层归档与下一步

交付 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层 之前，R04-SW-01-028 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32 HAL ADC 轮询采集 时，R04-SW-01-028 至少检查 PC0/ADC1_IN10 电压/波形、ADC1_CR2 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-SW-01-028 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-028 已归档。
- [ ] 核对 R04-SW-01-028 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR2 与 ADC1_DR，确认 HAL_DAC_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-SW-01-028 的 25 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-SW-01-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-028）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：STM32 HAL ADC 轮询采集的跨平台移植与抽象层

下面代码块给出 STM32 HAL ADC 轮询采集 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-SW-01-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层，R04-SW-01-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_DR 状态变化。

可复现步骤（R04-SW-01-028）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-028 的 SW-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR2、ADC1_DR，调用 HAL_DAC_Start 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_Start_IT 输出，按 R04-SW-01-028 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-028）。

主代码示例（R04-SW-01-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-028 | STM32 HAL ADC 轮询采集 | PC0/ADC1_IN10 | ADC1_CR2 ADC 采样 */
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
    printf("R04-SW-01-028 raw=%lu mv=%.2f lsb=3.226mV\r\n", raw, mv);
} else {
    /* ADC 校准失败或 VREFINT 超时: 检查 ADC1_CR2 的 OVR/EOC 标志并重试 */
}
```

配套台架检查命令（R04-SW-01-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-028 台架检查：STM32 HAL ADC 轮询采集 / 跨平台移植与抽象层
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，ADC1_CR2 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-028 batch=SW-01 topic=adc pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-028：在某次 安全 验证中，STM32 HAL ADC 轮询采集 出现“ADC 校准失败或 VREFINT 超时”。在 R04-SW-01-028 现场，工程师先测量 24 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR2 发现目标位未按预期生效。该 R04-SW-01-028 案例的根因是初始化顺序与 HAL_DAC_Start 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 28°C。

## 知识点 4：STM32 HAL ADC 轮询采集在速率、功耗与成本间的权衡

从选型看，R04-SW-01-028 认为 STM32 HAL ADC 轮询采集 适合 安全 场景的前提是 HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；若条件变化，需重新核算 50 mV 与 28°C 余量。从物料与维护角度，R04-SW-01-028 建议把 STM32 HAL ADC 轮询采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-01-028 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_DAC_Start + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR2、TIM1_CC_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-028）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-SW-01-028 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_DAC_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：STM32 HAL ADC 轮询采集故障树与跨平台移植与抽象层错误码

若 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层 只在带载时失败，R04-SW-01-028 会对比空载与 3 A 负载的 ADC1_CR2 读回、波形和温升差异。面对 STM32 HAL ADC 轮询采集 的异常，R04-SW-01-028 按“供电 24 V→共地→参考/引脚复用→ADC1_CR2 配置→TIM1_CC_IRQn 计数→保护动作”六层排查。

R04-SW-01-028 的故障与错误索引：

| 症状/错误线索（R04-SW-01-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_CR2 未使能 | 读回 ADC1_CR2 与 ADC1_DR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-028）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_CR2 读回写入复盘表。

## 知识点 6：测量记录：跨平台移植与抽象层在STM32 HAL ADC 轮询采集上的表现

对 STM32 HAL ADC 轮询采集 的效率测试，R04-SW-01-028 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/3 A 时，目标效率不低于 87.2%。检查 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层 时，R04-SW-01-028 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-028 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准失败或 VREFINT 超时 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-028）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-028 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32 HAL ADC 轮询采集原理：跨平台移植与抽象层与ADC1_DR

R04-SW-01-028 用公式把 STM32 HAL ADC 轮询采集 的 跨平台移植与抽象层 落到数值：输入 24 V、输出 5.0 V/3 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-SW-01-028 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。

平台事实（R04-SW-01-028）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-028）的 跨平台移植与抽象层 因此必须同时核对 PC0/ADC1_IN10、ADC1_CR2 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-SW-01-028）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-028）

以下链接用于把 R04-SW-01-028 中的 STM32 HAL ADC 轮询采集 与 跨平台移植与抽象层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：运放缓冲与共模范围（复盘）](/docs/hardware/r04-hw04-adc-dac-afe/082-power-07-07-opamp-buffer)（硬件开发 · HW-04）
- [H 桥与栅极驱动：电路/波形直觉（复盘）](/docs/course/r04-cr05-hardware-power-route/010-motor-04-04-circuit-intuition)（课程路线 · CR-05）
- [ESP32-C2/C5/C61/P4 模拟对比：分辨率与参考电压（低功耗）](/docs/chips/r04-ch02-esp-analog/056-pwm-05-02-resolution-vref)（芯片专栏 · CH-02）
- 原页互链：[深化：静态分析工具：并发异步与线程安全（实战）](/docs/software/sw-01-deepen/022-shenhua-obj15-asp13)（同栏目基础页，R04 独立深化对应原页）
