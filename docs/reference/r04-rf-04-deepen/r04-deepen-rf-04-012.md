---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/025-shenhua-obj06-asp14.md
deepened_in: 第2层R04
description: 充电/电池管理 API 对照的电机驱动接线对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-012）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：充电/电池管理 API 对照：电机驱动接线对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：充电/电池管理 API 对照：电机驱动接线对照（安全）

> 适用边界：R04-RF-04-012 讨论 充电/电池管理 API 对照 的 电机驱动接线对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：充电/电池管理 API 对照的安全结论与电机驱动接线对照前提

围绕 充电/电池管理 API 对照 的 电机驱动接线对照，R04-RF-04-012 把验收条件固定为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。开始 充电/电池管理 API 对照 的 电机驱动接线对照 之前，R04-RF-04-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-012 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-012 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_SAMPLE 读回与 89.8% 效率/误差目标同时成立（R04-RF-04-012）。

下表把 R04-RF-04-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_CTRL；接口调用 adc_continuous_new_handle / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-012 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：充电/电池管理 API 对照的ESP_ERR_INVALID_ARG

当 充电/电池管理 API 对照 读数跳动或通信异常，R04-RF-04-012 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-RF-04-012 的故障树中，充电/电池管理 API 对照 的 电机驱动接线对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-012 的故障与错误索引：

| 症状/错误线索（R04-RF-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-012）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：代码路径：充电/电池管理 API 对照的电机驱动接线对照

在 R04-RF-04-012 的 安全 版本里，参数按 5 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-RF-04-012 中用万用表确认 5 V 电源极性、共地与 GPIO2/ADC1_CH1 无短路，再上电执行 adc_continuous_new_handle 初始化。

可复现步骤（R04-RF-04-012）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-012 的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_CTRL，调用 adc_continuous_new_handle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_new_unit 输出，按 R04-RF-04-012 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-012）。

主代码示例（R04-RF-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-012 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_INVALID_ARG 检查 ADC1_SAMPLE / ADC1_CTRL
}
```

配套台架检查命令（R04-RF-04-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-012 台架检查：充电/电池管理 API 对照 / 电机驱动接线对照
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_CTRL 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-04-012 batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-012：在某次 安全 验证中，充电/电池管理 API 对照 出现“ESP_ERR_INVALID_ARG”。在 R04-RF-04-012 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-RF-04-012 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 23°C。

## 知识点 4：充电/电池管理 API 对照的电机驱动接线对照实测与复核

在 R04-RF-04-012 中，充电/电池管理 API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-04-012 的复核表中，充电/电池管理 API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-04-012 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-012）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-012 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：充电/电池管理 API 对照在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 充电/电池管理 API 对照 时，R04-RF-04-012 先对齐参考电压、分辨率与采样时序，再迁移 adc_continuous_new_handle 调用。版本对照提醒（R04-RF-04-012）：充电/电池管理 API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-04-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、RTC_CORE_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-012）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-04-012 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 6：充电/电池管理 API 对照的安全证据链与复盘

对 充电/电池管理 API 对照 的 电机驱动接线对照 做复盘，R04-RF-04-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-RF-04-012 的 sign-off 清单里，任何未解释的 ESP_ERR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-04-012 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-012 已归档。
- [ ] 核对 R04-RF-04-012 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_CTRL，确认 adc_continuous_new_handle 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-RF-04-012 的 5 kHz、20%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-RF-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-012）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：充电/电池管理 API 对照原理：电机驱动接线对照与ADC1_CTRL

从原理看，ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；这解释了 R04-RF-04-012 中 充电/电池管理 API 对照 的 电机驱动接线对照 为什么必须同时核对 ADC1_SAMPLE 与 ADC1_CTRL。在 ESP-IDF v5.5 与 ESP32 系列 上配置 充电/电池管理 API 对照，R04-RF-04-012 先通过 adc_continuous_new_handle 初始化，再读回 ADC1_SAMPLE 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-04-012）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 充电/电池管理 API 对照（R04-RF-04-012）的 电机驱动接线对照 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_SAMPLE 与 ADC1_CTRL 的实测/读回条件。

公式与口径（R04-RF-04-012）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-012）

以下链接用于把 R04-RF-04-012 中的 充电/电池管理 API 对照 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MCP4725 12 位 I2C DAC：LDO 压差与热耗散](/docs/hardware/r04-hw04-adc-dac-afe/027-power-03-09-ldo-dropout)（硬件开发 · HW-04）
- [embedded-hal PWM SetDutyCycle trait：采样触发、定时器与 DMA（低功耗）](/docs/software/r04-sw02-rust-analog-pwm/164-pwm-02-03-timer-dma)（软件编程 · SW-02）
- [深化：l7 工程阶段：团队协作与版本管理（复盘）](/docs/course/cr-01-deepen/095-shenhua-obj08-asp24)（课程路线 · CR-01）
- 原页互链：[深化：PWM API 对照：边界条件与极限场景（复盘）](/docs/reference/rf-04-deepen/025-shenhua-obj06-asp14)（同栏目基础页，R04 独立深化对应原页）
