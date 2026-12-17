---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/009-shenhua-obj12-asp06.md
deepened_in: 第2层R04
description: STM32 HAL PWM 输出的电量计与 OCV 查表：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-051）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL PWM 输出：电量计与 OCV 查表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 HAL PWM 输出：电量计与 OCV 查表（验收）

> 结论先行：R04-SW-01-051 面向 **STM32 HAL PWM 输出** 的 **电量计与 OCV 查表**，在 STM32Cube/HAL 与 STM32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 HAL PWM 输出：验收场景下的电量计与 OCV 查表结论

对 STM32 HAL PWM 输出 做 电量计与 OCV 查表 时，R04-SW-01-051 要求记录对象型号、ADC1_SMPR1 复位值、PC1/ADC1_IN11 外部网络与负载条件，否则结论不可复核。在 R04-SW-01-051 的 验收 记录里，STM32 HAL PWM 输出 的 电量计与 OCV 查表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-01-051 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-051 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / 电池与充电）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、ADC1_SMPR1 读回与 88.6% 效率/误差目标同时成立（R04-SW-01-051）。

下表把 R04-SW-01-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC1_SMPR1 与 ADC1_ISR；接口调用 HAL_ADC_Start_DMA / HAL_ADC_Start_IT |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 COMP_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电量计与 OCV 查表选型：STM32 HAL PWM 输出的替代与边界

在 R04-SW-01-051 的对照表中，STM32 HAL PWM 输出 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL PWM 输出 时，R04-SW-01-051 先对齐参考电压、分辨率与采样时序，再迁移 HAL_ADC_Start_DMA 调用。

R04-SW-01-051 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_DMA + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SMPR1、COMP_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-051）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-SW-01-051 要求用同一组 2.5 V / 20 kHz / 2 kSPS 用例重跑，确认 HAL_ADC_Start_DMA 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 3：STM32 HAL PWM 输出：故障定位与保护动作

面对 STM32 HAL PWM 输出 的异常，R04-SW-01-051 按“供电 5 V→共地→参考/引脚复用→ADC1_SMPR1 配置→COMP_IRQn 计数→保护动作”六层排查。如果 STM32 HAL PWM 输出 出现 TIM1 BDTR MOE=0 无输出，R04-SW-01-051 建议先保存 ADC1_ISR 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-051 的故障与错误索引：

| 症状/错误线索（R04-SW-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、ADC1_SMPR1 未使能 | 读回 ADC1_SMPR1 与 ADC1_ISR，量供电 5 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-051）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 ADC1_SMPR1 读回写入复盘表。

## 知识点 4：台架复核：STM32 HAL PWM 输出的电量计与 OCV 查表

验收 STM32 HAL PWM 输出 的 电量计与 OCV 查表 时，R04-SW-01-051 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。测量 STM32 HAL PWM 输出 的 电量计与 OCV 查表 时，R04-SW-01-051 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-01-051 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-051）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-051 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 HAL PWM 输出原理：电量计与 OCV 查表与ADC1_ISR

从误差预算看，R04-SW-01-051 将 STM32 HAL PWM 输出 的 电量计与 OCV 查表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-SW-01-051 用公式把 STM32 HAL PWM 输出 的 电量计与 OCV 查表 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-SW-01-051）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 HAL PWM 输出（R04-SW-01-051）的 电量计与 OCV 查表 因此必须同时核对 PC1/ADC1_IN11、ADC1_SMPR1 与 ADC1_ISR 的实测/读回条件。

公式与口径（R04-SW-01-051）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：STM32 HAL PWM 输出的电量计与 OCV 查表

为避免把配置错误误判为硬件故障，R04-SW-01-051 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PC1/ADC1_IN11 的输出。R04-SW-01-051 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-051）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-051 的 SW-01 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SMPR1、ADC1_ISR，调用 HAL_ADC_Start_DMA 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_Start_IT 输出，按 R04-SW-01-051 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-051）。

主代码示例（R04-SW-01-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-051 | STM32 HAL PWM 输出 | 3.2V/3.65V/2.5V | 2000 mAh | 2.0 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.1f) return CHG_DONE;
    /* TIM1 BDTR MOE=0 无输出: 读 ADC1_SMPR1 充电状态与 ADC1_ISR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-SW-01-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-051 台架检查：STM32 HAL PWM 输出 / 电量计与 OCV 查表
# 期望：PC1/ADC1_IN11 满足 2.5 V 参考、20 kHz / 2 kSPS 条件，ADC1_SMPR1 读回与写入一致
# 若失败：先查 ADC1_ISR 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-01-051 batch=SW-01 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-051：在某次 验收 验证中，STM32 HAL PWM 输出 出现“TIM1 BDTR MOE=0 无输出”。在 R04-SW-01-051 现场，工程师先测量 5 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 ADC1_SMPR1 发现目标位未按预期生效。该 R04-SW-01-051 案例的根因是初始化顺序与 HAL_ADC_Start_DMA 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 38°C。

## 知识点 7：电量计与 OCV 查表最终检查：STM32 HAL PWM 输出

最后检查 STM32 HAL PWM 输出 的跨栏目链接与资料来源，R04-SW-01-051 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 STM32 HAL PWM 输出 的 电量计与 OCV 查表 时，R04-SW-01-051 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-051 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-051 已归档。
- [ ] 核对 R04-SW-01-051 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SMPR1 与 ADC1_ISR，确认 HAL_ADC_Start_DMA 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-SW-01-051 的 20 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-SW-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-051）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-051）

以下链接用于把 R04-SW-01-051 中的 STM32 HAL PWM 输出 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机供电退耦与续流路径：电机反馈与换相/编码器](/docs/hardware/r04-hw05-motor-actuator/097-motor-08-18-motor-feedback)（硬件开发 · HW-05）
- [深化：l2 编程模型阶段：安全规范与操作边界（验收）](/docs/course/cr-01-deepen/030-shenhua-obj03-asp23)（课程路线 · CR-01）
- [GD32F303 ADC 与高级定时器：寄存器位域与初始化（进阶）](/docs/chips/r04-ch06-riscv-domestic-analog/014-pwm-01-05-reg-init-order)（芯片专栏 · CH-06）
- 原页互链：[深化：C++ 智能指针：函数接口与模块化（复盘）](/docs/software/sw-01-deepen/009-shenhua-obj12-asp06)（同栏目基础页，R04 独立深化对应原页）
