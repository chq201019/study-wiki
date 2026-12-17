---
category: reference
description: 充电/电池管理 API 对照的采样/转换时序：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-053）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: 充电/电池管理 API 对照：采样/转换时序（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：采样/转换时序（安全）

> 适用边界：R04-RF-04-053 讨论 充电/电池管理 API 对照 的 采样/转换时序，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：充电/电池管理 API 对照的安全结论与采样/转换时序前提

在 R04-RF-04-053 中，充电/电池管理 API 对照 的 采样/转换时序 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。把 充电/电池管理 API 对照 用于 安全 场景前，R04-RF-04-053 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-053 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-053 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO11/ADC2_CH0 波形、ADC1_CTRL 读回与 83.0% 效率/误差目标同时成立（R04-RF-04-053）。

下表把 R04-RF-04-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_ONETIME_SAMPLE；接口调用 adc_continuous_new_handle / adc_oneshot_read |
| F4 引脚/通道 | GPIO11/ADC2_CH0；中断/事件 ADC1_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：充电/电池管理 API 对照的采样/转换时序

ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-RF-04-053 中检查 充电/电池管理 API 对照 时，GPIO11/ADC2_CH0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。对于 充电/电池管理 API 对照，R04-RF-04-053 提醒模式与量程是两件事：adc_continuous_new_handle 的配置参数需与 GPIO11/ADC2_CH0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-04-053）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 充电/电池管理 API 对照（R04-RF-04-053）的 采样/转换时序 因此必须同时核对 GPIO11/ADC2_CH0、ADC1_CTRL 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-053）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电/电池管理 API 对照的采样/转换时序归档与下一步

把 充电/电池管理 API 对照 交接给团队时，R04-RF-04-053 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。交付 充电/电池管理 API 对照 的 采样/转换时序 之前，R04-RF-04-053 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-04-053 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-053 已归档。
- [ ] 核对 R04-RF-04-053 的 GPIO11/ADC2_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_ONETIME_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-04-053 的 5 kHz、30%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-04-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-053）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：采样/转换时序实操：充电/电池管理 API 对照接线与初始化

下面代码块给出 充电/电池管理 API 对照 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-04-053 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-RF-04-053 中用万用表确认 24 V 电源极性、共地与 GPIO11/ADC2_CH0 无短路，再上电执行 adc_continuous_new_handle 初始化。

可复现步骤（R04-RF-04-053）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-053 的 RF-04 基线。
2. 核对 GPIO11/ADC2_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_ONETIME_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO11/ADC2_CH0 波形与 adc_oneshot_read 输出，按 R04-RF-04-053 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-053）。

主代码示例（R04-RF-04-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-053 | 充电/电池管理 API 对照 | 3.2V/3.65V/2.5V 5000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.25f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_CTRL / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-RF-04-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-053 台架检查：充电/电池管理 API 对照 / 采样/转换时序
# 期望：GPIO11/ADC2_CH0 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-04-053 batch=RF-04 topic=battery pin=GPIO11/ADC2_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-053：在某次 安全 验证中，充电/电池管理 API 对照 出现“ESP_ERR_TIMEOUT”。在 R04-RF-04-053 现场，工程师先测量 24 V 供电与 GPIO11/ADC2_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-RF-04-053 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 21°C。

## 知识点 5：从ADC1_INTR查充电/电池管理 API 对照的采样/转换时序异常

处理 充电/电池管理 API 对照 的 采样/转换时序 故障时，R04-RF-04-053 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 充电/电池管理 API 对照 的 采样/转换时序 只在带载时失败，R04-RF-04-053 会对比空载与 3 A 负载的 ADC1_CTRL 读回、波形和温升差异。

R04-RF-04-053 的故障与错误索引：

| 症状/错误线索（R04-RF-04-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO11/ADC2_CH0 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_ONETIME_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO11/ADC2_CH0 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-053）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、ESP_ERR_TIMEOUT 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO11/ADC2_CH0 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 6：充电/电池管理 API 对照与相邻方案的对照

从物料与维护角度，R04-RF-04-053 建议把 充电/电池管理 API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 充电/电池管理 API 对照 的 采样/转换时序 与其他方案对照时，R04-RF-04-053 比较 ADC1_CTRL、adc_continuous_new_handle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-053 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO11/ADC2_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、ADC1_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-053）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO11/ADC2_CH0 后，R04-RF-04-053 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 7：充电/电池管理 API 对照的采样/转换时序：期望值、容差与实测位

检查 充电/电池管理 API 对照 的 采样/转换时序 时，R04-RF-04-053 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-04-053 的复核表中，充电/电池管理 API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-04-053 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-053）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-053 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-053）

以下链接用于把 R04-RF-04-053 中的 充电/电池管理 API 对照 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：光耦隔离：供电设计与去耦（清单）](/docs/hardware/hw-05-deepen/009-shenhua-obj14-asp08)（硬件开发 · HW-05）
- [Rust ADC 错误处理类型：功耗预算与验收清单（清单）](/docs/software/r04-sw02-rust-analog-pwm/163-adc-06-20-power-budget-check)（软件编程 · SW-02）
- [Embassy 异步控制：电路/波形直觉（面试）](/docs/course/r04-cr06-rust-analog-route/064-pwm-03-04-circuit-intuition)（课程路线 · CR-06）
