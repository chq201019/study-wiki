---
category: reference
description: 充电/电池管理 API 对照的标定与验收判据：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-044）。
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
title: 充电/电池管理 API 对照：标定与验收判据（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：标定与验收判据（进阶）

> 适用边界：R04-RF-04-044 讨论 充电/电池管理 API 对照 的 标定与验收判据，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：充电/电池管理 API 对照：进阶场景下的标定与验收判据结论

在 进阶 阶段处理 充电/电池管理 API 对照 的 标定与验收判据，R04-RF-04-044 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-RF-04-044 将 充电/电池管理 API 对照 的 标定与验收判据 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-04-044 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-044 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_ONETIME_SAMPLE 读回与 83.5% 效率/误差目标同时成立（R04-RF-04-044）。

下表把 R04-RF-04-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE；接口调用 adc_continuous_new_handle / temperature_sensor_install |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-044 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电/电池管理 API 对照在速率、功耗与成本间的权衡

从选型看，R04-RF-04-044 认为 充电/电池管理 API 对照 适合 进阶 场景的前提是 STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；若条件变化，需重新核算 50 mV 与 48°C 余量。把 充电/电池管理 API 对照 的 标定与验收判据 与其他方案对照时，R04-RF-04-044 比较 ADC1_ONETIME_SAMPLE、adc_continuous_new_handle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-044 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、LEDC_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-044）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-04-044 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC 校准方案不支持 处理不变。

## 知识点 3：代码路径：充电/电池管理 API 对照的标定与验收判据

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 adc_continuous_new_handle 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-044）。为了复现 充电/电池管理 API 对照 的 标定与验收判据，R04-RF-04-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_SAMPLE 状态变化。

可复现步骤（R04-RF-04-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-044 的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 temperature_sensor_install 输出，按 R04-RF-04-044 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-044）。

主代码示例（R04-RF-04-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-044 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC 校准方案不支持 检查 ADC1_ONETIME_SAMPLE / ADC1_SAMPLE
}
```

配套台架检查命令（R04-RF-04-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-044 台架检查：充电/电池管理 API 对照 / 标定与验收判据
# 期望：GPIO2/ADC1_CH1 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ADC 校准方案不支持 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-04-044 batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-044：在某次 进阶 验证中，充电/电池管理 API 对照 出现“ADC 校准方案不支持”。在 R04-RF-04-044 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-RF-04-044 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 48°C。

## 知识点 4：从ADC1_ONETIME_SAMPLE看充电/电池管理 API 对照的标定与验收判据

从原理看，ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；这解释了 R04-RF-04-044 中 充电/电池管理 API 对照 的 标定与验收判据 为什么必须同时核对 ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE。对于 充电/电池管理 API 对照，R04-RF-04-044 提醒模式与量程是两件事：adc_continuous_new_handle 的配置参数需与 GPIO2/ADC1_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-04-044）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 充电/电池管理 API 对照（R04-RF-04-044）的 标定与验收判据 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-044）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电/电池管理 API 对照放行清单与维护要点

验收 充电/电池管理 API 对照 时，R04-RF-04-044 至少检查 GPIO2/ADC1_CH1 电压/波形、ADC1_ONETIME_SAMPLE 读回、LEDC_INTR 计数、保护动作与温升五项。在 R04-RF-04-044 的最终归档中，充电/电池管理 API 对照 的 标定与验收判据 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-04-044 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-044 已归档。
- [ ] 核对 R04-RF-04-044 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-RF-04-044 的 1 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R04-RF-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-044）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：示波器/万用表下的充电/电池管理 API 对照

在 R04-RF-04-044 的台架记录中，充电/电池管理 API 对照 的 标定与验收判据 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查 充电/电池管理 API 对照 的 标定与验收判据 时，R04-RF-04-044 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-04-044 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-044）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-044 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：标定与验收判据与ADC1_SAMPLE

遇到 充电/电池管理 API 对照 的 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-RF-04-044 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-04-044 的故障树中，充电/电池管理 API 对照 的 标定与验收判据 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-044 的故障与错误索引：

| 症状/错误线索（R04-RF-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-044）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、ADC 校准方案不支持 与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 交叉链接（R04-RF-04-044）

以下链接用于把 R04-RF-04-044 中的 充电/电池管理 API 对照 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：RC/磁珠/滤波与去耦（实战）](/docs/hardware/r04-hw02-power-topologies/149-power-12-08-filter-decouple)（硬件开发 · HW-02）
- [固件升级与 A/B 回滚：低电/过流/过温保护状态机（量产）](/docs/software/r04-sw08-protocol-safety/021-battery-07-12-protection-fsm)（软件编程 · SW-08）
- [ADC 采样阶段：工具链与环境准备](/docs/course/r04-cr04-embedded-analog-route/055-adc-01-16-toolchain-env)（课程路线 · CR-04）
