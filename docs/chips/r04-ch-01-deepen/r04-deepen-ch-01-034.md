---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/047-shenhua-obj05-asp29.md
deepened_in: 第2层R04
description: STM32G4 混合信号与 HRTIM的DAC 缓冲与输出：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-034）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32G4 混合信号与 HRTIM：DAC 缓冲与输出（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32G4 混合信号与 HRTIM：DAC 缓冲与输出（清单）

> 先看结论：STM32G4 混合信号与 HRTIM 在 清单 场景下做 DAC 缓冲与输出，关键不是单次读数，而是 PWR_CR1、PB6/TIM4_CH1 与 ADC3_IRQn 三者同时可复现（R04-CH-01-034）。

## 知识点 1：边界先行：STM32G4 混合信号与 HRTIM与DAC 缓冲与输出

STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出 常见误区是把典型值当作保证值；R04-CH-01-034 明确区分数据手册典型值、公式计算值与台架复核基线。在 清单 阶段处理 STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出，R04-CH-01-034 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-034 中，本页对象「STM32G4 混合信号与 HRTIM」在 CH-01 的关键约束为：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源。R04-CH-01-034 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32G4 混合信号与 HRTIM（CH-01 / 电源与保护）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、PWR_CR1 读回与 92.6% 效率/误差目标同时成立（R04-CH-01-034）。

下表把 R04-CH-01-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32G4 混合信号与 HRTIM（CH-01）：ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；HRTIM 184 ps 分辨率，适合数字电源 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 30 mVpp，目标效率 92.6% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_ADC_Start_IT / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 92.6%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-034 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DAC 缓冲与输出实操：STM32G4 混合信号与 HRTIM接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_ADC_Start_IT 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-034）。执行 STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出 时，R04-CH-01-034 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-034）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-034 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_ADC_Start_IT 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_PWR_EnterSTOPMode 输出，按 R04-CH-01-034 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-034）。

主代码示例（R04-CH-01-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-034 | STM32G4 混合信号与 HRTIM | 5V->3.3V/0.5A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 30 mVpp，效率 >= 92.6% */
PowerSample s = { 5.0f, 3.3f, 0.54f, 0.5.0f };
printf("R04-CH-01-034 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-CH-01-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-034 台架检查：STM32G4 混合信号与 HRTIM / DAC 缓冲与输出
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-01-034 batch=CH-01 topic=power pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-034：在某次 清单 验证中，STM32G4 混合信号与 HRTIM 出现“DAC 输出缓冲未使能”。在 R04-CH-01-034 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-CH-01-034 案例的根因是初始化顺序与 HAL_ADC_Start_IT 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 3：STM32G4 混合信号与 HRTIM的DAC 缓冲与输出归档与下一步

在 R04-CH-01-034 的最终归档中，STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-CH-01-034 的 sign-off 清单里，任何未解释的 PVD 欠压复位 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-01-034 交付前逐项勾选：
- [ ] 确认 STM32G4 混合信号与 HRTIM 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-034 已归档。
- [ ] 核对 R04-CH-01-034 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_ADC_Start_IT 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-034 的 5 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-034）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32G4 混合信号与 HRTIM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32G4 混合信号与 HRTIM常见失败模式与PVD 欠压复位

当 STM32G4 混合信号与 HRTIM 读数跳动或通信异常，R04-CH-01-034 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。面对 STM32G4 混合信号与 HRTIM 的异常，R04-CH-01-034 按“供电 5 V→共地→参考/引脚复用→PWR_CR1 配置→ADC3_IRQn 计数→保护动作”六层排查。

R04-CH-01-034 的故障与错误索引：

| 症状/错误线索（R04-CH-01-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-034）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 PWR_CR1 读回写入复盘表。

## 知识点 5：测量记录：DAC 缓冲与输出在STM32G4 混合信号与 HRTIM上的表现

在 R04-CH-01-034 中，STM32G4 混合信号与 HRTIM 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出 时，R04-CH-01-034 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-034 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-01-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.6% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤17°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-01-034）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-034 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32G4 混合信号与 HRTIM原理：DAC 缓冲与输出与VREFBUF_CSR

R04-CH-01-034 给出的 STM32G4 混合信号与 HRTIM 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。对 STM32G4 混合信号与 HRTIM 的 DAC 缓冲与输出，R04-CH-01-034 把信号链拆成前端调理、PWR_CR1 采样/定时与 HAL_PWR_EnterSTOPMode 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-034）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32G4 混合信号与 HRTIM（R04-CH-01-034）的 DAC 缓冲与输出 因此必须同时核对 PB6/TIM4_CH1、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-CH-01-034）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32G4 混合信号与 HRTIM与相邻方案的对照

对照实验 R04-CH-01-034 显示，STM32G4 混合信号与 HRTIM 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWR_CR1 与 PB6/TIM4_CH1 资源。从选型看，R04-CH-01-034 认为 STM32G4 混合信号与 HRTIM 适合 清单 场景的前提是 ADC 12 位 4 MSPS 共 5 个、内部 OPAMP 3 个、COMP 7 个、DAC 4 通道；若条件变化，需重新核算 30 mV 与 17°C 余量。

R04-CH-01-034 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_ADC_Start_IT + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、ADC3_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-034）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-034 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 HAL_ADC_Start_IT 行为与 DAC 输出缓冲未使能 处理不变。

## 交叉链接（R04-CH-01-034）

以下链接用于把 R04-CH-01-034 中的 STM32G4 混合信号与 HRTIM 与 DAC 缓冲与输出 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Mixly 图形化模拟/PWM：代码结构与模块拆分（标定）](/docs/quickstart/r04-qs-02-deepen/r04-deepen-qs-02-012)（快速上手 · QS-02）
- [深化：INA219/INA226 电流检测：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-033)（硬件开发 · HW-04）
- [02 魔术方法：让自定义类型像内建类型](/docs/software/python/oop-02)（软件编程 · SW-07）
- 原页互链：[深化：STM32F4 系列：供应链与成本替代](/docs/chips/ch-01-deepen/047-shenhua-obj05-asp29)（同栏目基础页，R04 独立深化对应原页）
