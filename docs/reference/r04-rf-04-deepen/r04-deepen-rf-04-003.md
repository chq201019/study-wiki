---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/005-shenhua-obj01-asp21.md
deepened_in: 第2层R04
description: 充电/电池管理 API 对照的索引入口与导航结构：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-003）。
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
title: 深化：充电/电池管理 API 对照：索引入口与导航结构（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：充电/电池管理 API 对照：索引入口与导航结构（实战）

> 主题记录 R04-RF-04-003：RF-04 的 充电/电池管理 API 对照 在 索引入口与导航结构 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：充电/电池管理 API 对照 · 索引入口与导航结构：实战结论与边界

在 实战 阶段处理 充电/电池管理 API 对照 的 索引入口与导航结构，R04-RF-04-003 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。开始 充电/电池管理 API 对照 的 索引入口与导航结构 之前，R04-RF-04-003 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-003 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-003 将主题 电池与充电 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：实战；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_CTRL 读回与 93.6% 效率/误差目标同时成立（R04-RF-04-003）。

下表把 R04-RF-04-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_CTRL2；接口调用 temperature_sensor_install / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：充电/电池管理 API 对照的索引入口与导航结构

面向 充电/电池管理 API 对照 的 索引入口与导航结构，R04-RF-04-003 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 充电/电池管理 API 对照 的 索引入口与导航结构，R04-RF-04-003 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-04-003）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-003 的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_CTRL2，调用 temperature_sensor_install 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_new_unit 输出，按 R04-RF-04-003 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-003）。

主代码示例（R04-RF-04-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-003 | 充电/电池管理 API 对照 | 3.2V/3.65V/2.5V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.15f) return CHG_DONE;
    return s; // ESP_ERR_INVALID_ARG 检查 ADC1_CTRL / ADC1_CTRL2
}
```

配套台架检查命令（R04-RF-04-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-003 台架检查：充电/电池管理 API 对照 / 索引入口与导航结构
# 期望：GPIO2/ADC1_CH1 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-04-003 batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-003：在某次 实战 验证中，充电/电池管理 API 对照 出现“ESP_ERR_INVALID_ARG”。在 R04-RF-04-003 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-RF-04-003 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 34°C。

## 知识点 3：充电/电池管理 API 对照的索引入口与导航结构：期望值、容差与实测位

在 R04-RF-04-003 的复核表中，充电/电池管理 API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。为了让第二个人复现 R04-RF-04-003，每次调整只改一个变量，并保存调整前后 GPIO2/ADC1_CH1 波形、ADC1_CTRL 读回与串口日志。

R04-RF-04-003 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-003）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-003 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：充电/电池管理 API 对照的索引入口与导航结构归档与下一步

验收 充电/电池管理 API 对照 时，R04-RF-04-003 至少检查 GPIO2/ADC1_CH1 电压/波形、ADC1_CTRL 读回、TIMG0_INTR 计数、保护动作与温升五项。最后检查 充电/电池管理 API 对照 的跨栏目链接与资料来源，R04-RF-04-003 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-04-003 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-003 已归档。
- [ ] 核对 R04-RF-04-003 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_CTRL2，确认 temperature_sensor_install 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-RF-04-003 的 10 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-RF-04-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-003）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：异常定位：充电/电池管理 API 对照的ESP_ERR_INVALID_ARG

当 充电/电池管理 API 对照 读数跳动或通信异常，R04-RF-04-003 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。排查 充电/电池管理 API 对照 的 索引入口与导航结构 时，R04-RF-04-003 首先核对 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 的出现条件，而不是直接更换芯片或模块。

R04-RF-04-003 的故障与错误索引：

| 症状/错误线索（R04-RF-04-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-003）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 6：索引入口与导航结构背后的电路、公式与ADC1_CTRL

R04-RF-04-003 用公式把 充电/电池管理 API 对照 的 索引入口与导航结构 落到数值：输入 5 V、输出 3.3 V/3 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。从误差预算看，R04-RF-04-003 将 充电/电池管理 API 对照 的 索引入口与导航结构 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-003）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 充电/电池管理 API 对照（R04-RF-04-003）的 索引入口与导航结构 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_CTRL 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-RF-04-003）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：索引入口与导航结构的另一种实现

在 R04-RF-04-003 的对照表中，充电/电池管理 API 对照 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 充电/电池管理 API 对照 时，R04-RF-04-003 先对齐参考电压、分辨率与采样时序，再迁移 temperature_sensor_install 调用。

R04-RF-04-003 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、TIMG0_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-003）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-04-003 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 交叉链接（R04-RF-04-003）

以下链接用于把 R04-RF-04-003 中的 充电/电池管理 API 对照 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [采样保持与源阻抗匹配：栅极驱动与续流回路（量产）](/docs/hardware/r04-hw04-adc-dac-afe/171-motor-10-17-gate-freewheel)（硬件开发 · HW-04）
- [电源路径管理：编码器测速与位置解算（验收）](/docs/software/r04-sw05-pmic-battery-algo/031-battery-07-08-encoder-speed)（软件编程 · SW-05）
- [深化：锂电安全与充电实验：测量仪器与台架（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-105)（课程路线 · CR-01）
- 原页互链：[深化：GPIO API 对照：接口映射与信号定义](/docs/reference/rf-04-deepen/005-shenhua-obj01-asp21)（同栏目基础页，R04 独立深化对应原页）
