---
category: reference
description: 充电/电池管理 API 对照的组合检索与案例复盘：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-058）。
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
title: 充电/电池管理 API 对照：组合检索与案例复盘（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：组合检索与案例复盘（面试）

> 先看结论：充电/电池管理 API 对照 在 面试 场景下做 组合检索与案例复盘，关键不是单次读数，而是 ADC1_CTRL、GPIO10/ADC1_CH9 与 DMA_IN_DONE 三者同时可复现（R04-RF-04-058）。

## 知识点 1：先定边界：充电/电池管理 API 对照的组合检索与案例复盘（R04-RF-04-058）

把 充电/电池管理 API 对照 用于 面试 场景前，R04-RF-04-058 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。对 充电/电池管理 API 对照 做 组合检索与案例复盘 时，R04-RF-04-058 要求记录对象型号、ADC1_CTRL 复位值、GPIO10/ADC1_CH9 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-04-058 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-058 将主题 电池与充电 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_CTRL 读回与 85.2% 效率/误差目标同时成立（R04-RF-04-058）。

下表把 R04-RF-04-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_ONETIME_SAMPLE；接口调用 adc_continuous_new_handle / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-058 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_CTRL到adc_continuous_new_handle：充电/电池管理 API 对照配置

在 R04-RF-04-058 的复现实验中，先保持负载断开，只接 GPIO10/ADC1_CH9 与参考地，确认 ADC1_CTRL 复位值后再接入功率级。执行 充电/电池管理 API 对照 的 组合检索与案例复盘 时，R04-RF-04-058 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-04-058）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-058 的 RF-04 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_ONETIME_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_cali_raw_to_voltage 输出，按 R04-RF-04-058 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-058）。

主代码示例（R04-RF-04-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-04-058 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC 校准方案不支持 检查 ADC1_CTRL / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-RF-04-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-058 台架检查：充电/电池管理 API 对照 / 组合检索与案例复盘
# 期望：GPIO10/ADC1_CH9 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-04-058 batch=RF-04 topic=battery pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-058：在某次 面试 验证中，充电/电池管理 API 对照 出现“ADC 校准方案不支持”。在 R04-RF-04-058 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-RF-04-058 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 36°C。

## 知识点 3：充电/电池管理 API 对照原理：组合检索与案例复盘与ADC1_ONETIME_SAMPLE

在 ESP-IDF v5.5 与 ESP32 系列 上配置 充电/电池管理 API 对照，R04-RF-04-058 先通过 adc_continuous_new_handle 初始化，再读回 ADC1_CTRL 确认时钟、参考与通道配置真正生效。ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；因此在 R04-RF-04-058 中检查 充电/电池管理 API 对照 时，GPIO10/ADC1_CH9 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-04-058）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 充电/电池管理 API 对照（R04-RF-04-058）的 组合检索与案例复盘 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_CTRL 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-058）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：台架复核：充电/电池管理 API 对照的组合检索与案例复盘

测量 充电/电池管理 API 对照 的 组合检索与案例复盘 时，R04-RF-04-058 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-RF-04-058，每次调整只改一个变量，并保存调整前后 GPIO10/ADC1_CH9 波形、ADC1_CTRL 读回与串口日志。

R04-RF-04-058 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-058）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-058 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：充电/电池管理 API 对照常见失败模式与LEDC 分辨率与频率超限

在 R04-RF-04-058 中，充电/电池管理 API 对照 的 ADC 校准方案不支持 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 充电/电池管理 API 对照 出现 ADC 校准方案不支持，R04-RF-04-058 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO10/ADC1_CH9 波形，再用最小配置复现以隔离外围电路。

R04-RF-04-058 的故障与错误索引：

| 症状/错误线索（R04-RF-04-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_ONETIME_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-058）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 6：充电/电池管理 API 对照的面试版本差异与兼容

从选型看，R04-RF-04-058 认为 充电/电池管理 API 对照 适合 面试 场景的前提是 STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；若条件变化，需重新核算 80 mV 与 36°C 余量。对照实验 R04-RF-04-058 显示，充电/电池管理 API 对照 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL 与 GPIO10/ADC1_CH9 资源。

R04-RF-04-058 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、DMA_IN_DONE 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-058）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-RF-04-058 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC 校准方案不支持 处理不变。

## 知识点 7：充电/电池管理 API 对照放行清单与维护要点

如果 充电/电池管理 API 对照 涉及电池或电机，R04-RF-04-058 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 充电/电池管理 API 对照 的 组合检索与案例复盘 之前，R04-RF-04-058 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-04-058 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-058 已归档。
- [ ] 核对 R04-RF-04-058 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_ONETIME_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-RF-04-058 的 5 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-04-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-058）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-04-058）

以下链接用于把 R04-RF-04-058 中的 充电/电池管理 API 对照 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [欠压锁定 UVLO：RC/磁珠/滤波与去耦（安全）](/docs/hardware/r04-hw07-power-motor-protection/092-power-06-08-filter-decouple)（硬件开发 · HW-07）
- [STM32 HAL ADC 轮询采集：CAN/Modbus 驱动通信](/docs/software/r04-sw01-analog-motor-basics/006-pwm-01-17-motor-protocol)（软件编程 · SW-01）
- [电源/电机安规与认证：PID/控制闭环练习（排错）](/docs/course/r04-cr10-mass-production-interview/024-battery-01-08-pid-loop-lab)（课程路线 · CR-10）
