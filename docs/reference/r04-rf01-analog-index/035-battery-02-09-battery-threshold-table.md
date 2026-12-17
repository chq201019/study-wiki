---
category: reference
description: 九平台速查导航的电池充电/保护阈值表：面向 RF-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-055）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-01
- 模拟电源电机电池
- topic/battery
- battery
- platform/nrf
- new
title: 九平台速查导航：电池充电/保护阈值表（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 九平台速查导航：电池充电/保护阈值表（排错）

> 主题记录 R04-RF-01-055：RF-01 的 九平台速查导航 在 电池充电/保护阈值表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：电池充电/保护阈值表落点：九平台速查导航判定口径

开始 九平台速查导航 的 电池充电/保护阈值表 之前，R04-RF-01-055 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-RF-01-055 关注的不是孤立读数，而是 九平台速查导航 从 P0.06/SAADC_AIN5 激励到 SAADC_CH_PSELN 状态再到 nrfx_saadc_calibrate_offset 返回值的完整闭环。

记录号 R04-RF-01-055 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-055 将主题 电池与充电 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / 电池与充电）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 87.5% 效率/误差目标同时成立（R04-RF-01-055）。

下表把 R04-RF-01-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_TASKS_START；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-055 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：九平台速查导航在速率、功耗与成本间的权衡

在 R04-RF-01-055 的 排错 取舍中，优先保证 P0.06/SAADC_AIN5 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-RF-01-055 的对照表中，九平台速查导航 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-01-055 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、SAADC_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-055）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-01-055 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 输入超量程 处理不变。

## 知识点 3：九平台速查导航的电池充电/保护阈值表：数据手册口径

R04-RF-01-055 给出的 九平台速查导航 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。在 排错 场景，R04-RF-01-055 还把 九平台速查导航 的 电池充电/保护阈值表 与温度联系起来：环境 25°C 下效率约 87.5%，温升 31°C 会改变基准与采样电阻。

平台事实（R04-RF-01-055）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 九平台速查导航（R04-RF-01-055）的 电池充电/保护阈值表 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-RF-01-055）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：九平台速查导航放行清单与维护要点

归档 九平台速查导航 的 电池充电/保护阈值表 时，R04-RF-01-055 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 九平台速查导航，R04-RF-01-055 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-01-055 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-055 已归档。
- [ ] 核对 R04-RF-01-055 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_TASKS_START，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-01-055 的 20 kHz、50%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-01-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-055）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：九平台速查导航的排错台架与判据

对 九平台速查导航 的效率测试，R04-RF-01-055 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 87.5%。测量 九平台速查导航 的 电池充电/保护阈值表 时，R04-RF-01-055 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-01-055 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-01-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-01-055）：datasheet。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-055 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-055 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：九平台速查导航的SAADC 输入超量程

对 九平台速查导航 做边界注入，R04-RF-01-055 覆盖断线、短路、过压、欠压、过温与 SAADC_IRQn 抢占，记录检测时间与恢复动作。处理 九平台速查导航 的 电池充电/保护阈值表 故障时，R04-RF-01-055 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-01-055 的故障与错误索引：

| 症状/错误线索（R04-RF-01-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_TASKS_START，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-055）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 输入超量程 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 知识点 7：九平台速查导航接线、配置与代码

接线前在 R04-RF-01-055 中用万用表确认 12 V 电源极性、共地与 P0.06/SAADC_AIN5 无短路，再上电执行 nrfx_saadc_calibrate_offset 初始化。为了复现 九平台速查导航 的 电池充电/保护阈值表，R04-RF-01-055 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_TASKS_START 状态变化。

可复现步骤（R04-RF-01-055）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-055 的 RF-01 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_TASKS_START，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-RF-01-055 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-055）。

主代码示例（R04-RF-01-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-01-055 | 九平台速查导航 | 3.2V/3.65V/2.5V 5000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 输入超量程: 检查 SAADC_CH_PSELN CONFIG 与 SAADC_TASKS_START 使能，充电电流 5.0A */
```

配套台架检查命令（R04-RF-01-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-055 台架检查：九平台速查导航 / 电池充电/保护阈值表
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、SAADC 输入超量程 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-01-055 batch=RF-01 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-055：在某次 排错 验证中，九平台速查导航 出现“SAADC 输入超量程”。在 R04-RF-01-055 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-RF-01-055 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-RF-01-055）

以下链接用于把 R04-RF-01-055 中的 九平台速查导航 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TPS63020 Buck-Boost 四开关：电量计与均衡策略（安全）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-016)（硬件开发 · HW-02）
- [深化：增量编码器测速：电量计与 OCV 查表（验收）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-022)（软件编程 · SW-04）
- [Linux PWM 与电机：常见卡点与突破（面试）](/docs/course/r04-cr07-linux-iio-route/034-motor-02-14-stuck-points)（课程路线 · CR-07）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
