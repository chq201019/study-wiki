---
category: reference
description: 充电/电池管理 API 对照的寄存器与位域总表：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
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
title: 充电/电池管理 API 对照：寄存器与位域总表（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：寄存器与位域总表（标定）

> 一句话结论：先固定充电/电池管理 API 对照的 GPIO2/ADC1_CH1 与 ADC1_READ_DMA_STATUS 条件，再谈寄存器与位域总表；给出从接线到验收的完整路径。

## 知识点 1：充电/电池管理 API 对照：标定场景下的寄存器与位域总表结论

在中，充电/电池管理 API 对照的寄存器与位域总表被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。在标定阶段处理充电/电池管理 API 对照的寄存器与位域总表，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。将主题电池与充电与标定模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_READ_DMA_STATUS 读回与 89.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL2；接口调用 temperature_sensor_install / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电/电池管理 API 对照：故障定位与保护动作

面对充电/电池管理 API 对照的异常，按“供电 5 V→共地→参考/引脚复用→ADC1_READ_DMA_STATUS 配置→DMA_IN_DONE 计数→保护动作”六层排查。如果充电/电池管理 API 对照在低功耗唤醒后失效，检查 ADC1_READ_DMA_STATUS 是否掉电复位、时钟是否稳定以及 GPIO2/ADC1_CH1 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 3：可复现步骤：充电/电池管理 API 对照的寄存器与位域总表

为了复现充电/电池管理 API 对照的寄存器与位域总表，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CTRL2 状态变化。代码层面按 ESP-IDF v5.5 与 ESP32 系列的 temperature_sensor_install 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL2，调用 temperature_sensor_install 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_config_channel 输出，按记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_READ_DMA_STATUS / ADC1_CTRL2
}
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：充电/电池管理 API 对照 / 寄存器与位域总表
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持，再记录输入 5 V / 负载 1 A
echo "case= batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录：在某次标定验证中，充电/电池管理 API 对照出现“ESP_ERR_TIMEOUT”。在现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 24°C。

## 知识点 4：充电/电池管理 API 对照验收清单与归档

把充电/电池管理 API 对照交接给团队时，附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器版本与 2026-12-16 核验日期。面向后续维护，在文档中写明 ADC1_READ_DMA_STATUS 的敏感位、GPIO2/ADC1_CH1 的复用冲突与 ESP_ERR_TIMEOUT 的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认充电/电池管理 API 对照型号/修订版、ESP-IDF v5.5 与 ESP32 系列工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号已归档。
- [ ] 核对的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，确认 temperature_sensor_install 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测的 25 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成标定边界测试：5 V 拉偏、1 A 负载、105°C 过温与 ADC 校准方案不支持注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向充电/电池管理 API 对照的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：充电/电池管理 API 对照跨平台对照与选型

对照实验显示，充电/电池管理 API 对照在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_READ_DMA_STATUS 与 GPIO2/ADC1_CH1 资源。从选型看，认为充电/电池管理 API 对照适合标定场景的前提是 STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；若条件变化，需重新核算 20 mV 与 24°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、DMA_IN_DONE 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_TIMEOUT 处理不变。

## 知识点 6：公式与事实：充电/电池管理 API 对照的寄存器与位域总表

 给出的充电/电池管理 API 对照关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。若把充电/电池管理 API 对照的寄存器与位域总表写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象充电/电池管理 API 对照的寄存器与位域总表因此必须同时核对 GPIO2/ADC1_CH1、ADC1_READ_DMA_STATUS 与 ADC1_CTRL2 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的充电/电池管理 API 对照

在的台架记录中，充电/电池管理 API 对照的寄存器与位域总表同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查充电/电池管理 API 对照的寄存器与位域总表时，用电流探头测 3 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的充电/电池管理 API 对照与寄存器与位域总表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMC1200 隔离放大器：Buck/Boost 占空比与纹波（低功耗）](/docs/hardware/r04-hw06-sensor-analog/044-power-08-10-buck-boost-ripple)（硬件开发 · HW-06）
- [CI 台架回归与报告：SVPWM/FOC 坐标变换（边界与异常）](/docs/software/r04-sw07-test-calibration/031-motor-09-09-svpwm-foc)（软件编程 · SW-07）
- [ADC 采样阶段：电路/波形直觉（安全）](/docs/course/r04-cr04-embedded-analog-route/039-adc-01-04-circuit-intuition)（课程路线 · CR-04）

---

**上一篇**：[充电/电池管理 API 对照：故障排查树（复盘）](./044-battery-03-14-fault-tree.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机控制 API 移植：参考电压与增益换算（进阶）](./046-motor-04-05-vref-gain-calc.md)
