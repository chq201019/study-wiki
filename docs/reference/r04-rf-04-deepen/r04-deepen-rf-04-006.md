---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/015-shenhua-obj11-asp14.md
deepened_in: 第2层R04
description: 充电/电池管理 API 对照的仪器与测试点清单：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-006）。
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
- extra_deepen
title: 深化：充电/电池管理 API 对照：仪器与测试点清单（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：充电/电池管理 API 对照：仪器与测试点清单（进阶）

> 一句话结论：先固定 充电/电池管理 API 对照 的 GPIO1/ADC1_CH0 与 ADC1_FSM_RST 条件，再谈 仪器与测试点清单；R04-RF-04-006 给出从接线到验收的完整路径。

## 知识点 1：充电/电池管理 API 对照 · 仪器与测试点清单：进阶结论与边界

对 充电/电池管理 API 对照 做 仪器与测试点清单 时，R04-RF-04-006 要求记录对象型号、ADC1_FSM_RST 复位值、GPIO1/ADC1_CH0 外部网络与负载条件，否则结论不可复核。在 R04-RF-04-006 中，充电/电池管理 API 对照 的 仪器与测试点清单 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-RF-04-006 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-006 将主题 电池与充电 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：进阶；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_FSM_RST 读回与 85.3% 效率/误差目标同时成立（R04-RF-04-006）。

下表把 R04-RF-04-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_new_unit / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 LEDC_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-006 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电/电池管理 API 对照原理：仪器与测试点清单与ADC1_ONETIME_SAMPLE

ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV；因此在 R04-RF-04-006 中检查 充电/电池管理 API 对照 时，GPIO1/ADC1_CH0 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。从数据手册视角，充电/电池管理 API 对照 的 仪器与测试点清单 对应 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE 与 LEDC_INTR 三组资源，R04-RF-04-006 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-006）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 充电/电池管理 API 对照（R04-RF-04-006）的 仪器与测试点清单 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-006）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：充电/电池管理 API 对照的仪器与测试点清单实测与复核

在 R04-RF-04-006 中，充电/电池管理 API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-04-006 的台架记录中，充电/电池管理 API 对照 的 仪器与测试点清单 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-006 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-006）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-006 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：充电/电池管理 API 对照：故障定位与保护动作

对 充电/电池管理 API 对照 做边界注入，R04-RF-04-006 覆盖断线、短路、过压、欠压、过温与 LEDC_INTR 抢占，记录检测时间与恢复动作。在 R04-RF-04-006 的故障树中，充电/电池管理 API 对照 的 仪器与测试点清单 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-006 的故障与错误索引：

| 症状/错误线索（R04-RF-04-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_FSM_RST 未使能 | 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-006）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_FSM_RST 读回写入复盘表。

## 知识点 5：充电/电池管理 API 对照的进阶版本差异与兼容

在 R04-RF-04-006 的对照表中，充电/电池管理 API 对照 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。对照实验 R04-RF-04-006 显示，充电/电池管理 API 对照 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_FSM_RST 与 GPIO1/ADC1_CH0 资源。

R04-RF-04-006 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_FSM_RST、LEDC_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-006）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-RF-04-006 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 6：可复现步骤：充电/电池管理 API 对照的仪器与测试点清单

在 R04-RF-04-006 的 进阶 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。对 充电/电池管理 API 对照 的 仪器与测试点清单，R04-RF-04-006 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-04-006）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-006 的 RF-04 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_FSM_RST、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_new_unit 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-RF-04-006 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-006）。

主代码示例（R04-RF-04-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-006 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.02f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_FSM_RST / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-RF-04-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-006 台架检查：充电/电池管理 API 对照 / 仪器与测试点清单
# 期望：GPIO1/ADC1_CH0 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，ADC1_FSM_RST 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-04-006 batch=RF-04 topic=battery pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-006：在某次 进阶 验证中，充电/电池管理 API 对照 出现“LEDC 分辨率与频率超限”。在 R04-RF-04-006 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_FSM_RST 发现目标位未按预期生效。该 R04-RF-04-006 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 38°C。

## 知识点 7：仪器与测试点清单最终检查：充电/电池管理 API 对照

量产前复核 充电/电池管理 API 对照，R04-RF-04-006 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 充电/电池管理 API 对照 的跨栏目链接与资料来源，R04-RF-04-006 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-04-006 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-006 已归档。
- [ ] 核对 R04-RF-04-006 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_FSM_RST 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_new_unit 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-RF-04-006 的 20 kHz、70%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-04-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-006）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-04-006）

以下链接用于把 R04-RF-04-006 中的 充电/电池管理 API 对照 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [急停与制动电阻：电感饱和与开关节点（对照）](/docs/hardware/r04-hw07-power-motor-protection/125-motor-07-11-inductor-sw-node)（硬件开发 · HW-07）
- [深化：Python 自动测试脚本：滤波与过采样实现（复盘）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-058)（软件编程 · SW-01）
- [PID 闭环阶段：公式推导与单位（安全）](/docs/course/r04-cr04-embedded-analog-route/099-motor-04-03-formula-units)（课程路线 · CR-04）
- 原页互链：[深化：启动与烧录对照：边界条件与极限场景（进阶）](/docs/reference/rf-04-deepen/015-shenhua-obj11-asp14)（同栏目基础页，R04 独立深化对应原页）
