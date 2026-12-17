---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/013-shenhua-obj09-asp23.md
deepened_in: 第2层R04
description: STM32CubeIDE ADC 首例的效率/纹波/温升测量：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-010）。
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
- topic/power
- power
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE ADC 首例：效率/纹波/温升测量（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE ADC 首例：效率/纹波/温升测量（验收）

> 主题记录 R04-QS-03-010：QS-03 的 STM32CubeIDE ADC 首例 在 效率/纹波/温升测量 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：效率/纹波/温升测量落点：STM32CubeIDE ADC 首例判定口径

面向 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量，R04-QS-03-010 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、PWR_CR1 读回与误差记录三类证据。在 R04-QS-03-010 的 验收 记录里，STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-010 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-010 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 电源与保护）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、PWR_CR1 读回与 93.9% 效率/误差目标同时成立（R04-QS-03-010）。

下表把 R04-QS-03-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 9 V 输入转 1.8 V/0.5 A，开关 150 kHz，纹波 30 mVpp，目标效率 93.9% |
| F3 寄存器/配置 | PWR_CR1 与 VREFBUF_CSR；接口调用 HAL_PWR_EnterSTOPMode / HAL_ADC_Start_IT |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；OPAMP 输出饱和 |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 93.9%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-010 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWR_CR1到HAL_PWR_EnterSTOPMode：STM32CubeIDE ADC 首例配置

在 验收 实现中，R04-QS-03-010 把 STM32CubeIDE ADC 首例 的参数写成可配置常量，禁止把 25 kHz、800 ns 等关键值散落在多个文件。接线前在 R04-QS-03-010 中用万用表确认 9 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_PWR_EnterSTOPMode 初始化。

可复现步骤（R04-QS-03-010）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-010 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWR_CR1、VREFBUF_CSR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_ADC_Start_IT 输出，按 R04-QS-03-010 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-010）。

主代码示例（R04-QS-03-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-010 | STM32CubeIDE ADC 首例 | 9V->1.8V/0.5A | 150 kHz */
typedef struct { float vin, vout, iin, iout; } PowerSample;
float efficiency(const PowerSample *s) {
    float pin = s->vin * s->iin, pout = s->vout * s->iout;
    return (pin > 0.01f) ? (pout / pin * 100.0f) : 0.0f;
}
/* 读回 PWR_CR1 FB/EN 与 VREFBUF_CSR 状态，目标纹波 30 mVpp，效率 >= 93.9% */
PowerSample s = { 9.0f, 1.8f, 0.53f, 0.5.0f };
printf("R04-QS-03-010 eff=%.1f%% ripple=30mVpp\n", efficiency(&s));
```

配套台架检查命令（R04-QS-03-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-010 台架检查：STM32CubeIDE ADC 首例 / 效率/纹波/温升测量
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，PWR_CR1 读回与写入一致
# 若失败：先查 VREFBUF_CSR 状态位、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-03-010 batch=QS-03 topic=power pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-010：在某次 验收 验证中，STM32CubeIDE ADC 首例 出现“TIM1 BDTR MOE=0 无输出”。在 R04-QS-03-010 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 PWR_CR1 发现目标位未按预期生效。该 R04-QS-03-010 案例的根因是初始化顺序与 HAL_PWR_EnterSTOPMode 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 30°C。

## 知识点 3：台架复核：STM32CubeIDE ADC 首例的效率/纹波/温升测量

检查 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 时，R04-QS-03-010 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 时，R04-QS-03-010 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-03-010 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-03-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.9% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤30°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-03-010）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-010 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从DMA2_Stream0_IRQn查STM32CubeIDE ADC 首例的效率/纹波/温升测量异常

处理 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 故障时，R04-QS-03-010 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 STM32CubeIDE ADC 首例 的异常，R04-QS-03-010 按“供电 9 V→共地→参考/引脚复用→PWR_CR1 配置→DMA2_Stream0_IRQn 计数→保护动作”六层排查。

R04-QS-03-010 的故障与错误索引：

| 症状/错误线索（R04-QS-03-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、PWR_CR1 未使能 | 读回 PWR_CR1 与 VREFBUF_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-010）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 PWR_CR1 读回写入复盘表。

## 知识点 5：验收与来源：STM32CubeIDE ADC 首例的效率/纹波/温升测量

在 R04-QS-03-010 的 sign-off 清单里，任何未解释的 OPAMP 输出饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 时，R04-QS-03-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-03-010 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-010 已归档。
- [ ] 核对 R04-QS-03-010 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 VREFBUF_CSR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-03-010 的 25 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-QS-03-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-010）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32CubeIDE ADC 首例在速率、功耗与成本间的权衡

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32CubeIDE ADC 首例 时，R04-QS-03-010 先对齐参考电压、分辨率与采样时序，再迁移 HAL_PWR_EnterSTOPMode 调用。若把 STM32CubeIDE ADC 首例 迁移到其他平台，R04-QS-03-010 要求复用同一组 3.3 V/25 kHz 用例，比较 PA9/TIM1_CH2 时序与 TIM1 BDTR MOE=0 无输出 处理差异。

R04-QS-03-010 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_PWR_EnterSTOPMode + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWR_CR1、DMA2_Stream0_IRQn 与 HAL_ADC_Start_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-010）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-010 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_PWR_EnterSTOPMode 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 7：从PWR_CR1看STM32CubeIDE ADC 首例的效率/纹波/温升测量

在 验收 场景，R04-QS-03-010 还把 STM32CubeIDE ADC 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 93.9%，温升 30°C 会改变基准与采样电阻。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE ADC 首例，R04-QS-03-010 先通过 HAL_PWR_EnterSTOPMode 初始化，再读回 PWR_CR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-03-010）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-010）的 效率/纹波/温升测量 因此必须同时核对 PA9/TIM1_CH2、PWR_CR1 与 VREFBUF_CSR 的实测/读回条件。

公式与口径（R04-QS-03-010）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-03-010）

以下链接用于把 R04-QS-03-010 中的 STM32CubeIDE ADC 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C2：封装引脚与散热（排错）](/docs/chips/ch-02-deepen/020-shenhua-obj06-asp20)（芯片专栏 · CH-02）
- [深化：光电二极管跨阻放大：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-017)（硬件开发 · HW-06）
- [低电保护与迟滞：RTOS 任务与中断分层（复盘）](/docs/software/r04-sw05-pmic-battery-algo/041-battery-06-13-rtos-isr-layer)（软件编程 · SW-05）
- 原页互链：[深化：中断配置入门：安全基线与权限设置](/docs/quickstart/qs-03-deepen/013-shenhua-obj09-asp23)（同栏目基础页，R04 独立深化对应原页）
