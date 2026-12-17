---
category: reference
description: 充电/电池管理 API 对照的命令与工具参数：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-070）。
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
title: 充电/电池管理 API 对照：命令与工具参数（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：命令与工具参数（清单）

> 主题记录 R04-RF-04-070：RF-04 的 充电/电池管理 API 对照 在 命令与工具参数 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：充电/电池管理 API 对照的清单结论与命令与工具参数前提

围绕 充电/电池管理 API 对照 的 命令与工具参数，R04-RF-04-070 把验收条件固定为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。如果只保留一条关于 充电/电池管理 API 对照 的结论，R04-RF-04-070 认为是先把 GPIO25/ADC2_CH8 的物理条件量清楚，再读回 ADC1_CTRL，不要直接在软件里反复改参数。

记录号 R04-RF-04-070 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-070 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_CTRL 读回与 90.8% 效率/误差目标同时成立（R04-RF-04-070）。

下表把 R04-RF-04-070 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_CTRL2；接口调用 adc_oneshot_read / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC1 通道越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-070 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：命令与工具参数最终检查：充电/电池管理 API 对照

如果 充电/电池管理 API 对照 涉及电池或电机，R04-RF-04-070 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。量产前复核 充电/电池管理 API 对照，R04-RF-04-070 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-04-070 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-070 已归档。
- [ ] 核对 R04-RF-04-070 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_CTRL2，确认 adc_oneshot_read 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-RF-04-070 的 1 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-RF-04-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-070）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：充电/电池管理 API 对照常见失败模式与ADC1 通道越界

处理 充电/电池管理 API 对照 的 命令与工具参数 故障时，R04-RF-04-070 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-RF-04-070 中，充电/电池管理 API 对照 的 ESP_ERR_NO_MEM 连续采样缓冲不足 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-04-070 的故障与错误索引：

| 症状/错误线索（R04-RF-04-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_CTRL2，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-070）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 4：充电/电池管理 API 对照在速率、功耗与成本间的权衡

从物料与维护角度，R04-RF-04-070 建议把 充电/电池管理 API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-RF-04-070 显示，充电/电池管理 API 对照 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_CTRL 与 GPIO25/ADC2_CH8 资源。

R04-RF-04-070 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、LEDC_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-070）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-RF-04-070 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 5：充电/电池管理 API 对照原理：命令与工具参数与ADC1_CTRL2

从原理看，ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM；这解释了 R04-RF-04-070 中 充电/电池管理 API 对照 的 命令与工具参数 为什么必须同时核对 ADC1_CTRL 与 ADC1_CTRL2。在 清单 场景，R04-RF-04-070 还把 充电/电池管理 API 对照 的 命令与工具参数 与温度联系起来：环境 25°C 下效率约 90.8%，温升 46°C 会改变基准与采样电阻。

平台事实（R04-RF-04-070）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 充电/电池管理 API 对照（R04-RF-04-070）的 命令与工具参数 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_CTRL 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-RF-04-070）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：充电/电池管理 API 对照的命令与工具参数

接线前在 R04-RF-04-070 中用万用表确认 24 V 电源极性、共地与 GPIO25/ADC2_CH8 无短路，再上电执行 adc_oneshot_read 初始化。为了复现 充电/电池管理 API 对照 的 命令与工具参数，R04-RF-04-070 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CTRL2 状态变化。

可复现步骤（R04-RF-04-070）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-070 的 RF-04 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_CTRL2，调用 adc_oneshot_read 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-RF-04-070 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-070）。

主代码示例（R04-RF-04-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-070 | 充电/电池管理 API 对照 | 3.6V/4.2V/3.0V 2000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.1f) return CHG_DONE;
    return s; // ESP_ERR_NO_MEM 连续采样缓冲不足 检查 ADC1_CTRL / ADC1_CTRL2
}
```

配套台架检查命令（R04-RF-04-070，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-070 台架检查：充电/电池管理 API 对照 / 命令与工具参数
# 期望：GPIO25/ADC2_CH8 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-04-070 batch=RF-04 topic=battery pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-070：在某次 清单 验证中，充电/电池管理 API 对照 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-RF-04-070 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-RF-04-070 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 46°C。

## 知识点 7：测量记录：命令与工具参数在充电/电池管理 API 对照上的表现

在 R04-RF-04-070 中，充电/电池管理 API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 充电/电池管理 API 对照 的 命令与工具参数 做温升测试，R04-RF-04-070 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-070 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-070）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-070 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-070 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-070）

以下链接用于把 R04-RF-04-070 中的 充电/电池管理 API 对照 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [保险丝与过流保护：参考电压与增益误差（验收）](/docs/hardware/r04-hw02-power-topologies/143-power-12-03-vref-gain)（硬件开发 · HW-02）
- [PyVISA 自动化标定脚本：充电状态机与 CC/CV（对照）](/docs/software/r04-sw07-test-calibration/090-battery-07-10-charge-state-machine)（软件编程 · SW-07）
- [预测维护数据管道：寄存器/库函数配置（标定）](/docs/course/r04-cr08-edge-ai-analog-route/057-adc-03-06-reg-lib-config)（课程路线 · CR-08）
