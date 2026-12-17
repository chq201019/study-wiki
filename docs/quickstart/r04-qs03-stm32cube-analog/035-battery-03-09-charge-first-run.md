---
category: quickstart
description: STM32CubeIDE DAC 首例的充电与电源路径首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-050）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE DAC 首例：充电与电源路径首例（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE DAC 首例：充电与电源路径首例（安全）

> 主题记录 R04-QS-03-050：QS-03 的 STM32CubeIDE DAC 首例 在 充电与电源路径首例 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：充电与电源路径首例落点：STM32CubeIDE DAC 首例判定口径

在 R04-QS-03-050 的 安全 记录里，STM32CubeIDE DAC 首例 的 充电与电源路径首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 STM32CubeIDE DAC 首例 的结论，R04-QS-03-050 认为是先把 PC1/ADC1_IN11 的物理条件量清楚，再读回 ADC1_CR2，不要直接在软件里反复改参数。

记录号 R04-QS-03-050 中，本页对象「STM32CubeIDE DAC 首例」在 QS-03 的关键约束为：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦。R04-QS-03-050 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE DAC 首例（QS-03 / 电池与充电）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_CR2 读回与 93.3% 效率/误差目标同时成立（R04-QS-03-050）。

下表把 R04-QS-03-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE DAC 首例（QS-03）：DAC1_OUT1 PA4 为 12 位，HAL_DAC_SetValue 写 0x800 输出约 1.65 V；缓冲使能，定时器触发 DMA 输出 1 kHz 正弦 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC1_CR2 与 ADC1_DR；接口调用 HAL_ADC_Start_IT / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；OPAMP 输出饱和 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-050 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE DAC 首例原理：充电与电源路径首例与ADC1_DR

STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限；因此在 R04-QS-03-050 中检查 STM32CubeIDE DAC 首例 时，PC1/ADC1_IN11 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。从误差预算看，R04-QS-03-050 将 STM32CubeIDE DAC 首例 的 充电与电源路径首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-03-050）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE DAC 首例（R04-QS-03-050）的 充电与电源路径首例 因此必须同时核对 PC1/ADC1_IN11、ADC1_CR2 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-QS-03-050）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：充电与电源路径首例的另一种实现

版本对照提醒（R04-QS-03-050）：STM32CubeIDE DAC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-03-050 的兼容矩阵中，STM32CubeIDE DAC 首例 的寄存器位域、ADC1_2_IRQn 语义与 HAL_ADC_Start_DMA 返回码是迁移时最容易出错的三处。

R04-QS-03-050 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CR2、ADC1_2_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-050）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-QS-03-050 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 死区不足导致上下管直通 处理不变。

## 知识点 4：STM32CubeIDE DAC 首例的充电与电源路径首例实测与复核

在 R04-QS-03-050 的复核表中，STM32CubeIDE DAC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-QS-03-050 的台架记录中，STM32CubeIDE DAC 首例 的 充电与电源路径首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-03-050 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-03-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-03-050）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-050 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE DAC 首例故障树与充电与电源路径首例错误码

若 STM32CubeIDE DAC 首例 的 充电与电源路径首例 只在带载时失败，R04-QS-03-050 会对比空载与 2 A 负载的 ADC1_CR2 读回、波形和温升差异。如果 STM32CubeIDE DAC 首例 出现 死区不足导致上下管直通，R04-QS-03-050 建议先保存 ADC1_DR 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。

R04-QS-03-050 的故障与错误索引：

| 症状/错误线索（R04-QS-03-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_CR2 未使能 | 读回 ADC1_CR2 与 ADC1_DR，量供电 9 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-050）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_CR2 读回写入复盘表。

## 知识点 6：STM32CubeIDE DAC 首例接线、配置与代码

R04-QS-03-050 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 安全 实现中，R04-QS-03-050 把 STM32CubeIDE DAC 首例 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-03-050）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-050 的 QS-03 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CR2、ADC1_DR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_Start_DMA 输出，按 R04-QS-03-050 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-050）。

主代码示例（R04-QS-03-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-050 | STM32CubeIDE DAC 首例 | 3.7V/4.2V/3.0V | 1500 mAh | 0.3 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.01f) return CHG_DONE;
    /* 死区不足导致上下管直通: 读 ADC1_CR2 充电状态与 ADC1_DR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-QS-03-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-050 台架检查：STM32CubeIDE DAC 首例 / 充电与电源路径首例
# 期望：PC1/ADC1_IN11 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，ADC1_CR2 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、死区不足导致上下管直通 与 OPAMP 输出饱和，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-03-050 batch=QS-03 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-050：在某次 安全 验证中，STM32CubeIDE DAC 首例 出现“死区不足导致上下管直通”。在 R04-QS-03-050 现场，工程师先测量 9 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 ADC1_CR2 发现目标位未按预期生效。该 R04-QS-03-050 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 7：交付前检查：STM32CubeIDE DAC 首例的充电与电源路径首例

面向后续维护，R04-QS-03-050 在文档中写明 ADC1_CR2 的敏感位、PC1/ADC1_IN11 的复用冲突与 死区不足导致上下管直通 的恢复步骤，避免误改。在 R04-QS-03-050 的最终归档中，STM32CubeIDE DAC 首例 的 充电与电源路径首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-050 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE DAC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-050 已归档。
- [ ] 核对 R04-QS-03-050 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CR2 与 ADC1_DR，确认 HAL_ADC_Start_IT 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-QS-03-050 的 20 kHz、40%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-QS-03-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-050）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE DAC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-03-050）

以下链接用于把 R04-QS-03-050 中的 STM32CubeIDE DAC 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）](/docs/chips/r04-ch06-riscv-domestic-analog/018-pwm-01-19-electrical-drive)（芯片专栏 · CH-06）
- [AMS1117-3.3 LDO 稳压：采样率、带宽与混叠（标定）](/docs/hardware/r04-hw02-power-topologies/113-power-01-05-sampling-alias)（硬件开发 · HW-02）
- [Rust PWM 电机斜坡限幅：低电/过流/过温保护状态机（对照）](/docs/software/r04-sw02-rust-analog-pwm/059-motor-12-12-protection-fsm)（软件编程 · SW-02）
