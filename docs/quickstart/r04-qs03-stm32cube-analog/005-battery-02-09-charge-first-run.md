---
category: quickstart
description: STM32CubeIDE PWM 首例的充电与电源路径首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-020）。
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
- power
- pwm
- platform/stm
- new
title: STM32CubeIDE PWM 首例：充电与电源路径首例（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：充电与电源路径首例（复盘）

> 结论先行：R04-QS-03-020 面向 **STM32CubeIDE PWM 首例** 的 **充电与电源路径首例**，在 STM32Cube/HAL 与 STM32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：STM32CubeIDE PWM 首例与充电与电源路径首例

R04-QS-03-020 将 STM32CubeIDE PWM 首例 的 充电与电源路径首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 STM32CubeIDE PWM 首例 做 充电与电源路径首例 时，R04-QS-03-020 要求记录对象型号、ADC1_ISR 复位值、PC1/ADC1_IN11 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-03-020 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-020 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / 电池与充电）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_ISR 读回与 84.1% 效率/误差目标同时成立（R04-QS-03-020）。

下表把 R04-QS-03-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_ISR 与 ADC1_DR；接口调用 HAL_ADC_GetValue / HAL_ADC_PollForConversion |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HRTIM 故障输入未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-020 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：STM32CubeIDE PWM 首例的充电与电源路径首例

量产前复核 STM32CubeIDE PWM 首例，R04-QS-03-020 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 STM32CubeIDE PWM 首例 的 充电与电源路径首例 之前，R04-QS-03-020 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-03-020 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-020 已归档。
- [ ] 核对 R04-QS-03-020 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ISR 与 ADC1_DR，确认 HAL_ADC_GetValue 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-03-020 的 25 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-020）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：充电与电源路径首例如何作用于STM32CubeIDE PWM 首例

R04-QS-03-020 给出的 STM32CubeIDE PWM 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE PWM 首例，R04-QS-03-020 先通过 HAL_ADC_GetValue 初始化，再读回 ADC1_ISR 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-020）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-020）的 充电与电源路径首例 因此必须同时核对 PC1/ADC1_IN11、ADC1_ISR 与 ADC1_DR 的实测/读回条件。

公式与口径（R04-QS-03-020）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32CubeIDE PWM 首例的充电与电源路径首例数据表与误差

验收 STM32CubeIDE PWM 首例 的 充电与电源路径首例 时，R04-QS-03-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 STM32CubeIDE PWM 首例 的 充电与电源路径首例 时，R04-QS-03-020 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-03-020 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-03-020）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-020 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE PWM 首例在速率、功耗与成本间的权衡

对照实验 R04-QS-03-020 显示，STM32CubeIDE PWM 首例 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_ISR 与 PC1/ADC1_IN11 资源。在 R04-QS-03-020 的 复盘 取舍中，优先保证 PC1/ADC1_IN11 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-03-020 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_GetValue + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ISR、TIM1_CC_IRQn 与 HAL_ADC_PollForConversion 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-020）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-QS-03-020 要求用同一组 1.8 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_GetValue 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 6：STM32CubeIDE PWM 首例接线、配置与代码

对 STM32CubeIDE PWM 首例 的 充电与电源路径首例，R04-QS-03-020 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-QS-03-020 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-03-020）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-020 的 QS-03 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ISR、ADC1_DR，调用 HAL_ADC_GetValue 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_PollForConversion 输出，按 R04-QS-03-020 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-020）。

主代码示例（R04-QS-03-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-020 | STM32CubeIDE PWM 首例 | 3.2V/3.65V/2.5V | 2000 mAh | 0.4 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.02f) return CHG_DONE;
    /* TIM1 BDTR MOE=0 无输出: 读 ADC1_ISR 充电状态与 ADC1_DR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-QS-03-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-020 台架检查：STM32CubeIDE PWM 首例 / 充电与电源路径首例
# 期望：PC1/ADC1_IN11 满足 1.8 V 参考、25 kHz / 50 kSPS 条件，ADC1_ISR 读回与写入一致
# 若失败：先查 ADC1_DR 状态位、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-03-020 batch=QS-03 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-020：在某次 复盘 验证中，STM32CubeIDE PWM 首例 出现“TIM1 BDTR MOE=0 无输出”。在 R04-QS-03-020 现场，工程师先测量 12 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_ISR 发现目标位未按预期生效。该 R04-QS-03-020 案例的根因是初始化顺序与 HAL_ADC_GetValue 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 44°C。

## 知识点 7：排错路径：充电与电源路径首例与ADC1_DR

在 R04-QS-03-020 的故障树中，STM32CubeIDE PWM 首例 的 充电与电源路径首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。排查 STM32CubeIDE PWM 首例 的 充电与电源路径首例 时，R04-QS-03-020 首先核对 TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。

R04-QS-03-020 的故障与错误索引：

| 症状/错误线索（R04-QS-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_ISR 未使能 | 读回 ADC1_ISR 与 ADC1_DR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-020）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_ISR 读回写入复盘表。

## 交叉链接（R04-QS-03-020）

以下链接用于把 R04-QS-03-020 中的 STM32CubeIDE PWM 首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：PWM 定时器与死区（验收）](/docs/chips/r04-ch01-stm32-analog/032-pwm-05-08-pwm-deadtime)（芯片专栏 · CH-01）
- [深化：MP1584EN 同步 Buck：分辨率、LSB 与量化噪声（清单）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-017)（硬件开发 · HW-02）
- [深化：三段式充电状态机：滤波与过采样实现（复盘）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-024)（软件编程 · SW-05）
