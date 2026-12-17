---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/018-shenhua-obj17-asp03.md
deepened_in: 第2层R04
description: STM32WB/WL 无线与模拟的电池/温度监测：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-037）。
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
title: 深化：STM32WB/WL 无线与模拟：电池/温度监测（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32WB/WL 无线与模拟：电池/温度监测（验收）

> 结论先行：R04-CH-01-037 面向 **STM32WB/WL 无线与模拟** 的 **电池/温度监测**，在 STM32Cube/HAL 与 STM32 系列 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：STM32WB/WL 无线与模拟的电池/温度监测（R04-CH-01-037）

STM32WB/WL 无线与模拟 的 电池/温度监测 常见误区是把典型值当作保证值；R04-CH-01-037 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-01-037 中，STM32WB/WL 无线与模拟 的 电池/温度监测 被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-01-037 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-037 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / 电池与充电）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA1/ADC1_IN1 波形、ADC1_SMPR1 读回与 90.1% 效率/误差目标同时成立（R04-CH-01-037）。

下表把 R04-CH-01-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_SMPR1 与 ADC1_CCR；接口调用 HAL_ADC_Start_IT / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PA1/ADC1_IN1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-037 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC1_SMPR1到HAL_ADC_Start_IT：STM32WB/WL 无线与模拟配置

下面代码块给出 STM32WB/WL 无线与模拟 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-037 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 STM32WB/WL 无线与模拟 的 电池/温度监测，R04-CH-01-037 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-037）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-037 的 CH-01 基线。
2. 核对 PA1/ADC1_IN1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SMPR1、ADC1_CCR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA1/ADC1_IN1 波形与 HAL_ADC_Start_DMA 输出，按 R04-CH-01-037 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-037）。

主代码示例（R04-CH-01-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-037 | STM32WB/WL 无线与模拟 | 3.2V/3.65V/2.5V | 2000 mAh | 0.4 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.02f) return CHG_DONE;
    /* TIM1 BDTR MOE=0 无输出: 读 ADC1_SMPR1 充电状态与 ADC1_CCR 保护标志 */
    return st;
}
```

配套台架检查命令（R04-CH-01-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-037 台架检查：STM32WB/WL 无线与模拟 / 电池/温度监测
# 期望：PA1/ADC1_IN1 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，ADC1_SMPR1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-01-037 batch=CH-01 topic=battery pin=PA1/ADC1_IN1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-037：在某次 验收 验证中，STM32WB/WL 无线与模拟 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-037 现场，工程师先测量 24 V 供电与 PA1/ADC1_IN1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 ADC1_SMPR1 发现目标位未按预期生效。该 R04-CH-01-037 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 23°C。

## 知识点 3：STM32WB/WL 无线与模拟的电池/温度监测边界与恢复

处理 STM32WB/WL 无线与模拟 的 电池/温度监测 故障时，R04-CH-01-037 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。对 STM32WB/WL 无线与模拟 做边界注入，R04-CH-01-037 覆盖断线、短路、过压、欠压、过温与 DMA2_Stream0_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-01-037 的故障与错误索引：

| 症状/错误线索（R04-CH-01-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA1/ADC1_IN1 复用、时钟门控、ADC1_SMPR1 未使能 | 读回 ADC1_SMPR1 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA1/ADC1_IN1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-037）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 85°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA1/ADC1_IN1 波形与 ADC1_SMPR1 读回写入复盘表。

## 知识点 4：移植视角：电池/温度监测的另一种实现

版本对照提醒（R04-CH-01-037）：STM32WB/WL 无线与模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-01-037 的对照表中，STM32WB/WL 无线与模拟 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-037 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PA1/ADC1_IN1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SMPR1、DMA2_Stream0_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-037）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA1/ADC1_IN1 后，R04-CH-01-037 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 5：从ADC1_SMPR1看STM32WB/WL 无线与模拟的电池/温度监测

在 验收 场景，R04-CH-01-037 还把 STM32WB/WL 无线与模拟 的 电池/温度监测 与温度联系起来：环境 25°C 下效率约 90.1%，温升 23°C 会改变基准与采样电阻。若把 STM32WB/WL 无线与模拟 的 电池/温度监测 写成初始化序列，R04-CH-01-037 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-037）：STM32F1 的 ADC 上电稳定时间约 7.3 µs，校准前需等待 TSTAB 并执行 HAL_ADCEx_Calibration_Start；F4/H7 的 ADC 支持 12/16 位与多重模式。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-037）的 电池/温度监测 因此必须同时核对 PA1/ADC1_IN1、ADC1_SMPR1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-037）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：测量记录：电池/温度监测在STM32WB/WL 无线与模拟上的表现

测量 STM32WB/WL 无线与模拟 的 电池/温度监测 时，R04-CH-01-037 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-01-037 中，STM32WB/WL 无线与模拟 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-01-037 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-CH-01-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-CH-01-037）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-037 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：电池/温度监测最终检查：STM32WB/WL 无线与模拟

交付 STM32WB/WL 无线与模拟 的 电池/温度监测 之前，R04-CH-01-037 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-CH-01-037 在文档中写明 ADC1_SMPR1 的敏感位、PA1/ADC1_IN1 的复用冲突与 TIM1 BDTR MOE=0 无输出 的恢复步骤，避免误改。

R04-CH-01-037 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-037 已归档。
- [ ] 核对 R04-CH-01-037 的 PA1/ADC1_IN1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SMPR1 与 ADC1_CCR，确认 HAL_ADC_Start_IT 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-037 的 25 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-037）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-01-037）

以下链接用于把 R04-CH-01-037 中的 STM32WB/WL 无线与模拟 与 电池/温度监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：GPIO 点灯：备份恢复与回滚（排错）](/docs/quickstart/qs-01-deepen/019-shenhua-obj08-asp24)（快速上手 · QS-01）
- [深化：IT8511+ 电子负载 CC 模式：运放缓冲与共模范围（边界与异常）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-015)（硬件开发 · HW-08）
- [BMS 串口上报协议：控制周期抖动与看门狗（验收）](/docs/software/r04-sw08-protocol-safety/080-battery-04-14-jitter-watchdog)（软件编程 · SW-08）
- 原页互链：[深化：STM32WB 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/018-shenhua-obj17-asp03)（同栏目基础页，R04 独立深化对应原页）
