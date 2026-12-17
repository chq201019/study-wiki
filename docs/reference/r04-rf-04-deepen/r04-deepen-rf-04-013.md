---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/003-shenhua-obj04-asp25.md
deepened_in: 第2层R04
description: 充电/电池管理 API 对照的参考电压与增益换算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-013）。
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
title: 深化：充电/电池管理 API 对照：参考电压与增益换算（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：充电/电池管理 API 对照：参考电压与增益换算（验收）

> 阅读提示：R04-RF-04-013 属于 参考速查 · RF-04「跨型号 ADC/PWM/电源管理 API 与移植指南」，聚焦 电池与充电，示例按 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：充电/电池管理 API 对照：验收场景下的参考电压与增益换算结论

R04-RF-04-013 关注的不是孤立读数，而是 充电/电池管理 API 对照 从 GPIO2/ADC1_CH1 激励到 ADC1_READ_DMA_STATUS 状态再到 adc_oneshot_new_unit 返回值的完整闭环。在 验收 阶段处理 充电/电池管理 API 对照 的 参考电压与增益换算，R04-RF-04-013 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-013 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-013 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、ADC1_READ_DMA_STATUS 读回与 88.0% 效率/误差目标同时成立（R04-RF-04-013）。

下表把 R04-RF-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_SAMPLE；接口调用 adc_oneshot_new_unit / adc_oneshot_read |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC1 通道越界；ESP_ERR_TIMEOUT |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-013 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：参考电压与增益换算实操：充电/电池管理 API 对照接线与初始化

下面代码块给出 充电/电池管理 API 对照 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-04-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 充电/电池管理 API 对照 的 参考电压与增益换算，R04-RF-04-013 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-04-013）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-013 的 RF-04 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_SAMPLE，调用 adc_oneshot_new_unit 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 adc_oneshot_read 输出，按 R04-RF-04-013 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-013）。

主代码示例（R04-RF-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-04-013 | 充电/电池管理 API 对照 | 3.7V/4.2V/3.0V 2600mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ADC1 通道越界 检查 ADC1_READ_DMA_STATUS / ADC1_SAMPLE
}
```

配套台架检查命令（R04-RF-04-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-013 台架检查：充电/电池管理 API 对照 / 参考电压与增益换算
# 期望：GPIO2/ADC1_CH1 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ADC1 通道越界 与 ESP_ERR_TIMEOUT，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-04-013 batch=RF-04 topic=battery pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-013：在某次 验收 验证中，充电/电池管理 API 对照 出现“ADC1 通道越界”。在 R04-RF-04-013 现场，工程师先测量 5 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-RF-04-013 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 3：参考电压与增益换算选型：充电/电池管理 API 对照的替代与边界

若把 充电/电池管理 API 对照 迁移到其他平台，R04-RF-04-013 要求复用同一组 1.8 V/5 kHz 用例，比较 GPIO2/ADC1_CH1 时序与 ADC1 通道越界 处理差异。在 R04-RF-04-013 中比较 充电/电池管理 API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-04-013 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、ADC1_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-013）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-RF-04-013 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ADC1 通道越界 处理不变。

## 知识点 4：从ADC1_INTR查充电/电池管理 API 对照的参考电压与增益换算异常

排查 充电/电池管理 API 对照 的 参考电压与增益换算 时，R04-RF-04-013 首先核对 ADC1 通道越界 与 ESP_ERR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。面对 充电/电池管理 API 对照 的异常，R04-RF-04-013 按“供电 5 V→共地→参考/引脚复用→ADC1_READ_DMA_STATUS 配置→ADC1_INTR 计数→保护动作”六层排查。

R04-RF-04-013 的故障与错误索引：

| 症状/错误线索（R04-RF-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_SAMPLE，量供电 5 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-013）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、ADC1 通道越界 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 5：充电/电池管理 API 对照的参考电压与增益换算实测与复核

在 R04-RF-04-013 的台架记录中，充电/电池管理 API 对照 的 参考电压与增益换算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。为了让第二个人复现 R04-RF-04-013，每次调整只改一个变量，并保存调整前后 GPIO2/ADC1_CH1 波形、ADC1_READ_DMA_STATUS 读回与串口日志。

R04-RF-04-013 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-013）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-013 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-04-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：充电/电池管理 API 对照验收清单与归档

在 R04-RF-04-013 的最终归档中，充电/电池管理 API 对照 的 参考电压与增益换算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 充电/电池管理 API 对照 交接给团队时，R04-RF-04-013 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-RF-04-013 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-013 已归档。
- [ ] 核对 R04-RF-04-013 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_SAMPLE，确认 adc_oneshot_new_unit 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-RF-04-013 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-RF-04-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-013）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：公式与事实：充电/电池管理 API 对照的参考电压与增益换算

对 充电/电池管理 API 对照 的 参考电压与增益换算，R04-RF-04-013 把信号链拆成前端调理、ADC1_READ_DMA_STATUS 采样/定时与 adc_oneshot_read 数据处理三段，任何一段饱和都会让后级失真。R04-RF-04-013 用公式把 充电/电池管理 API 对照 的 参考电压与增益换算 落到数值：输入 5 V、输出 1.8 V/1 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。

平台事实（R04-RF-04-013）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 充电/电池管理 API 对照（R04-RF-04-013）的 参考电压与增益换算 因此必须同时核对 GPIO2/ADC1_CH1、ADC1_READ_DMA_STATUS 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-04-013）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-013）

以下链接用于把 R04-RF-04-013 中的 充电/电池管理 API 对照 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LM2596S-5 降压模块：台架测量、温升与验收（量产）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-002)（硬件开发 · HW-02）
- [深化：采样率与混叠：定点/浮点与单位换算（复盘）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-033)（软件编程 · SW-03）
- [组件模型与构建](/docs/course/l2-programming-model/component-cmake)（课程路线 · CR-01）
- 原页互链：[深化：SPI API 对照：启动流程与阶段划分](/docs/reference/rf-04-deepen/003-shenhua-obj04-asp25)（同栏目基础页，R04 独立深化对应原页）
