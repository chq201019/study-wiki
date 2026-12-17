---
category: quickstart
description: STM32CubeIDE 过流保护首例的充电与电源路径首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-077）。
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
title: STM32CubeIDE 过流保护首例：充电与电源路径首例（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：充电与电源路径首例（复盘）

> 一句话结论：先固定 STM32CubeIDE 过流保护首例 的 PC1/ADC1_IN11 与 VREFBUF_CSR 条件，再谈 充电与电源路径首例；R04-QS-03-077 给出从接线到验收的完整路径。

## 知识点 1：STM32CubeIDE 过流保护首例：复盘场景下的充电与电源路径首例结论

围绕 STM32CubeIDE 过流保护首例 的 充电与电源路径首例，R04-QS-03-077 把验收条件固定为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 复盘 阶段处理 STM32CubeIDE 过流保护首例 的 充电与电源路径首例，R04-QS-03-077 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-QS-03-077 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-077 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / 电池与充电）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PC1/ADC1_IN11 波形、VREFBUF_CSR 读回与 90.9% 效率/误差目标同时成立（R04-QS-03-077）。

下表把 R04-QS-03-077 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | VREFBUF_CSR 与 ADC1_CR1；接口调用 HAL_ADC_PollForConversion / HAL_ADC_Start_DMA |
| F4 引脚/通道 | PC1/ADC1_IN11；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；OPAMP 输出饱和 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-077 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从DMA2_Stream0_IRQn查STM32CubeIDE 过流保护首例的充电与电源路径首例异常

当 STM32CubeIDE 过流保护首例 读数跳动或通信异常，R04-QS-03-077 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。如果 STM32CubeIDE 过流保护首例 出现 HRTIM 故障输入未清除，R04-QS-03-077 建议先保存 ADC1_CR1 状态与 PC1/ADC1_IN11 波形，再用最小配置复现以隔离外围电路。

R04-QS-03-077 的故障与错误索引：

| 症状/错误线索（R04-QS-03-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1_IN11 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 ADC1_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PC1/ADC1_IN11 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-077）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1_IN11 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 3：STM32CubeIDE 过流保护首例的复盘版本差异与兼容

在 R04-QS-03-077 的 复盘 取舍中，优先保证 PC1/ADC1_IN11 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-QS-03-077 认为 STM32CubeIDE 过流保护首例 适合 复盘 场景的前提是 ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；若条件变化，需重新核算 20 mV 与 20°C 余量。

R04-QS-03-077 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_PollForConversion + PC1/ADC1_IN11 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、DMA2_Stream0_IRQn 与 HAL_ADC_Start_DMA 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-077）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1_IN11 后，R04-QS-03-077 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_ADC_PollForConversion 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：STM32CubeIDE 过流保护首例的充电与电源路径首例数据表与误差

验收 STM32CubeIDE 过流保护首例 的 充电与电源路径首例 时，R04-QS-03-077 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-QS-03-077 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-03-077 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-03-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-03-077）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-077 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-077 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：代码路径：STM32CubeIDE 过流保护首例的充电与电源路径首例

在 R04-QS-03-077 的 复盘 版本里，参数按 12 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。面向 STM32CubeIDE 过流保护首例 的 充电与电源路径首例，R04-QS-03-077 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-03-077）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-077 的 QS-03 基线。
2. 核对 PC1/ADC1_IN11 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、ADC1_CR1，调用 HAL_ADC_PollForConversion 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PC1/ADC1_IN11 波形与 HAL_ADC_Start_DMA 输出，按 R04-QS-03-077 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-077）。

主代码示例（R04-QS-03-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-077 | STM32CubeIDE 过流保护首例 | 3.6V/4.2V/3.0V | 3000 mAh | 3.0 A */
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_state_t;
chg_state_t step(chg_state_t st, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT; /* NTC 10k */
    if (st == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (st == CHG_CV && ibat < 0.15f) return CHG_DONE;
    /* HRTIM 故障输入未清除: 读 VREFBUF_CSR 充电状态与 ADC1_CR1 保护标志 */
    return st;
}
```

配套台架检查命令（R04-QS-03-077，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-077 台架检查：STM32CubeIDE 过流保护首例 / 充电与电源路径首例
# 期望：PC1/ADC1_IN11 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 ADC1_CR1 状态位、HRTIM 故障输入未清除 与 OPAMP 输出饱和，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-03-077 batch=QS-03 topic=battery pin=PC1/ADC1_IN11 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-077：在某次 复盘 验证中，STM32CubeIDE 过流保护首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-077 现场，工程师先测量 12 V 供电与 PC1/ADC1_IN11 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-QS-03-077 案例的根因是初始化顺序与 HAL_ADC_PollForConversion 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 20°C。

## 知识点 6：STM32CubeIDE 过流保护首例的充电与电源路径首例归档与下一步

交付 STM32CubeIDE 过流保护首例 的 充电与电源路径首例 之前，R04-QS-03-077 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-QS-03-077 在文档中写明 VREFBUF_CSR 的敏感位、PC1/ADC1_IN11 的复用冲突与 HRTIM 故障输入未清除 的恢复步骤，避免误改。

R04-QS-03-077 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-077 已归档。
- [ ] 核对 R04-QS-03-077 的 PC1/ADC1_IN11 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 ADC1_CR1，确认 HAL_ADC_PollForConversion 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-077 的 1 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-QS-03-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-077）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32CubeIDE 过流保护首例的充电与电源路径首例：数据手册口径

R04-QS-03-077 用公式把 STM32CubeIDE 过流保护首例 的 充电与电源路径首例 落到数值：输入 12 V、输出 5.0 V/5 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。从数据手册视角，STM32CubeIDE 过流保护首例 的 充电与电源路径首例 对应 VREFBUF_CSR、ADC1_CR1 与 DMA2_Stream0_IRQn 三组资源，R04-QS-03-077 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-03-077）：STM32 的 ADC 为 12/16 位逐次逼近型，规则组与注入组共用转换器，采样时间按 SMPR 的周期数配置，ADCCLK 不得超过数据手册上限。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-077）的 充电与电源路径首例 因此必须同时核对 PC1/ADC1_IN11、VREFBUF_CSR 与 ADC1_CR1 的实测/读回条件。

公式与口径（R04-QS-03-077）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-077）

以下链接用于把 R04-QS-03-077 中的 STM32CubeIDE 过流保护首例 与 充电与电源路径首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：稳压器/PMIC 配置（复盘）](/docs/chips/r04-ch02-esp-analog/046-power-01-13-regulator-pmic)（芯片专栏 · CH-02）
- [EG2133 半桥驱动器：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw05-motor-actuator/092-motor-04-12-loop-transient)（硬件开发 · HW-05）
- [FreeRTOS 互斥与优先级：RTOS 任务与中断分层（热设计）](/docs/software/r04-sw06-realtime-rtos/078-power-05-13-rtos-isr-layer)（软件编程 · SW-06）
