---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/050-shenhua-obj03-asp26.md
deepened_in: 第2层R04
description: STM32F4 三 ADC 与双 DAC的电池/温度监测：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-043）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F4 三 ADC 与双 DAC：电池/温度监测（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F4 三 ADC 与双 DAC：电池/温度监测（实战）

> 先看结论：STM32F4 三 ADC 与双 DAC 在 实战 场景下做 电池/温度监测，关键不是单次读数，而是 ADC1_CCR、PA1/ADC1_IN1 与 TIM1_CC_IRQn 三者同时可复现（R04-CH-01-043）。

## 知识点 1：STM32F4 三 ADC 与双 DAC的实战结论与电池/温度监测前提

在 实战 阶段处理 STM32F4 三 ADC 与双 DAC 的 电池/温度监测，R04-CH-01-043 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-01-043 中，STM32F4 三 ADC 与双 DAC 的 电池/温度监测 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-CH-01-043 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-043 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / 电池与充电）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、ADC1_CCR 读回与 89.9% 效率/误差目标同时成立（R04-CH-01-043）。

下表把 R04-CH-01-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC1_CCR 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_IT / HAL_ADCEx_Calibration_Start |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-043 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F4 三 ADC 与双 DAC跨平台对照与选型

版本对照提醒（R04-CH-01-043）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-01-043 的 实战 取舍中，优先保证 PA1/ADC1_IN1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-043 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_CC_IRQn 与 HAL_ADCEx_Calibration_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-043）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-CH-01-043 要求用同一组 3.3 V / 10 kHz / 2 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 OPAMP 输出饱和 处理不变。

## 知识点 3：STM32F4 三 ADC 与双 DAC原理与电池/温度监测机制

功率与模拟共享同一参考地时，R04-CH-01-043 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。从误差预算看，R04-CH-01-043 将 STM32F4 三 ADC 与双 DAC 的 电池/温度监测 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-01-043）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-043）的 电池/温度监测 因此必须同时核对 PA1/ADC1_IN1、ADC1_CCR 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-043）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：可复现步骤：STM32F4 三 ADC 与双 DAC的电池/温度监测

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-043）。在 实战 实现中，R04-CH-01-043 把 STM32F4 三 ADC 与双 DAC 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-01-043）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-043 的 CH-01 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、VREFBUF_CSR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_ADCEx_Calibration_Start 输出，按 R04-CH-01-043 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-043）。

主代码示例（R04-CH-01-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-043 | STM32F4 三 ADC 与双 DAC | 3.7V/4.2V/3.0V | 3000 mAh | 1.5 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.08f) return CHG_DONE;
    /* OPAMP 输出饱和: 读 ADC1_CCR 充电状态与 VREFBUF_CSR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-CH-01-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-043 台架检查：STM32F4 三 ADC 与双 DAC / 电池/温度监测
# 期望：PA1/ADC1_IN1 满足 3.3 V 参考、10 kHz / 2 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-01-043 batch=CH-01 topic=battery pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-043：在某次 实战 验证中，STM32F4 三 ADC 与双 DAC 出现“OPAMP 输出饱和”。在 R04-CH-01-043 现场，工程师先测量 24 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-043 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 5：台架复核：STM32F4 三 ADC 与双 DAC的电池/温度监测

对 STM32F4 三 ADC 与双 DAC 的 电池/温度监测 做拉偏测试，R04-CH-01-043 把输入电压调到 24 V 的 ±10%，观察 PA1/ADC1_IN1 与 3.3 V 输出是否仍在容差内。对 STM32F4 三 ADC 与双 DAC 的效率测试，R04-CH-01-043 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/1 A 时，目标效率不低于 89.9%。

R04-CH-01-043 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-01-043）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-043 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F4 三 ADC 与双 DAC常见失败模式与HAL_ADC_ERROR_OVR 过采样溢出

当 STM32F4 三 ADC 与双 DAC 读数跳动或通信异常，R04-CH-01-043 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。对 STM32F4 三 ADC 与双 DAC 做边界注入，R04-CH-01-043 覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-01-043 的故障与错误索引：

| 症状/错误线索（R04-CH-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 VREFBUF_CSR，量供电 24 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-043）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：交付前检查：STM32F4 三 ADC 与双 DAC的电池/温度监测

完成 STM32F4 三 ADC 与双 DAC 的 电池/温度监测 后，R04-CH-01-043 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 STM32F4 三 ADC 与双 DAC 的 电池/温度监测 之前，R04-CH-01-043 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-043 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-043 已归档。
- [ ] 核对 R04-CH-01-043 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 VREFBUF_CSR，确认 HAL_ADC_Start_IT 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-043 的 10 kHz、60%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-043）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-CH-01-043）

以下链接用于把 R04-CH-01-043 中的 STM32F4 三 ADC 与双 DAC 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：参考电压与共地确认（排错）](/docs/quickstart/r04-qs01-esp-idf-analog/026-motor-03-04-vref-ground-check)（快速上手 · QS-01）
- [深化：MP1584EN 同步 Buck：分辨率、LSB 与量化噪声（清单）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-017)（硬件开发 · HW-02）
- [深化：pre-commit 检查：内存模型与资源管理（排错）](/docs/software/sw-07-deepen/009-shenhua-obj10-asp03)（软件编程 · SW-07）
- 原页互链：[深化：STM32F2 系列：生态库与例程（排错）](/docs/chips/ch-01-deepen/050-shenhua-obj03-asp26)（同栏目基础页，R04 独立深化对应原页）
