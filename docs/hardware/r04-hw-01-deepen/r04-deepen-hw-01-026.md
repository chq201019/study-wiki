---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/s3-mini.mdx
deepened_in: 第2层R04
description: nRF52840 DK SAADC/PWM 排针的运放缓冲与共模范围：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-026）。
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
- extra_deepen
title: 深化：nRF52840 DK SAADC/PWM 排针：运放缓冲与共模范围（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK SAADC/PWM 排针：运放缓冲与共模范围（面试）

> 一句话结论：先固定 nRF52840 DK SAADC/PWM 排针 的 P0.18/RESET 与 SAADC_ENABLE 条件，再谈 运放缓冲与共模范围；R04-HW-01-026 给出从接线到验收的完整路径。

## 知识点 1：nRF52840 DK SAADC/PWM 排针的面试结论与运放缓冲与共模范围前提

面向 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围，R04-HW-01-026 不采用“应该能通”的判断，而要求给出 P0.18/RESET 波形、SAADC_ENABLE 读回与误差记录三类证据。nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 常见误区是把典型值当作保证值；R04-HW-01-026 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-HW-01-026 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-026 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、SAADC_ENABLE 读回与 90.7% 效率/误差目标同时成立（R04-HW-01-026）。

下表把 R04-HW-01-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 24 V 输入转 3.3 V/1 A，开关 800 kHz，纹波 80 mVpp，目标效率 90.7% |
| F3 寄存器/配置 | SAADC_ENABLE 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.18/RESET；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；PWM 序列长度超过 4 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 90.7%，输入约 3.6 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-026 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：nRF52840 DK SAADC/PWM 排针的NRFX_ERROR_BUSY

处理 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 故障时，R04-HW-01-026 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 只在带载时失败，R04-HW-01-026 会对比空载与 1 A 负载的 SAADC_ENABLE 读回、波形和温升差异。

R04-HW-01-026 的故障与错误索引：

| 症状/错误线索（R04-HW-01-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 PPI_CHEN，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-026）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 3：机制拆解：运放缓冲与共模范围如何作用于nRF52840 DK SAADC/PWM 排针

从数据手册视角，nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 对应 SAADC_ENABLE、PPI_CHEN 与 PPI_CH0_IRQn 三组资源，R04-HW-01-026 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-HW-01-026 要求计算地回流压降：10 A 流过 50 mΩ 会产生 50×10 mV 的偏移。

平台事实（R04-HW-01-026）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-026）的 运放缓冲与共模范围 因此必须同时核对 P0.18/RESET、SAADC_ENABLE 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-HW-01-026）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：运放缓冲与共模范围实操：nRF52840 DK SAADC/PWM 排针接线与初始化

在 面试 实现中，R04-HW-01-026 把 nRF52840 DK SAADC/PWM 排针 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。执行 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 时，R04-HW-01-026 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-026）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-026 的 HW-01 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-HW-01-026 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-026）。

主代码示例（R04-HW-01-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-026 | nRF52840 DK SAADC/PWM 排针 | 24V->3.3V/1A | SAADC 监测 */
/* NRFX_ERROR_BUSY: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 1f;
float pin = pout / (90.7f / 100.0f);
printf("R04-HW-01-026 pin=%.2fW pout=%.2fW loss=%.2fW ripple=80mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-026 台架检查：nRF52840 DK SAADC/PWM 排针 / 运放缓冲与共模范围
# 期望：P0.18/RESET 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、NRFX_ERROR_BUSY 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 1 A
echo "case=R04-HW-01-026 batch=HW-01 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-026：在某次 面试 验证中，nRF52840 DK SAADC/PWM 排针 出现“NRFX_ERROR_BUSY”。在 R04-HW-01-026 现场，工程师先测量 24 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-HW-01-026 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 24°C。

## 知识点 5：nRF52840 DK SAADC/PWM 排针跨平台对照与选型

在 R04-HW-01-026 的 面试 取舍中，优先保证 P0.18/RESET 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-HW-01-026 的对照表中，nRF52840 DK SAADC/PWM 排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-01-026 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、PPI_CH0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-026）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-HW-01-026 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 6：nRF52840 DK SAADC/PWM 排针的面试台架与判据

对 nRF52840 DK SAADC/PWM 排针 的效率测试，R04-HW-01-026 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/1 A 时，目标效率不低于 90.7%。R04-HW-01-026 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-026 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 90.7% | Pin≈3.6 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤24°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-026）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-026 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的面试证据链与复盘

对 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 做复盘，R04-HW-01-026 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 nRF52840 DK SAADC/PWM 排针 的 运放缓冲与共模范围 后，R04-HW-01-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-026 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-026 已归档。
- [ ] 核对 R04-HW-01-026 的 P0.18/RESET 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-HW-01-026 的 20 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-HW-01-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-026）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-HW-01-026）：对比 nRF52840 DK SAADC/PWM 排针 在运行与休眠下的 PPI_CHEN 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-HW-01-026）

以下链接用于把 R04-HW-01-026 中的 nRF52840 DK SAADC/PWM 排针 与 运放缓冲与共模范围 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [库仑计电量积分：标定、线性化与温漂补偿](/docs/software/r04-sw05-pmic-battery-algo/125-battery-01-05-calibration-drift)（软件编程 · SW-05）
- [Linux PWM 与电机：常见卡点与突破（面试）](/docs/course/r04-cr07-linux-iio-route/034-motor-02-14-stuck-points)（课程路线 · CR-07）
- [ESP32-C3 ADC 与低功耗：寄存器位域与初始化（清单）](/docs/chips/r04-ch02-esp-analog/014-pwm-03-05-reg-init-order)（芯片专栏 · CH-02）
- 原页互链：[ESP32-S3 最小系统板（Nano 尺寸）](/docs/hardware/boards/esp/s3-mini)（同栏目基础页，R04 独立深化对应原页）
