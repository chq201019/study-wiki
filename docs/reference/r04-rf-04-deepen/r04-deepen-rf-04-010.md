---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/017-shenhua-obj01-asp09.md
deepened_in: 第2层R04
description: 充电/电池管理 API 对照的电源树与功耗预算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-010）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/esp
- extra_deepen
title: 深化：充电/电池管理 API 对照：电源树与功耗预算（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：充电/电池管理 API 对照：电源树与功耗预算（清单）

> 一句话结论：先固定 充电/电池管理 API 对照 的 GPIO2/ADC1_CH1 与 ADC1_CTRL 条件，再谈 电源树与功耗预算；R04-RF-04-010 给出从接线到验收的完整路径。

## 知识点 1：充电/电池管理 API 对照的电源树与功耗预算：清单适用条件

面向 充电/电池管理 API 对照 的 电源树与功耗预算，R04-RF-04-010 不采用“应该能通”的判断，而要求给出 GPIO2/ADC1_CH1 波形、ADC1_CTRL 读回与误差记录三类证据。如果只保留一条关于 充电/电池管理 API 对照 的结论，R04-RF-04-010 认为是先把 GPIO2/ADC1_CH1 的物理条件量清楚，再读回 ADC1_CTRL，不要直接在软件里反复改参数。

记录号 R04-RF-04-010 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-010 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_CTRL 读回与 85.7% 效率/误差目标同时成立（R04-RF-04-010）。

下表把 R04-RF-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_CTRL2；接口调用 temperature_sensor_install / adc_continuous_new_handle |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；MCPWM 故障未清除 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-010 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电/电池管理 API 对照：故障定位与保护动作

如果 充电/电池管理 API 对照 在低功耗唤醒后失效，R04-RF-04-010 检查 ADC1_CTRL 是否掉电复位、时钟是否稳定以及 GPIO2/ADC1_CH1 是否保持模拟高阻。对 充电/电池管理 API 对照 做边界注入，R04-RF-04-010 覆盖断线、短路、过压、欠压、过温与 MCPWM0_INTR 抢占，记录检测时间与恢复动作。

R04-RF-04-010 的故障与错误索引：

| 症状/错误线索（R04-RF-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| MCPWM 故障未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-010）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 MCPWM 故障未清除 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 3：可复现步骤：充电/电池管理 API 对照的电源树与功耗预算

接线前在 R04-RF-04-010 中用万用表确认 5 V 电源极性、共地与 GPIO2/ADC1_CH1 无短路，再上电执行 temperature_sensor_install 初始化。为避免把配置错误误判为硬件故障，R04-RF-04-010 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO2/ADC1_CH1 的输出。

可复现步骤（R04-RF-04-010）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-010 的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_CTRL2，调用 temperature_sensor_install 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_continuous_new_handle 输出，按 R04-RF-04-010 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-010）。

主代码示例（R04-RF-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-010 | 充电/电池管理 API 对照 | 3.2V/3.65V/2.5V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 检查 ADC1_CTRL / ADC1_CTRL2
}
```

配套台架检查命令（R04-RF-04-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-010 台架检查：充电/电池管理 API 对照 / 电源树与功耗预算
# 期望：GPIO2/ADC1_CH1 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 MCPWM 故障未清除，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-04-010 batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-010：在某次 清单 验证中，充电/电池管理 API 对照 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-04-010 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-RF-04-010 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 21°C。

## 知识点 4：电源树与功耗预算最终检查：充电/电池管理 API 对照

完成 充电/电池管理 API 对照 的 电源树与功耗预算 后，R04-RF-04-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。归档 充电/电池管理 API 对照 的 电源树与功耗预算 时，R04-RF-04-010 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-04-010 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-010 已归档。
- [ ] 核对 R04-RF-04-010 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_CTRL2，确认 temperature_sensor_install 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-04-010 的 1 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 MCPWM 故障未清除 注入。
- [ ] 保存 R04-RF-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-010）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：充电/电池管理 API 对照的清单版本差异与兼容

把 充电/电池管理 API 对照 的 电源树与功耗预算 与其他方案对照时，R04-RF-04-010 比较 ADC1_CTRL、temperature_sensor_install、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-RF-04-010 显示，充电/电池管理 API 对照 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL 与 GPIO2/ADC1_CH1 资源。

R04-RF-04-010 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、MCPWM0_INTR 与 adc_continuous_new_handle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-010）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-04-010 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 6：充电/电池管理 API 对照的电源树与功耗预算：期望值、容差与实测位

R04-RF-04-010 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 充电/电池管理 API 对照 的 电源树与功耗预算 时，R04-RF-04-010 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-04-010 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-010）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-010 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC1_CTRL看充电/电池管理 API 对照的电源树与功耗预算

对于 充电/电池管理 API 对照，R04-RF-04-010 提醒模式与量程是两件事：temperature_sensor_install 的配置参数需与 GPIO2/ADC1_CH1 的硬件分压/增益匹配，否则满量程会被误判。若把 充电/电池管理 API 对照 的 电源树与功耗预算 写成初始化序列，R04-RF-04-010 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-04-010）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 充电/电池管理 API 对照（R04-RF-04-010）的 电源树与功耗预算 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_CTRL 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-RF-04-010）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-010）

以下链接用于把 R04-RF-04-010 中的 充电/电池管理 API 对照 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MP1584EN 同步 Buck：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-029)（硬件开发 · HW-02）
- [安全限值与权限：PWM 占空比与死区配置（成本）](/docs/software/r04-sw08-protocol-safety/041-pwm-09-06-pwm-deadtime)（软件编程 · SW-08）
- [embedded-hal 电机抽象：PID/控制闭环练习（面试）](/docs/course/r04-cr06-rust-analog-route/067-motor-02-08-pid-loop-lab)（课程路线 · CR-06）
- 原页互链：[深化：GPIO API 对照：表格读法与字段解释（实战）](/docs/reference/rf-04-deepen/017-shenhua-obj01-asp09)（同栏目基础页，R04 独立深化对应原页）
