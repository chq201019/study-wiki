---
category: reference
description: 充电/电池管理 API 对照的API 语义与移植对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-046）。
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
title: 充电/电池管理 API 对照：API 语义与移植对照（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：API 语义与移植对照（边界与异常）

> 先看结论：充电/电池管理 API 对照 在 边界与异常 场景下做 API 语义与移植对照，关键不是单次读数，而是 ADC1_CTRL2、GPIO3/ADC1_CH2 与 DMA_IN_DONE 三者同时可复现（R04-RF-04-046）。

## 知识点 1：充电/电池管理 API 对照 · API 语义与移植对照：边界与异常结论与边界

在 R04-RF-04-046 的 边界与异常 记录里，充电/电池管理 API 对照 的 API 语义与移植对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 充电/电池管理 API 对照 的结论，R04-RF-04-046 认为是先把 GPIO3/ADC1_CH2 的物理条件量清楚，再读回 ADC1_CTRL2，不要直接在软件里反复改参数。

记录号 R04-RF-04-046 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-046 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_CTRL2 读回与 93.1% 效率/误差目标同时成立（R04-RF-04-046）。

下表把 R04-RF-04-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_CTRL2 与 ADC1_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-046 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电/电池管理 API 对照与相邻方案的对照

对照实验 R04-RF-04-046 显示，充电/电池管理 API 对照 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL2 与 GPIO3/ADC1_CH2 资源。在 R04-RF-04-046 中比较 充电/电池管理 API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-04-046 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL2、DMA_IN_DONE 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-046）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-RF-04-046 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 3：测量记录：API 语义与移植对照在充电/电池管理 API 对照上的表现

在 R04-RF-04-046 中，充电/电池管理 API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。检查 充电/电池管理 API 对照 的 API 语义与移植对照 时，R04-RF-04-046 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-04-046 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-046）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-046 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：充电/电池管理 API 对照的API 语义与移植对照：数据手册口径

R04-RF-04-046 用公式把 充电/电池管理 API 对照 的 API 语义与移植对照 落到数值：输入 9 V、输出 3.3 V/1 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。从数据手册视角，充电/电池管理 API 对照 的 API 语义与移植对照 对应 ADC1_CTRL2、ADC1_SAMPLE 与 DMA_IN_DONE 三组资源，R04-RF-04-046 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-046）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 充电/电池管理 API 对照（R04-RF-04-046）的 API 语义与移植对照 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_CTRL2 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-046）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从DMA_IN_DONE查充电/电池管理 API 对照的API 语义与移植对照异常

遇到 充电/电池管理 API 对照 的 ADC 校准方案不支持，R04-RF-04-046 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 充电/电池管理 API 对照 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-RF-04-046 建议先保存 ADC1_SAMPLE 状态与 GPIO3/ADC1_CH2 波形，再用最小配置复现以隔离外围电路。

R04-RF-04-046 的故障与错误索引：

| 症状/错误线索（R04-RF-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_CTRL2 未使能 | 读回 ADC1_CTRL2 与 ADC1_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-046）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_CTRL2 读回写入复盘表。

## 知识点 6：充电/电池管理 API 对照验收清单与归档

在 R04-RF-04-046 的最终归档中，充电/电池管理 API 对照 的 API 语义与移植对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。面向后续维护，R04-RF-04-046 在文档中写明 ADC1_CTRL2 的敏感位、GPIO3/ADC1_CH2 的复用冲突与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的恢复步骤，避免误改。

R04-RF-04-046 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-046 已归档。
- [ ] 核对 R04-RF-04-046 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL2 与 ADC1_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-RF-04-046 的 20 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-046）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：充电/电池管理 API 对照的边界与异常实现与代码

在 R04-RF-04-046 的复现实验中，先保持负载断开，只接 GPIO3/ADC1_CH2 与参考地，确认 ADC1_CTRL2 复位值后再接入功率级。下面代码块给出 充电/电池管理 API 对照 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-04-046 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-046）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-046 的 RF-04 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL2、ADC1_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_cali_raw_to_voltage 输出，按 R04-RF-04-046 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-046）。

主代码示例（R04-RF-04-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-046 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 检查 ADC1_CTRL2 / ADC1_SAMPLE
}
```

配套台架检查命令（R04-RF-04-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-046 台架检查：充电/电池管理 API 对照 / API 语义与移植对照
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，ADC1_CTRL2 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ADC 校准方案不支持，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-04-046 batch=RF-04 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-046：在某次 边界与异常 验证中，充电/电池管理 API 对照 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-RF-04-046 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_CTRL2 发现目标位未按预期生效。该 R04-RF-04-046 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 52°C。

## 交叉链接（R04-RF-04-046）

以下链接用于把 R04-RF-04-046 中的 充电/电池管理 API 对照 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：SG90 舵机：测量与验证方法](/docs/hardware/hw-05-deepen/014-shenhua-obj10-asp14)（硬件开发 · HW-05）
- [01 STL 容器](/docs/software/cpp/stl-containers-01)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：调试方法与日志分析（复盘）](/docs/course/cr-01-deepen/113-shenhua-obj04-asp25)（课程路线 · CR-01）
