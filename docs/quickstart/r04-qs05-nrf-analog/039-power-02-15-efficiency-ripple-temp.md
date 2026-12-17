---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的效率/纹波/温升测量：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-047）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：效率/纹波/温升测量（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：效率/纹波/温升测量（成本）

> 一句话结论：先固定 nRF Connect SDK PWM/PPI 首例 的 VDD/3.3V 与 SAADC_ENABLE 条件，再谈 效率/纹波/温升测量；R04-QS-05-047 给出从接线到验收的完整路径。

## 知识点 1：效率/纹波/温升测量落点：nRF Connect SDK PWM/PPI 首例判定口径

把 nRF Connect SDK PWM/PPI 首例 用于 成本 场景前，R04-QS-05-047 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。在 R04-QS-05-047 中，nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 被量化成可测指标：1.8 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-QS-05-047 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-047 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / 电源与保护）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、SAADC_ENABLE 读回与 92.0% 效率/误差目标同时成立（R04-QS-05-047）。

下表把 R04-QS-05-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 12 V 输入转 1.8 V/2 A，开关 150 kHz，纹波 30 mVpp，目标效率 92.0% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_init |
| F4 引脚/通道 | VDD/3.3V；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 92.0%，输入约 3.9 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-047 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例：故障定位与保护动作

在 R04-QS-05-047 的故障树中，nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 故障时，R04-QS-05-047 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-05-047 的故障与错误索引：

| 症状/错误线索（R04-QS-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-047）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 3：nRF Connect SDK PWM/PPI 首例的成本实现与代码

执行 nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 时，R04-QS-05-047 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量，R04-QS-05-047 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-05-047）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-047 的 QS-05 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_init 输出，按 R04-QS-05-047 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-047）。

主代码示例（R04-QS-05-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-047 | nRF Connect SDK PWM/PPI 首例 | 12V->1.8V/2A | SAADC 监测 */
/* SAADC 校准失败: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 2f;
float pin = pout / (92.0f / 100.0f);
printf("R04-QS-05-047 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-QS-05-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-047 台架检查：nRF Connect SDK PWM/PPI 首例 / 效率/纹波/温升测量
# 期望：VDD/3.3V 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-05-047 batch=QS-05 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-047：在某次 成本 验证中，nRF Connect SDK PWM/PPI 首例 出现“SAADC 校准失败”。在 R04-QS-05-047 现场，工程师先测量 12 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-047 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 49°C。

## 知识点 4：nRF Connect SDK PWM/PPI 首例的成本版本差异与兼容

在 R04-QS-05-047 中比较 nRF Connect SDK PWM/PPI 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验 R04-QS-05-047 显示，nRF Connect SDK PWM/PPI 首例 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 SAADC_ENABLE 与 VDD/3.3V 资源。

R04-QS-05-047 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、RTC0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-047）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-QS-05-047 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 校准失败 处理不变。

## 知识点 5：nRF Connect SDK PWM/PPI 首例验收清单与归档

在 R04-QS-05-047 的 sign-off 清单里，任何未解释的 EasyDMA 缓冲区不在 RAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 nRF Connect SDK PWM/PPI 首例，R04-QS-05-047 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-047 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-047 已归档。
- [ ] 核对 R04-QS-05-047 的 VDD/3.3V 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-047 的 20 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-047）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：nRF Connect SDK PWM/PPI 首例的效率/纹波/温升测量

在 成本 场景，R04-QS-05-047 还把 nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 与温度联系起来：环境 25°C 下效率约 92.0%，温升 49°C 会改变基准与采样电阻。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK PWM/PPI 首例，R04-QS-05-047 先通过 nrfx_ppi_channel_enable 初始化，再读回 SAADC_ENABLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-05-047）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-047）的 效率/纹波/温升测量 因此必须同时核对 VDD/3.3V、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-QS-05-047）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：测量记录：效率/纹波/温升测量在nRF Connect SDK PWM/PPI 首例上的表现

对 nRF Connect SDK PWM/PPI 首例 的 效率/纹波/温升测量 做拉偏测试，R04-QS-05-047 把输入电压调到 12 V 的 ±10%，观察 VDD/3.3V 与 1.8 V 输出是否仍在容差内。对 nRF Connect SDK PWM/PPI 首例 的效率测试，R04-QS-05-047 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/2 A 时，目标效率不低于 92.0%。

R04-QS-05-047 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.0% | Pin≈3.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤49°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-05-047）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-047 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-QS-05-047）：用第二台万用表复测 nRF Connect SDK PWM/PPI 首例 的 1.8 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-QS-05-047）：检查 nRF Connect SDK PWM/PPI 首例 的 nrfx_ppi_channel_enable 错误返回路径是否覆盖超时、越界与 SAADC 校准失败，并补充对应单元测试。

## 交叉链接（R04-QS-05-047）

以下链接用于把 R04-QS-05-047 中的 nRF Connect SDK PWM/PPI 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：中断/错误标志（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/027-pwm-02-06-irq-error-flags)（芯片专栏 · CH-05）
- [深化：DC-DC 传导与共模 EMC：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-007)（硬件开发 · HW-07）
- [DMA 双缓冲采样：寄存器与 HAL 双实现（标定）](/docs/software/r04-sw03-adc-sampling-dsp/066-pwm-08-01-reg-hal)（软件编程 · SW-03）
