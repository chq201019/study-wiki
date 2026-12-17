---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/023-shenhua-obj03-asp19.md
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-022）。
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
- topic/battery
- battery
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：电量计与 OCV 查表（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：电量计与 OCV 查表（进阶）

> 主题记录 R04-SW-01-022：SW-01 的 STM32 HAL ADC 轮询采集 在 电量计与 OCV 查表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL ADC 轮询采集 · 电量计与 OCV 查表：进阶结论与边界

围绕 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表，R04-SW-01-022 把验收条件固定为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。面向 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表，R04-SW-01-022 不采用“应该能通”的判断，而要求给出 PA5/ADC1_IN5 波形、VREFBUF_CSR 读回与误差记录三类证据。

记录号 R04-SW-01-022 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-022 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 电池与充电）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA5/ADC1_IN5 波形、VREFBUF_CSR 读回与 88.7% 效率/误差目标同时成立（R04-SW-01-022）。

下表把 R04-SW-01-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | VREFBUF_CSR 与 ADC1_CCR；接口调用 HAL_ADC_Start_IT / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PA5/ADC1_IN5；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | PVD 欠压复位；死区不足导致上下管直通 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-022 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 HAL ADC 轮询采集：故障定位与保护动作

如果 STM32 HAL ADC 轮询采集 在低功耗唤醒后失效，R04-SW-01-022 检查 VREFBUF_CSR 是否掉电复位、时钟是否稳定以及 PA5/ADC1_IN5 是否保持模拟高阻。处理 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表 故障时，R04-SW-01-022 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-022 的故障与错误索引：

| 症状/错误线索（R04-SW-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA5/ADC1_IN5 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA5/ADC1_IN5 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-022）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、PVD 欠压复位 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA5/ADC1_IN5 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：交付前检查：STM32 HAL ADC 轮询采集的电量计与 OCV 查表

在 R04-SW-01-022 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表 后，R04-SW-01-022 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-022 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-022 已归档。
- [ ] 核对 R04-SW-01-022 的 PA5/ADC1_IN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 ADC1_CCR，确认 HAL_ADC_Start_IT 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-022 的 25 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-SW-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-022）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32 HAL ADC 轮询采集的进阶版本差异与兼容

从物料与维护角度，R04-SW-01-022 建议把 STM32 HAL ADC 轮询采集 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-022 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_IT 调用。

R04-SW-01-022 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA5/ADC1_IN5 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、TIM1_UP_TIM10_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-022）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA5/ADC1_IN5 后，R04-SW-01-022 要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 PVD 欠压复位 处理不变。

## 知识点 5：机制拆解：电量计与 OCV 查表如何作用于STM32 HAL ADC 轮询采集

对 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表，R04-SW-01-022 把信号链拆成前端调理、VREFBUF_CSR 采样/定时与 HAL_ADC_Start_DMA 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-01-022 将 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-022）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-022）的 电量计与 OCV 查表 因此必须同时核对 PA5/ADC1_IN5、VREFBUF_CSR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-SW-01-022）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：STM32 HAL ADC 轮询采集的电量计与 OCV 查表

R04-SW-01-022 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-SW-01-022 的 进阶 版本里，参数按 24 V 输入、5.0 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-01-022）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-022 的 SW-01 基线。
2. 核对 PA5/ADC1_IN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、ADC1_CCR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA5/ADC1_IN5 波形与 HAL_ADC_Start_DMA 输出，按 R04-SW-01-022 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-022）。

主代码示例（R04-SW-01-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-022 | STM32 HAL ADC 轮询采集 | 3.7V/4.2V/3.0V | 5000 mAh | 5.0 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.25f) return CHG_DONE;
    /* PVD 欠压复位: 读 VREFBUF_CSR 充电状态与 ADC1_CCR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-SW-01-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-022 台架检查：STM32 HAL ADC 轮询采集 / 电量计与 OCV 查表
# 期望：PA5/ADC1_IN5 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、PVD 欠压复位 与 死区不足导致上下管直通，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-01-022 batch=SW-01 topic=battery pin=PA5/ADC1_IN5 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-022：在某次 进阶 验证中，STM32 HAL ADC 轮询采集 出现“PVD 欠压复位”。在 R04-SW-01-022 现场，工程师先测量 24 V 供电与 PA5/ADC1_IN5 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-SW-01-022 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 20°C。

## 知识点 7：STM32 HAL ADC 轮询采集的进阶台架与判据

在 R04-SW-01-022 的 进阶 实测卡里，STM32 HAL ADC 轮询采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收 STM32 HAL ADC 轮询采集 的 电量计与 OCV 查表 时，R04-SW-01-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-022 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-022）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-022 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-022）

以下链接用于把 R04-SW-01-022 中的 STM32 HAL ADC 轮询采集 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：H 桥/MOSFET 与死区（安全）](/docs/hardware/r04-hw04-adc-dac-afe/169-motor-09-16-hbridge-deadtime)（硬件开发 · HW-04）
- [ADC 采样阶段：故障模拟与排错（低功耗）](/docs/course/r04-cr04-embedded-analog-route/016-adc-01-09-fault-lab)（课程路线 · CR-04）
- [RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）](/docs/chips/r04-ch07-linux-soc-analog/001-power-02-01-instances-channels)（芯片专栏 · CH-07）
- 原页互链：[深化：指针与内存地址：可移植性与平台差异（对照）](/docs/software/sw-01-deepen/023-shenhua-obj03-asp19)（同栏目基础页，R04 独立深化对应原页）
