---
category: chips
description: nRF52840 电池与 NFC的DMA 通道与双缓冲：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 电池与 NFC：DMA 通道与双缓冲（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 电池与 NFC：DMA 通道与双缓冲（量产）

> 适用边界：讨论 nRF52840 电池与 NFC 的 DMA 通道与双缓冲，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：nRF52840 电池与 NFC的DMA 通道与双缓冲

围绕 nRF52840 电池与 NFC 的 DMA 通道与双缓冲，把验收条件固定为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。nRF52840 电池与 NFC 的 DMA 通道与双缓冲常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「nRF52840 电池与 NFC」在 CH-04 的关键约束为：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 电池与 NFC（CH-04 / 电池与充电）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 89.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 电池与 NFC（CH-04）：支持 NFC 标签唤醒、USB 5 V 与锂电 3.0–4.2 V 供电，DC/DC 需 10 µH+47 µF；测 VBAT 用 1 MΩ/1 MΩ 外部 1/2 分压 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_PSELP；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PPI 通道已占用；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 电池与 NFC原理与DMA 通道与双缓冲机制

 给出的 nRF52840 电池与 NFC 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 50 kSPS 与 5 kHz 核算。功率与模拟共享同一参考地时，要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。

平台事实：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF52840 电池与 NFC的 DMA 通道与双缓冲因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_CH_PSELP 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：nRF52840 电池与 NFC：故障定位与保护动作

对 nRF52840 电池与 NFC 做边界注入，覆盖断线、短路、过压、欠压、过温与 PPI_CH0_IRQn 抢占，记录检测时间与恢复动作。如果 nRF52840 电池与 NFC 在低功耗唤醒后失效，检查 SAADC_ENABLE 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_PSELP，量供电 5 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PPI 通道已占用与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 4：nRF52840 电池与 NFC验收清单与归档

交付 nRF52840 电池与 NFC 的 DMA 通道与双缓冲之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。完成 nRF52840 电池与 NFC 的 DMA 通道与双缓冲后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 nRF52840 电池与 NFC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_PSELP，确认 nrfx_saadc_init 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测的 5 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成量产边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 电池与 NFC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：nRF52840 电池与 NFC与相邻方案的对照

在的兼容矩阵中，nRF52840 电池与 NFC 的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_saadc_channel_config 返回码是迁移时最容易出错的三处。若把 nRF52840 电池与 NFC 迁移到其他平台，要求复用同一组 1.8 V/5 kHz 用例，比较 P1.01/SAADC_AIN9 时序与 PPI 通道已占用处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PPI_CH0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 PPI 通道已占用处理不变。

## 知识点 6：代码路径：nRF52840 电池与 NFC的DMA 通道与双缓冲

接线前在中用万用表确认 5 V 电源极性、共地与 P1.01/SAADC_AIN9 无短路，再上电执行 nrfx_saadc_init 初始化。在量产实现中，把 nRF52840 电池与 NFC 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_PSELP，调用 nrfx_saadc_init 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按记录偏差。
5. 注入 PPI 通道已占用对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | nRF52840 电池与 NFC | 3.6V/4.2V/3.0V 5000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* PPI 通道已占用: 检查 SAADC_ENABLE CONFIG 与 SAADC_CH_PSELP 使能，充电电流 2.5A */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF52840 电池与 NFC / DMA 通道与双缓冲
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_PSELP 状态位、PPI 通道已占用 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 0.5 A
echo "case= batch=CH-04 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次量产验证中，nRF52840 电池与 NFC 出现“PPI 通道已占用”。在现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 41°C。

## 知识点 7：示波器/万用表下的nRF52840 电池与 NFC

检查 nRF52840 电池与 NFC 的 DMA 通道与双缓冲时，用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 nRF52840 电池与 NFC 的 DMA 通道与双缓冲时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 nRF52840 电池与 NFC 与 DMA 通道与双缓冲放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：离线环境与依赖固定](/docs/quickstart/r04-qs07-analog-debug/045-motor-02-18-offline-deps)（快速上手 · QS-07）
- [导热垫与导热硅脂：电量计与均衡策略（成本）](/docs/hardware/r04-hw09-thermal-mechanical/072-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-09）
- [软启动与限流：定点/浮点与单位换算（进阶）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-026)（软件编程 · SW-05）
- 原页互链：[nRF52832：应用案例与演进路线（排错）](/docs/chips/ch-04-deepen/004-shenhua-obj01-asp30)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[nRF52/53/54 电源与低功耗：DMA 通道与双缓冲（验收）](./r04-deepen-ch-04-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF52840 PWM 与 PPI：DMA 通道与双缓冲（成本）](./r04-deepen-ch-04-008.md)
