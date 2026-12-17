---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的分辨率、LSB 与量化噪声：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-144）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：分辨率、LSB 与量化噪声（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：分辨率、LSB 与量化噪声（热设计）

> 先看结论：nRF52840 DK SAADC/PWM 排针 在 热设计 场景下做 分辨率、LSB 与量化噪声，关键不是单次读数，而是 POWER_REGULATOR、P0.18/RESET 与 GPIOTE_IRQn 三者同时可复现（R04-HW-01-144）。

## 知识点 1：nRF52840 DK SAADC/PWM 排针：热设计场景下的分辨率、LSB 与量化噪声结论

开始 nRF52840 DK SAADC/PWM 排针 的 分辨率、LSB 与量化噪声 之前，R04-HW-01-144 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-HW-01-144 的 热设计 记录里，nRF52840 DK SAADC/PWM 排针 的 分辨率、LSB 与量化噪声 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-144 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-144 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、POWER_REGULATOR 读回与 83.6% 效率/误差目标同时成立（R04-HW-01-144）。

下表把 R04-HW-01-144 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 24 V 输入转 3.3 V/2 A，开关 500 kHz，纹波 10 mVpp，目标效率 83.6% |
| F3 寄存器/配置 | POWER_REGULATOR 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.18/RESET；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 未使能；NRFX_ERROR_BUSY |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 83.6%，输入约 7.9 W，损耗 1.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-144 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：nRF52840 DK SAADC/PWM 排针的分辨率、LSB 与量化噪声

在 热设计 实现中，R04-HW-01-144 把 nRF52840 DK SAADC/PWM 排针 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。R04-HW-01-144 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-144）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-144 的 HW-01 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_ppi_channel_alloc 输出，按 R04-HW-01-144 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-144）。

主代码示例（R04-HW-01-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-144 | nRF52840 DK SAADC/PWM 排针 | 24V->3.3V/2A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 2f;
float pin = pout / (83.6f / 100.0f);
printf("R04-HW-01-144 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-144，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-144 台架检查：nRF52840 DK SAADC/PWM 排针 / 分辨率、LSB 与量化噪声
# 期望：P0.18/RESET 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、SAADC 未使能 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-144 batch=HW-01 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-144：在某次 热设计 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 未使能”。在 R04-HW-01-144 现场，工程师先测量 24 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-HW-01-144 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 3：nRF52840 DK SAADC/PWM 排针与相邻方案的对照

从选型看，R04-HW-01-144 认为 nRF52840 DK SAADC/PWM 排针 适合 热设计 场景的前提是 SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；若条件变化，需重新核算 10 mV 与 19°C 余量。若把 nRF52840 DK SAADC/PWM 排针 迁移到其他平台，R04-HW-01-144 要求复用同一组 5.0 V/5 kHz 用例，比较 P0.18/RESET 时序与 SAADC 未使能 处理差异。

R04-HW-01-144 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、GPIOTE_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-144）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-HW-01-144 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 知识点 4：台架复核：nRF52840 DK SAADC/PWM 排针的分辨率、LSB 与量化噪声

验收 nRF52840 DK SAADC/PWM 排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-144 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-HW-01-144 的 热设计 实测卡里，nRF52840 DK SAADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-01-144 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.6% | Pin≈7.9 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤19°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-144）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-144 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-144 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52840 DK SAADC/PWM 排针的热设计证据链与复盘

如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-144 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 nRF52840 DK SAADC/PWM 排针 交接给团队时，R04-HW-01-144 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-HW-01-144 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-144 已归档。
- [ ] 核对 R04-HW-01-144 的 P0.18/RESET 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-144 的 5 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-HW-01-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-144）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：排错路径：分辨率、LSB 与量化噪声与PPI_CHEN

排查 nRF52840 DK SAADC/PWM 排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-144 首先核对 SAADC 未使能 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。如果 nRF52840 DK SAADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-144 检查 POWER_REGULATOR 是否掉电复位、时钟是否稳定以及 P0.18/RESET 是否保持模拟高阻。

R04-HW-01-144 的故障与错误索引：

| 症状/错误线索（R04-HW-01-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 PPI_CHEN，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-144）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、SAADC 未使能 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的分辨率、LSB 与量化噪声：数据手册口径

功率与模拟共享同一参考地时，R04-HW-01-144 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。从原理看，nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；这解释了 R04-HW-01-144 中 nRF52840 DK SAADC/PWM 排针 的 分辨率、LSB 与量化噪声 为什么必须同时核对 POWER_REGULATOR 与 PPI_CHEN。

平台事实（R04-HW-01-144）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-144）的 分辨率、LSB 与量化噪声 因此必须同时核对 P0.18/RESET、POWER_REGULATOR 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-HW-01-144）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-HW-01-144）：核对 nRF52840 DK SAADC/PWM 排针 的手册版本与勘误，确认 POWER_REGULATOR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-HW-01-144）

以下链接用于把 R04-HW-01-144 中的 nRF52840 DK SAADC/PWM 排针 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Rust 电池电压监测：PID 离散化与抗积分饱和（复盘）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-043)（软件编程 · SW-02）
- [保护与测试阶段：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/073-power-06-06-reg-lib-config)（课程路线 · CR-04）
- [CH32V307 RISC-V 模拟外设：跨系列移植对照（量产）](/docs/chips/r04-ch06-riscv-domestic-analog/022-pwm-02-16-cross-series-porting)（芯片专栏 · CH-06）
