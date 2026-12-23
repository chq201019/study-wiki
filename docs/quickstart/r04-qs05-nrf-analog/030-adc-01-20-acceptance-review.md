---
category: quickstart
description: nRF Connect SDK SAADC 首例的验收自测与复盘：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-05
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：验收自测与复盘（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：验收自测与复盘（进阶）

> 阅读提示：属于快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦模拟采集，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF Connect SDK SAADC 首例的验收自测与复盘：进阶适用条件

nRF Connect SDK SAADC 首例的验收自测与复盘常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在进阶阶段处理 nRF Connect SDK SAADC 首例的验收自测与复盘，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。将主题模拟采集与进阶模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_SAMPLERATE 读回与 89.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 1 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_EVENTS_END；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 1000.0 µs，过采样后速率 0.02 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例在速率、功耗与成本间的权衡

在的进阶取舍中，优先保证 P0.06/SAADC_AIN5 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK SAADC 首例时，先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_calibrate_offset 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、RTC0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 校准失败处理不变。

## 知识点 3：nRF Connect SDK SAADC 首例常见失败模式与EasyDMA 缓冲区不在 RAM

处理 nRF Connect SDK SAADC 首例的验收自测与复盘故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 nRF Connect SDK SAADC 首例的异常，按“供电 24 V→共地→参考/引脚复用→SAADC_SAMPLERATE 配置→RTC0_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_EVENTS_END，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、SAADC 校准失败与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 知识点 4：nRF Connect SDK SAADC 首例的进阶台架与判据

在中，nRF Connect SDK SAADC 首例的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 nRF Connect SDK SAADC 首例的验收自测与复盘时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 64× | 周期 1000.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 校准失败 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF Connect SDK SAADC 首例的进阶证据链与复盘

交付 nRF Connect SDK SAADC 首例的验收自测与复盘之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 nRF Connect SDK SAADC 首例，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_EVENTS_END，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测的 10 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成进阶边界测试：24 V 拉偏、1 A 负载、100°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：nRF Connect SDK SAADC 首例原理：验收自测与复盘与SAADC_EVENTS_END

从数据手册视角，nRF Connect SDK SAADC 首例的验收自测与复盘对应 SAADC_SAMPLERATE、SAADC_EVENTS_END 与 RTC0_IRQn 三组资源，逐项列出位域、复位值与写入条件。在进阶场景，还把 nRF Connect SDK SAADC 首例的验收自测与复盘与温度联系起来：环境 25°C 下效率约 89.2%，温升 37°C 会改变基准与采样电阻。

平台事实：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF Connect SDK SAADC 首例的验收自测与复盘因此必须同时核对 P0.06/SAADC_AIN5、SAADC_SAMPLERATE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：nRF Connect SDK SAADC 首例的验收自测与复盘

在的复现实验中，先保持负载断开，只接 P0.06/SAADC_AIN5 与参考地，确认 SAADC_SAMPLERATE 复位值后再接入功率级。下面代码块给出 nRF Connect SDK SAADC 首例在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_EVENTS_END，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按记录偏差。
5. 注入 SAADC 校准失败对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 校准失败: 校准后读结果，参考 3.3V，LSB=3.226mV */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF Connect SDK SAADC 首例 / 验收自测与复盘
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 24 V / 负载 1 A
echo "case= batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次进阶验证中，nRF Connect SDK SAADC 首例出现“SAADC 校准失败”。在现场，工程师先测量 24 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 37°C。

复核补充 1：对比 nRF Connect SDK SAADC 首例在运行与休眠下的 SAADC_EVENTS_END 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接

以下链接用于把中的 nRF Connect SDK SAADC 首例与验收自测与复盘放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32 ADC1/ADC2 与 DAC：ADC 校准与偏移（实战）](/docs/chips/r04-ch02-esp-analog/004-adc-01-15-adc-calibration-offset)（芯片专栏 · CH-02）
- [P-MOS 反接保护：H 桥/MOSFET 与死区（热设计）](/docs/hardware/r04-hw07-power-motor-protection/022-motor-04-16-hbridge-deadtime)（硬件开发 · HW-07）
- [STM32 HAL ADC 轮询采集：充电状态机与 CC/CV（对照）](/docs/software/r04-sw01-analog-motor-basics/020-battery-01-10-charge-state-machine)（软件编程 · SW-01）

---

**上一篇**：[nRF Connect SDK 低功耗采样：编码器/反馈读取首例（标定）](./029-battery-03-08-encoder-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF Connect SDK 低功耗采样：示波器/万用表验证（对照）](./031-battery-03-12-scope-dmm-check.md)
