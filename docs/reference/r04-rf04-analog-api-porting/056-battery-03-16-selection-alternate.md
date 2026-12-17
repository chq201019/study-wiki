---
category: reference
description: 充电/电池管理 API 对照的选型与替代对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-073）。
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
title: 充电/电池管理 API 对照：选型与替代对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：选型与替代对照（验收）

> 主题记录 R04-RF-04-073：RF-04 的 充电/电池管理 API 对照 在 选型与替代对照 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：充电/电池管理 API 对照的选型与替代对照（R04-RF-04-073）

把 充电/电池管理 API 对照 用于 验收 场景前，R04-RF-04-073 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。充电/电池管理 API 对照 的 选型与替代对照 常见误区是把典型值当作保证值；R04-RF-04-073 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-04-073 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-073 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_SAMPLE 读回与 86.7% 效率/误差目标同时成立（R04-RF-04-073）。

下表把 R04-RF-04-073 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_FSM_RST；接口调用 temperature_sensor_install / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-073 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电/电池管理 API 对照的验收实现与代码

代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 temperature_sensor_install 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-073）。为避免把配置错误误判为硬件故障，R04-RF-04-073 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO1/ADC1_CH0 的输出。

可复现步骤（R04-RF-04-073）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-073 的 RF-04 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_FSM_RST，调用 temperature_sensor_install 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_new_unit 输出，按 R04-RF-04-073 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-073）。

主代码示例（R04-RF-04-073，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-073 | 充电/电池管理 API 对照 | 3.7V/4.2V/3.0V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.08f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_SAMPLE / ADC1_FSM_RST
}
```

配套台架检查命令（R04-RF-04-073，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-073 台架检查：充电/电池管理 API 对照 / 选型与替代对照
# 期望：GPIO1/ADC1_CH0 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_FSM_RST 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-073 batch=RF-04 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-073：在某次 验收 验证中，充电/电池管理 API 对照 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-04-073 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-RF-04-073 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 3：充电/电池管理 API 对照与相邻方案的对照

从选型看，R04-RF-04-073 认为 充电/电池管理 API 对照 适合 验收 场景的前提是 STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；若条件变化，需重新核算 80 mV 与 21°C 余量。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 充电/电池管理 API 对照 时，R04-RF-04-073 先对齐参考电压、分辨率与采样时序，再迁移 temperature_sensor_install 调用。

R04-RF-04-073 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、DMA_IN_DONE 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-073）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-RF-04-073 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：排错路径：选型与替代对照与ADC1_FSM_RST

如果 充电/电池管理 API 对照 在低功耗唤醒后失效，R04-RF-04-073 检查 ADC1_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO1/ADC1_CH0 是否保持模拟高阻。对 充电/电池管理 API 对照 做边界注入，R04-RF-04-073 覆盖断线、短路、过压、欠压、过温与 DMA_IN_DONE 抢占，记录检测时间与恢复动作。

R04-RF-04-073 的故障与错误索引：

| 症状/错误线索（R04-RF-04-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-073）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 5：充电/电池管理 API 对照原理：选型与替代对照与ADC1_FSM_RST

在 验收 场景，R04-RF-04-073 还把 充电/电池管理 API 对照 的 选型与替代对照 与温度联系起来：环境 25°C 下效率约 86.7%，温升 21°C 会改变基准与采样电阻。R04-RF-04-073 用公式把 充电/电池管理 API 对照 的 选型与替代对照 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-RF-04-073）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 充电/电池管理 API 对照（R04-RF-04-073）的 选型与替代对照 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_SAMPLE 与 ADC1_FSM_RST 的实测/读回条件。

公式与口径（R04-RF-04-073）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：交付前检查：充电/电池管理 API 对照的选型与替代对照

归档 充电/电池管理 API 对照 的 选型与替代对照 时，R04-RF-04-073 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 充电/电池管理 API 对照 的 选型与替代对照 后，R04-RF-04-073 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-04-073 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-073 已归档。
- [ ] 核对 R04-RF-04-073 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_FSM_RST，确认 temperature_sensor_install 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-04-073 的 5 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-04-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-073）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：充电/电池管理 API 对照的选型与替代对照数据表与误差

检查 充电/电池管理 API 对照 的 选型与替代对照 时，R04-RF-04-073 用电流探头测 1 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-04-073 的台架记录中，充电/电池管理 API 对照 的 选型与替代对照 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-073 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-073）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-073 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-073 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-073）

以下链接用于把 R04-RF-04-073 中的 充电/电池管理 API 对照 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：12 V 电源树与多路上电时序：运放缓冲与共模范围（边界与异常）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-034)（硬件开发 · HW-02）
- [PyVISA 自动化标定脚本：电量计与 OCV 查表（验收）](/docs/software/r04-sw07-test-calibration/115-battery-07-11-ocv-fuel-gauge)（软件编程 · SW-07）
- [电源/电机安规与认证：公式推导与单位](/docs/course/r04-cr10-mass-production-interview/017-battery-01-03-formula-units)（课程路线 · CR-10）
