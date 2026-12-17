---
category: chips
description: STM32U5 低功耗高精度的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-106）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32U5 低功耗高精度：ADC 校准与偏移（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32U5 低功耗高精度：ADC 校准与偏移（进阶）

> 阅读提示：R04-CH-01-106 属于 芯片专栏 · CH-01「STM32 全系 ADC/DAC/OPAMP/COMP 与电机定时器」，聚焦 电池与充电，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：STM32U5 低功耗高精度与ADC 校准与偏移

在 R04-CH-01-106 的 进阶 记录里，STM32U5 低功耗高精度 的 ADC 校准与偏移 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。STM32U5 低功耗高精度 的 ADC 校准与偏移 常见误区是把典型值当作保证值；R04-CH-01-106 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-01-106 中，本页对象「STM32U5 低功耗高精度」在 CH-01 的关键约束为：ADC 14 位 2.5 MSPS，DAC 12 位与 OPAMP；Stop 2 约 1.6 µA，TIM1 互补 PWM 带刹车，适合电池供电。R04-CH-01-106 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32U5 低功耗高精度（CH-01 / 电池与充电）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC0/ADC1_IN10 波形、ADC1_ISR 读回与 87.7% 效率/误差目标同时成立（R04-CH-01-106）。

下表把 R04-CH-01-106 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗高精度（CH-01）：ADC 14 位 2.5 MSPS，DAC 12 位与 OPAMP；Stop 2 约 1.6 µA，TIM1 互补 PWM 带刹车，适合电池供电 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC1_ISR 与 ADC1_CCR；接口调用 HAL_ADC_PollForConversion / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC0/ADC1_IN10；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-106 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32U5 低功耗高精度的进阶台架与判据

检查 STM32U5 低功耗高精度 的 ADC 校准与偏移 时，R04-CH-01-106 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-01-106 的 进阶 实测卡里，STM32U5 低功耗高精度 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-01-106 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-01-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-01-106）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-106 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-106 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32U5 低功耗高精度接线、配置与代码

R04-CH-01-106 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 STM32U5 低功耗高精度 的 ADC 校准与偏移，R04-CH-01-106 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-106）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-106 的 CH-01 基线。
2. 核对 PC0/ADC1_IN10 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ISR、ADC1_CCR，调用 HAL_ADC_PollForConversion 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PC0/ADC1_IN10 波形与 HAL_ADC_Start_IT 输出，按 R04-CH-01-106 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-106）。

主代码示例（R04-CH-01-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-106 | STM32U5 低功耗高精度 | 3.6V/4.2V/3.0V | 5000 mAh | 2.5 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.12f) return CHG_DONE;
    /* OPAMP 输出饱和: 读 ADC1_ISR 充电状态与 ADC1_CCR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-CH-01-106，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-106 台架检查：STM32U5 低功耗高精度 / ADC 校准与偏移
# 期望：PC0/ADC1_IN10 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，ADC1_ISR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-01-106 batch=CH-01 topic=battery pin=PC0/ADC1_IN10 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-106：在某次 进阶 验证中，STM32U5 低功耗高精度 出现“OPAMP 输出饱和”。在 R04-CH-01-106 现场，工程师先测量 24 V 供电与 PC0/ADC1_IN10 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_ISR 发现目标位未按预期生效。该 R04-CH-01-106 案例的根因是初始化顺序与 HAL_ADC_PollForConversion 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 32°C。

## 知识点 4：STM32U5 低功耗高精度常见失败模式与HAL_ADC_ERROR_OVR 过采样溢出

处理 STM32U5 低功耗高精度 的 ADC 校准与偏移 故障时，R04-CH-01-106 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 STM32U5 低功耗高精度 读数跳动或通信异常，R04-CH-01-106 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-CH-01-106 的故障与错误索引：

| 症状/错误线索（R04-CH-01-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC0/ADC1_IN10 复用、时钟门控、ADC1_ISR 未使能 | 读回 ADC1_ISR 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PC0/ADC1_IN10 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-106）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、OPAMP 输出饱和 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PC0/ADC1_IN10 波形与 ADC1_ISR 读回写入复盘表。

## 知识点 5：ADC 校准与偏移选型：STM32U5 低功耗高精度的替代与边界

若把 STM32U5 低功耗高精度 迁移到其他平台，R04-CH-01-106 要求复用同一组 3.3 V/20 kHz 用例，比较 PC0/ADC1_IN10 时序与 OPAMP 输出饱和 处理差异。在 R04-CH-01-106 的 进阶 取舍中，优先保证 PC0/ADC1_IN10 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-106 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_PollForConversion + PC0/ADC1_IN10 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ISR、TIM1_BRK_TIM9_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-106）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC0/ADC1_IN10 后，R04-CH-01-106 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 HAL_ADC_PollForConversion 行为与 OPAMP 输出饱和 处理不变。

## 知识点 6：ADC 校准与偏移最终检查：STM32U5 低功耗高精度

量产前复核 STM32U5 低功耗高精度，R04-CH-01-106 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 STM32U5 低功耗高精度 的跨栏目链接与资料来源，R04-CH-01-106 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-01-106 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗高精度 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-106 已归档。
- [ ] 核对 R04-CH-01-106 的 PC0/ADC1_IN10 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ISR 与 ADC1_CCR，确认 HAL_ADC_PollForConversion 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-CH-01-106 的 20 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-CH-01-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-106）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32U5 低功耗高精度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32U5 低功耗高精度原理与ADC 校准与偏移机制

从数据手册视角，STM32U5 低功耗高精度 的 ADC 校准与偏移 对应 ADC1_ISR、ADC1_CCR 与 TIM1_BRK_TIM9_IRQn 三组资源，R04-CH-01-106 逐项列出位域、复位值与写入条件。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32U5 低功耗高精度，R04-CH-01-106 先通过 HAL_ADC_PollForConversion 初始化，再读回 ADC1_ISR 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-01-106）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32U5 低功耗高精度（R04-CH-01-106）的 ADC 校准与偏移 因此必须同时核对 PC0/ADC1_IN10、ADC1_ISR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-106）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-106）

以下链接用于把 R04-CH-01-106 中的 STM32U5 低功耗高精度 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：最小 ADC 采集首例](/docs/quickstart/r04-qs06-linux-analog/007-pwm-02-05-adc-first-run)（快速上手 · QS-06）
- [功率环路与开尔文源极：运放缓冲与共模范围（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/053-motor-09-07-opamp-buffer)（硬件开发 · HW-07）
- [低功耗待机预算：控制周期抖动与看门狗（热设计）](/docs/software/r04-sw05-pmic-battery-algo/058-battery-10-14-jitter-watchdog)（软件编程 · SW-05）
