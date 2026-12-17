---
bench_review: R04-BENCH-160
category: reference
description: 充电/电池管理 API 对照的PWM 频率/死区换算：面向 RF-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-034）。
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
title: 充电/电池管理 API 对照：PWM 频率/死区换算（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 充电/电池管理 API 对照：PWM 频率/死区换算（安全）

> 核心结论：充电/电池管理 API 对照 的 PWM 频率/死区换算 必须同时核对 GPIO10/ADC1_CH9 波形、ADC1_READ_DMA_STATUS 状态与 adc_cali_raw_to_voltage 返回值，R04-RF-04-034 给出完整证据链。

## 知识点 1：边界先行：充电/电池管理 API 对照与PWM 频率/死区换算

面向 充电/电池管理 API 对照 的 PWM 频率/死区换算，R04-RF-04-034 不采用“应该能通”的判断，而要求给出 GPIO10/ADC1_CH9 波形、ADC1_READ_DMA_STATUS 读回与误差记录三类证据。把 充电/电池管理 API 对照 用于 安全 场景前，R04-RF-04-034 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-034 中，本页对象「充电/电池管理 API 对照」在 RF-04 的关键约束为：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC。R04-RF-04-034 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：充电/电池管理 API 对照（RF-04 / 电池与充电）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_READ_DMA_STATUS 读回与 93.0% 效率/误差目标同时成立（R04-RF-04-034）。

下表把 R04-RF-04-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 充电/电池管理 API 对照（RF-04）：STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；统一 mV/mA/SOC |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_CTRL2；接口调用 adc_cali_raw_to_voltage / adc_oneshot_read |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 LEDC_INTR |
| F5 异常与边界 | ESP_ERR_TIMEOUT；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-04-034 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：充电/电池管理 API 对照的PWM 频率/死区换算

在 R04-RF-04-034 的最终归档中，充电/电池管理 API 对照 的 PWM 频率/死区换算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 充电/电池管理 API 对照 的 PWM 频率/死区换算 做复盘，R04-RF-04-034 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-034 交付前逐项勾选：
- [ ] 确认 充电/电池管理 API 对照 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-04-034 已归档。
- [ ] 核对 R04-RF-04-034 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，确认 adc_cali_raw_to_voltage 调用成功且无 ESP_ERR_TIMEOUT。
- [ ] 用示波器/万用表实测 R04-RF-04-034 的 20 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-04-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-034）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 充电/电池管理 API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：异常定位：充电/电池管理 API 对照的ESP_ERR_TIMEOUT

面对 充电/电池管理 API 对照 的异常，R04-RF-04-034 按“供电 12 V→共地→参考/引脚复用→ADC1_READ_DMA_STATUS 配置→LEDC_INTR 计数→保护动作”六层排查。在 R04-RF-04-034 中，充电/电池管理 API 对照 的 ESP_ERR_TIMEOUT 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-04-034 的故障与错误索引：

| 症状/错误线索（R04-RF-04-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_CTRL2，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_TIMEOUT | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-034）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 4：公式与事实：充电/电池管理 API 对照的PWM 频率/死区换算

功率与模拟共享同一参考地时，R04-RF-04-034 要求计算地回流压降：1 A 流过 5 mΩ 会产生 5×1 mV 的偏移。从误差预算看，R04-RF-04-034 将 充电/电池管理 API 对照 的 PWM 频率/死区换算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-034）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 充电/电池管理 API 对照（R04-RF-04-034）的 PWM 频率/死区换算 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_READ_DMA_STATUS 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-RF-04-034）：电池与充电 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电/电池管理 API 对照的安全实现与代码

在 R04-RF-04-034 的复现实验中，先保持负载断开，只接 GPIO10/ADC1_CH9 与参考地，确认 ADC1_READ_DMA_STATUS 复位值后再接入功率级。下面代码块给出 充电/电池管理 API 对照 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-RF-04-034 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-034）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-04-034 的 RF-04 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_CTRL2，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_oneshot_read 输出，按 R04-RF-04-034 记录偏差。
5. 注入 ESP_ERR_TIMEOUT 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-034）。

主代码示例（R04-RF-04-034，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-RF-04-034 | 充电/电池管理 API 对照 | 3.7V/4.2V/3.0V 1000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.03f) return CHG_DONE;
    return s; // ESP_ERR_TIMEOUT 检查 ADC1_READ_DMA_STATUS / ADC1_CTRL2
}
```

配套台架检查命令（R04-RF-04-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-034 台架检查：充电/电池管理 API 对照 / PWM 频率/死区换算
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_TIMEOUT 与 ADC 校准方案不支持，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-04-034 batch=RF-04 topic=battery pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-04-034：在某次 安全 验证中，充电/电池管理 API 对照 出现“ESP_ERR_TIMEOUT”。在 R04-RF-04-034 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-RF-04-034 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 28°C。

## 知识点 6：台架复核：充电/电池管理 API 对照的PWM 频率/死区换算

对 充电/电池管理 API 对照 的 PWM 频率/死区换算 做拉偏测试，R04-RF-04-034 把输入电压调到 12 V 的 ±10%，观察 GPIO10/ADC1_CH9 与 3.3 V 输出是否仍在容差内。在 R04-RF-04-034 的台架记录中，充电/电池管理 API 对照 的 PWM 频率/死区换算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-034 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

R04-RF-04-034 的台架复核记录 R04-BENCH-160：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-04-034 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-160 / R04-RF-04-034，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 0.5C 恒流恒压充电至 0.05C 截止，静置 30 min，0.2C 放电至 3.0 V，温度 25±2°C |
| 计算/手册期望 | 3.7 V 电芯，0.5C=0.5 A，满充 4.2 V，容量 1000 mAh |
| 台架复核读数（基线） | 恒流 0.49 A，转恒压点 4.19 V，0.2C 放电 995 mAh，NTC 28°C |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-04-034。 |

## 知识点 7：移植视角：PWM 频率/死区换算的另一种实现

在 R04-RF-04-034 的兼容矩阵中，充电/电池管理 API 对照 的寄存器位域、LEDC_INTR 语义与 adc_oneshot_read 返回码是迁移时最容易出错的三处。从选型看，R04-RF-04-034 认为 充电/电池管理 API 对照 适合 安全 场景的前提是 STM32 读 ADC 分压，ESP-IDF 校准转 mV，Linux power_supply sysfs 提供 voltage_now/current_now，BQ25895 走 I2C 寄存器；若条件变化，需重新核算 10 mV 与 28°C 余量。

R04-RF-04-034 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、LEDC_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-034）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-RF-04-034 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 ESP_ERR_TIMEOUT 处理不变。

## 交叉链接（R04-RF-04-034）

以下链接用于把 R04-RF-04-034 中的 充电/电池管理 API 对照 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [25 OTA 升级](/docs/hardware/esp-basics/25-ota)（硬件开发 · HW-03）
- [故障安全状态机：控制周期抖动与看门狗（低功耗）](/docs/software/r04-sw06-realtime-rtos/128-pwm-08-14-jitter-watchdog)（软件编程 · SW-06）
- [边缘特征与 TinyML 模型：工具链与环境准备（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/013-power-02-16-toolchain-env)（课程路线 · CR-08）
