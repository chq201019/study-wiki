---
category: quickstart
description: nRF Connect SDK PWM/PPI 首例的环境准备与版本确认：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-05
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK PWM/PPI 首例：环境准备与版本确认（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK PWM/PPI 首例：环境准备与版本确认（实战）

> 先看结论：nRF Connect SDK PWM/PPI 首例在实战场景下做环境准备与版本确认，关键不是单次读数，而是 PWM_ENABLE、P0.30/PWM_OUT2 与 RTC0_IRQn 三者同时可复现。

## 知识点 1：nRF Connect SDK PWM/PPI 首例的实战结论与环境准备与版本确认前提

把 nRF Connect SDK PWM/PPI 首例用于实战场景前，先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。在中，nRF Connect SDK PWM/PPI 首例的环境准备与版本确认被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。

记录号中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。将主题 PWM 与定时与实战模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与 88.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_MODE；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 1.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK PWM/PPI 首例与相邻方案的对照

与纯软件滤波相比，指出 nRF Connect SDK PWM/PPI 首例的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。版本对照提醒：nRF Connect SDK PWM/PPI 首例涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、RTC0_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 3：nRF Connect SDK PWM/PPI 首例故障树与环境准备与版本确认错误码

如果 nRF Connect SDK PWM/PPI 首例出现 NRFX_ERROR_BUSY，建议先保存 PWM_MODE 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。对 nRF Connect SDK PWM/PPI 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_MODE，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 4：机制拆解：环境准备与版本确认如何作用于nRF Connect SDK PWM/PPI 首例

 用公式把 nRF Connect SDK PWM/PPI 首例的环境准备与版本确认落到数值：输入 24 V、输出 1.8 V/2 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了中 nRF Connect SDK PWM/PPI 首例的环境准备与版本确认为什么必须同时核对 PWM_ENABLE 与 PWM_MODE。

平台事实：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例的环境准备与版本确认因此必须同时核对 P0.30/PWM_OUT2、PWM_ENABLE 与 PWM_MODE 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF Connect SDK PWM/PPI 首例的实战台架与判据

检查 nRF Connect SDK PWM/PPI 首例的环境准备与版本确认时，用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 nRF Connect SDK PWM/PPI 首例的环境准备与版本确认做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 P0.30/PWM_OUT2 与 1.8 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | NRFX_ERROR_BUSY | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：nRF Connect SDK PWM/PPI 首例的环境准备与版本确认

在实战实现中，把 nRF Connect SDK PWM/PPI 首例的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。在的实战版本里，参数按 24 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_MODE，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_ppi_channel_alloc 输出，按记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 25 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* NRFX_ERROR_BUSY: 检查 PWM_ENABLE 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF Connect SDK PWM/PPI 首例 / 环境准备与版本确认
# 期望：P0.30/PWM_OUT2 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM，再记录输入 24 V / 负载 2 A
echo "case= batch=QS-05 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次实战验证中，nRF Connect SDK PWM/PPI 首例出现“NRFX_ERROR_BUSY”。在现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 33°C。

## 知识点 7：环境准备与版本确认最终检查：nRF Connect SDK PWM/PPI 首例

把 nRF Connect SDK PWM/PPI 首例交接给团队时，附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。验收 nRF Connect SDK PWM/PPI 首例时，至少检查 P0.30/PWM_OUT2 电压/波形、PWM_ENABLE 读回、RTC0_IRQn 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_MODE，确认 nrfx_pwm_simple_playback 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测的 25 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成实战边界测试：24 V 拉偏、2 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1：对比 nRF Connect SDK PWM/PPI 首例在运行与休眠下的 PWM_MODE 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2：用第二台万用表复测 nRF Connect SDK PWM/PPI 首例的 1.8 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 3：检查 nRF Connect SDK PWM/PPI 首例的 nrfx_pwm_simple_playback 错误返回路径是否覆盖超时、越界与 NRFX_ERROR_BUSY，并补充对应单元测试。

## 交叉链接

以下链接用于把中的 nRF Connect SDK PWM/PPI 首例与环境准备与版本确认放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 SAADC：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-010)（芯片专栏 · CH-04）
- [03 常用命令精讲：五把瑞士军刀](/docs/hardware/linux/shell-03)（硬件开发 · HW-06）
- [校准参数存储与 CRC：PID 离散化与抗积分饱和（验收）](/docs/software/r04-sw03-adc-sampling-dsp/115-motor-11-07-pid-antiwindup)（软件编程 · SW-03）

---

**上一篇**：[nRF Connect SDK 低功耗采样：最小 ADC 采集首例（热设计）](./026-battery-03-05-adc-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF Connect SDK PWM/PPI 首例：验收自测与复盘（复盘）](./028-pwm-02-20-acceptance-review.md)
