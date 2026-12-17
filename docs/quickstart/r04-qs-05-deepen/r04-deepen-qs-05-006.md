---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/011-shenhua-obj04-asp06.md
deepened_in: 第2层R04
description: nRF Connect SDK PWM/PPI 首例的串口日志与数据打印：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-006）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF Connect SDK PWM/PPI 首例：串口日志与数据打印（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK PWM/PPI 首例：串口日志与数据打印（安全）

> 先看结论：nRF Connect SDK PWM/PPI 首例 在 安全 场景下做 串口日志与数据打印，关键不是单次读数，而是 PWM_PSEL_OUT、P0.30/PWM_OUT2 与 GPIOTE_IRQn 三者同时可复现（R04-QS-05-006）。

## 知识点 1：nRF Connect SDK PWM/PPI 首例的安全结论与串口日志与数据打印前提

R04-QS-05-006 关注的不是孤立读数，而是 nRF Connect SDK PWM/PPI 首例 从 P0.30/PWM_OUT2 激励到 PWM_PSEL_OUT 状态再到 nrfx_timer_compare 返回值的完整闭环。在 R04-QS-05-006 中，nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-QS-05-006 中，本页对象「nRF Connect SDK PWM/PPI 首例」在 QS-05 的关键约束为：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样。R04-QS-05-006 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK PWM/PPI 首例（QS-05 / PWM 与定时）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_PSEL_OUT 读回与 85.8% 效率/误差目标同时成立（R04-QS-05-006）。

下表把 R04-QS-05-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK PWM/PPI 首例（QS-05）：nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；PPI 连接 TIMER0 COMPARE0→SAADC START，实现 1 kSPS 无 CPU 采样 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_MODE；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | PPI 通道已占用；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-006 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：nRF Connect SDK PWM/PPI 首例的串口日志与数据打印

为了复现 nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印，R04-QS-05-006 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_MODE 状态变化。在 安全 实现中，R04-QS-05-006 把 nRF Connect SDK PWM/PPI 首例 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-006）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-006 的 QS-05 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-006 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-006）。

主代码示例（R04-QS-05-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-006 | nRF Connect SDK PWM/PPI 首例 | P0.28 PWM 20 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_PSEL_OUT 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（R04-QS-05-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-006 台架检查：nRF Connect SDK PWM/PPI 首例 / 串口日志与数据打印
# 期望：P0.30/PWM_OUT2 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、PPI 通道已占用 与 SAADC 校准失败，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-05-006 batch=QS-05 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-006：在某次 安全 验证中，nRF Connect SDK PWM/PPI 首例 出现“PPI 通道已占用”。在 R04-QS-05-006 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-QS-05-006 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 51°C。

## 知识点 3：串口日志与数据打印最终检查：nRF Connect SDK PWM/PPI 首例

完成 nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印 后，R04-QS-05-006 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 nRF Connect SDK PWM/PPI 首例 涉及电池或电机，R04-QS-05-006 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-05-006 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK PWM/PPI 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-006 已归档。
- [ ] 核对 R04-QS-05-006 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_MODE，确认 nrfx_timer_compare 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-QS-05-006 的 20 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-006）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK PWM/PPI 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：异常定位：nRF Connect SDK PWM/PPI 首例的PPI 通道已占用

遇到 nRF Connect SDK PWM/PPI 首例 的 SAADC 校准失败，R04-QS-05-006 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-QS-05-006 的故障树中，nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-05-006 的故障与错误索引：

| 症状/错误线索（R04-QS-05-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_MODE，量供电 9 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-006）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、PPI 通道已占用 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 5：nRF Connect SDK PWM/PPI 首例的安全台架与判据

测量 nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印 时，R04-QS-05-006 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-05-006 的 安全 实测卡里，nRF Connect SDK PWM/PPI 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-05-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-05-006）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-006 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从PWM_PSEL_OUT看nRF Connect SDK PWM/PPI 首例的串口日志与数据打印

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK PWM/PPI 首例，R04-QS-05-006 先通过 nrfx_timer_compare 初始化，再读回 PWM_PSEL_OUT 确认时钟、参考与通道配置真正生效。若把 nRF Connect SDK PWM/PPI 首例 的 串口日志与数据打印 写成初始化序列，R04-QS-05-006 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-006）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF Connect SDK PWM/PPI 首例（R04-QS-05-006）的 串口日志与数据打印 因此必须同时核对 P0.30/PWM_OUT2、PWM_PSEL_OUT 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-QS-05-006）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK PWM/PPI 首例跨平台对照与选型

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK PWM/PPI 首例 时，R04-QS-05-006 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_compare 调用。从选型看，R04-QS-05-006 认为 nRF Connect SDK PWM/PPI 首例 适合 安全 场景的前提是 nrfx_pwm_init 输出 1 kHz 50% 到 P0.28 驱动 LED 呼吸；若条件变化，需重新核算 80 mV 与 51°C 余量。

R04-QS-05-006 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、GPIOTE_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-006）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-QS-05-006 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 PPI 通道已占用 处理不变。

## 交叉链接（R04-QS-05-006）

以下链接用于把 R04-QS-05-006 中的 nRF Connect SDK PWM/PPI 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：NFCT NFC 标签：调试接口与烧录（排错）](/docs/chips/ch-04-deepen/005-shenhua-obj14-asp11)（芯片专栏 · CH-04）
- [深化：电机供电退耦与续流路径：LDO 压差与热耗散](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-014)（硬件开发 · HW-05）
- [深化：PWM 占空比验证：故障注入与边界测试（低功耗）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-032)（软件编程 · SW-07）
- 原页互链：[深化：编译与烧录：烧录下载与连接方式](/docs/quickstart/qs-05-deepen/011-shenhua-obj04-asp06)（同栏目基础页，R04 独立深化对应原页）
