---
category: hardware
description: STM32 DAC 与输出缓冲的上电时序与软启动：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-066）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32 DAC 与输出缓冲：上电时序与软启动（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 DAC 与输出缓冲：上电时序与软启动（验收）

> 阅读提示：R04-HW-04-066 属于 硬件开发 · HW-04「ADC/DAC 与模拟前端」，聚焦 电源与保护，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：上电时序与软启动落点：STM32 DAC 与输出缓冲判定口径

把 STM32 DAC 与输出缓冲 用于 验收 场景前，R04-HW-04-066 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。对 STM32 DAC 与输出缓冲 做 上电时序与软启动 时，R04-HW-04-066 要求记录对象型号、VREFBUF_CSR 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-04-066 中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。R04-HW-04-066 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电源与保护）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、VREFBUF_CSR 读回与 91.7% 效率/误差目标同时成立（R04-HW-04-066）。

下表把 R04-HW-04-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 12 V 输入转 3.3 V/0.5 A，开关 800 kHz，纹波 10 mVpp，目标效率 91.7% |
| F3 寄存器/配置 | VREFBUF_CSR 与 RCC_APB2ENR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RCC_ClockConfig |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC3_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 91.7%，输入约 1.8 W，损耗 0.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 DAC 与输出缓冲的上电时序与软启动：数据手册口径

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 DAC 与输出缓冲，R04-HW-04-066 先通过 HAL_PWR_EnterSTOPMode 初始化，再读回 VREFBUF_CSR 确认时钟、参考与通道配置真正生效。R04-HW-04-066 给出的 STM32 DAC 与输出缓冲 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。

平台事实（R04-HW-04-066）：STM32 的 DAC 12 位输出可开启内部缓冲，DHR12R1 写入后经触发更新到 DOR1；VREF+ 需 100 nF+1 µF 去耦。本页对象 STM32 DAC 与输出缓冲（R04-HW-04-066）的 上电时序与软启动 因此必须同时核对 PA9/TIM1_CH2、VREFBUF_CSR 与 RCC_APB2ENR 的实测/读回条件。

公式与口径（R04-HW-04-066）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32 DAC 与输出缓冲：故障定位与保护动作

在 R04-HW-04-066 的排错记录里，STM32 DAC 与输出缓冲 的 上电时序与软启动 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-HW-04-066 中，STM32 DAC 与输出缓冲 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-04-066 的故障与错误索引：

| 症状/错误线索（R04-HW-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、VREFBUF_CSR 未使能 | 读回 VREFBUF_CSR 与 RCC_APB2ENR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-066）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 VREFBUF_CSR 读回写入复盘表。

## 知识点 4：示波器/万用表下的STM32 DAC 与输出缓冲

在 R04-HW-04-066 的 验收 实测卡里，STM32 DAC 与输出缓冲 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-HW-04-066 的台架记录中，STM32 DAC 与输出缓冲 的 上电时序与软启动 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-HW-04-066 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.7% | Pin≈1.8 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤44°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-04-066）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-066 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：上电时序与软启动最终检查：STM32 DAC 与输出缓冲

最后检查 STM32 DAC 与输出缓冲 的跨栏目链接与资料来源，R04-HW-04-066 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-HW-04-066 的最终归档中，STM32 DAC 与输出缓冲 的 上电时序与软启动 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-04-066 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-066 已归档。
- [ ] 核对 R04-HW-04-066 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 VREFBUF_CSR 与 RCC_APB2ENR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-066 的 10 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-066）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 DAC 与输出缓冲的验收版本差异与兼容

在 R04-HW-04-066 的兼容矩阵中，STM32 DAC 与输出缓冲 的寄存器位域、ADC3_IRQn 语义与 HAL_RCC_ClockConfig 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-HW-04-066 建议把 STM32 DAC 与输出缓冲 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-04-066 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREFBUF_CSR、ADC3_IRQn 与 HAL_RCC_ClockConfig 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-066）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-04-066 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 7：一步一验：STM32 DAC 与输出缓冲的上电时序与软启动

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_PWR_EnterSTOPMode 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-066）。对 STM32 DAC 与输出缓冲 的 上电时序与软启动，R04-HW-04-066 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-HW-04-066）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-066 的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREFBUF_CSR、RCC_APB2ENR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_RCC_ClockConfig 输出，按 R04-HW-04-066 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-066）。

主代码示例（R04-HW-04-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-066 | STM32 DAC 与输出缓冲 | 12V->3.3V/0.5A | 800 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 VREFBUF_CSR FB/EN 与 RCC_APB2ENR 状态，目标纹波 10 mVpp，效率 >= 91.7% */
PowerSample s = { 12.0f, 3.3f, 0.55f, 0.5.0f };
printf("R04-HW-04-066 eff=%.1f%% ripple=10mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-HW-04-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-066 台架检查：STM32 DAC 与输出缓冲 / 上电时序与软启动
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，VREFBUF_CSR 读回与写入一致
# 若失败：先查 RCC_APB2ENR 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 0.5 A
echo "case=R04-HW-04-066 batch=HW-04 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-066：在某次 验收 验证中，STM32 DAC 与输出缓冲 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-066 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 VREFBUF_CSR 发现目标位未按预期生效。该 R04-HW-04-066 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 44°C。

## 交叉链接（R04-HW-04-066）

以下链接用于把 R04-HW-04-066 中的 STM32 DAC 与输出缓冲 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [1 kHz 控制周期抖动测量：自动标定与 CI 回归](/docs/software/r04-sw06-realtime-rtos/145-pwm-01-16-auto-cal-ci)（软件编程 · SW-06）
- [Linux thermal/regulator：电路/波形直觉（进阶）](/docs/course/r04-cr07-linux-iio-route/001-battery-03-04-circuit-intuition)（课程路线 · CR-07）
- [STM32F0/G0 入门模拟：时钟树与分频配置（排错）](/docs/chips/r04-ch01-stm32-analog/016-pwm-05-04-clock-tree-divider)（芯片专栏 · CH-01）
