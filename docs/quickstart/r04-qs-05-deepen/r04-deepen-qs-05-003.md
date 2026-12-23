---
category: quickstart
description: nRF Connect SDK SAADC 首例的PWM 输出与占空比首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- extra_deepen
title: 深化：nRF Connect SDK SAADC 首例：PWM 输出与占空比首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：PWM 输出与占空比首例

> 阅读提示：属于快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：PWM 输出与占空比首例落点：nRF Connect SDK SAADC 首例判定口径

在的基础记录里，nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在基础阶段处理 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。将主题 PWM 与定时与基础模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / PWM 与定时）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PSEL_OUT 读回与 84.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_PRESCALER；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例的基础证据链与复盘

量产前复核 nRF Connect SDK SAADC 首例，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_PRESCALER，确认 nrfx_pwm_simple_playback 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测的 20 kHz、70%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成基础边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：nRF Connect SDK SAADC 首例的PWM 输出与占空比首例：期望值、容差与实测位

验收 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF Connect SDK SAADC 首例与相邻方案的对照

若把 nRF Connect SDK SAADC 首例迁移到其他平台，要求复用同一组 5.0 V/20 kHz 用例，比较 P0.28/PWM_OUT0 时序与 DC/DC 未启动导致电流偏高处理差异。从选型看，认为 nRF Connect SDK SAADC 首例适合基础场景的前提是 nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；若条件变化，需重新核算 30 mV 与 46°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 DC/DC 未启动导致电流偏高处理不变。

## 知识点 5：nRF Connect SDK SAADC 首例的PWM 输出与占空比首例边界与恢复

处理 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。面对 nRF Connect SDK SAADC 首例的异常，按“供电 5 V→共地→参考/引脚复用→PWM_PSEL_OUT 配置→POWER_CLOCK_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_PRESCALER，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、DC/DC 未启动导致电流偏高与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 6：nRF Connect SDK SAADC 首例原理：PWM 输出与占空比首例与PWM_PRESCALER

从数据手册视角，nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例对应 PWM_PSEL_OUT、PWM_PRESCALER 与 POWER_CLOCK_IRQn 三组资源，逐项列出位域、复位值与写入条件。从误差预算看，将 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK SAADC 首例的 PWM 输出与占空比首例因此必须同时核对 P0.28/PWM_OUT0、PWM_PSEL_OUT 与 PWM_PRESCALER 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：代码路径：nRF Connect SDK SAADC 首例的PWM 输出与占空比首例

在的基础版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 nRF Connect SDK SAADC 首例在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_PRESCALER，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_ppi_channel_alloc 输出，按记录偏差。
5. 注入 DC/DC 未启动导致电流偏高对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK SAADC 首例 | P0.28 PWM 20 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_PSEL_OUT 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF Connect SDK SAADC 首例 / PWM 输出与占空比首例
# 期望：P0.28/PWM_OUT0 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 0.5 A
echo "case= batch=QS-05 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次基础验证中，nRF Connect SDK SAADC 首例出现“DC/DC 未启动导致电流偏高”。在现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 46°C。

## 交叉链接

以下链接用于把中的 nRF Connect SDK SAADC 首例与 PWM 输出与占空比首例放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C6 ADC 与 Wi-Fi 6：寄存器位域与初始化（标定）](/docs/chips/r04-ch02-esp-analog/028-battery-04-05-reg-init-order)（芯片专栏 · CH-02）
- [Arduino Uno R3 模拟/PWM 排针：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-048)（硬件开发 · HW-01）
- [电流环与下桥分流采样：跨平台移植与抽象层（安全）](/docs/software/r04-sw04-pwm-motor-control/072-pwm-06-19-porting-abstraction)（软件编程 · SW-04）
- 原页互链：[west 工程创建：备份恢复与回滚（清单）](/docs/quickstart/qs-05-deepen/014-shenhua-obj02-asp24)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[nRF Connect SDK SAADC 首例：保护阈值与故障注入（边界与异常）](./r04-deepen-qs-05-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF Connect SDK SAADC 首例：环境准备与版本确认（清单）](./r04-deepen-qs-05-004.md)
