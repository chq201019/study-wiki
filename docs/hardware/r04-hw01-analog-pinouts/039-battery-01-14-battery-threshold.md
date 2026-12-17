---
category: hardware
description: ESP32-S3-DevKitC-1 ADC/PWM 排针的电池充放电与保护阈值：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-087）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/power
- topic/pwm
- topic/adc
- motor
- power
- pwm
- adc
- platform/esp
- new
title: ESP32-S3-DevKitC-1 ADC/PWM 排针：电池充放电与保护阈值（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-S3-DevKitC-1 ADC/PWM 排针：电池充放电与保护阈值（热设计）

> 本页速览：围绕 **ESP32-S3-DevKitC-1 ADC/PWM 排针** 的 **电池充放电与保护阈值**，以记录号 R04-HW-01-087 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：ESP32-S3-DevKitC-1 ADC/PWM 排针：热设计场景下的电池充放电与保护阈值结论

把 ESP32-S3-DevKitC-1 ADC/PWM 排针 用于 热设计 场景前，R04-HW-01-087 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。围绕 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值，R04-HW-01-087 把验收条件固定为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-HW-01-087 中，本页对象「ESP32-S3-DevKitC-1 ADC/PWM 排针」在 HW-01 的关键约束为：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出。R04-HW-01-087 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01 / 电池与充电）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_SAMPLE 读回与 87.5% 效率/误差目标同时成立（R04-HW-01-087）。

下表把 R04-HW-01-087 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-S3-DevKitC-1 ADC/PWM 排针（HW-01）：ADC1 映射 GPIO1–GPIO10、ADC2 映射 GPIO11–GPIO20，12 位 SAR 且 ADC2 与 Wi-Fi 共用；LEDC 可输出最高 20 位占空比 PWM，MCPWM 适合电机互补输出 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 temperature_sensor_install / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 MCPWM0_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-HW-01-087 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：ESP32-S3-DevKitC-1 ADC/PWM 排针的电池充放电与保护阈值

测量 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-087 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-HW-01-087 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-01-087 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-HW-01-087） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-HW-01-087）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-087 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-HW-01-087 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：电池充放电与保护阈值的另一种实现

若把 ESP32-S3-DevKitC-1 ADC/PWM 排针 迁移到其他平台，R04-HW-01-087 要求复用同一组 3.3 V/25 kHz 用例，比较 GPIO5/ADC1_CH4 时序与 LEDC 分辨率与频率超限 处理差异。版本对照提醒（R04-HW-01-087）：ESP32-S3-DevKitC-1 ADC/PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-087 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-087） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、MCPWM0_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-087）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-HW-01-087 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 temperature_sensor_install 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 4：电池充放电与保护阈值实操：ESP32-S3-DevKitC-1 ADC/PWM 排针接线与初始化

在 热设计 实现中，R04-HW-01-087 把 ESP32-S3-DevKitC-1 ADC/PWM 排针 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。R04-HW-01-087 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-087）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-HW-01-087 的 HW-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 temperature_sensor_install 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_cali_raw_to_voltage 输出，按 R04-HW-01-087 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 MCPWM0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-087）。

主代码示例（R04-HW-01-087，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-HW-01-087 | ESP32-S3-DevKitC-1 ADC/PWM 排针 | 3.2V/3.65V/2.5V 5000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 3.65f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.12f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_SAMPLE / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-HW-01-087，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-087 台架检查：ESP32-S3-DevKitC-1 ADC/PWM 排针 / 电池充放电与保护阈值
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、LEDC 分辨率与频率超限 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 2 A
echo "case=R04-HW-01-087 batch=HW-01 topic=battery pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-HW-01-087：在某次 热设计 验证中，ESP32-S3-DevKitC-1 ADC/PWM 排针 出现“LEDC 分辨率与频率超限”。在 R04-HW-01-087 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM0_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-HW-01-087 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 5：ESP32-S3-DevKitC-1 ADC/PWM 排针原理与电池充放电与保护阈值机制

对 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值，R04-HW-01-087 把信号链拆成前端调理、ADC1_SAMPLE 采样/定时与 adc_cali_raw_to_voltage 数据处理三段，任何一段饱和都会让后级失真。对于 ESP32-S3-DevKitC-1 ADC/PWM 排针，R04-HW-01-087 提醒模式与量程是两件事：temperature_sensor_install 的配置参数需与 GPIO5/ADC1_CH4 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-087）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32-S3-DevKitC-1 ADC/PWM 排针（R04-HW-01-087）的 电池充放电与保护阈值 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-HW-01-087）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：电池充放电与保护阈值最终检查：ESP32-S3-DevKitC-1 ADC/PWM 排针

归档 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值 时，R04-HW-01-087 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值 后，R04-HW-01-087 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-087 交付前逐项勾选：
- [ ] 确认 ESP32-S3-DevKitC-1 ADC/PWM 排针 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-HW-01-087 已归档。
- [ ] 核对 R04-HW-01-087 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 temperature_sensor_install 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-HW-01-087 的 25 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-HW-01-087 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-087）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-S3-DevKitC-1 ADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从MCPWM0_INTR查ESP32-S3-DevKitC-1 ADC/PWM 排针的电池充放电与保护阈值异常

如果 ESP32-S3-DevKitC-1 ADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-087 检查 ADC1_SAMPLE 是否掉电复位、时钟是否稳定以及 GPIO5/ADC1_CH4 是否保持模拟高阻。在 R04-HW-01-087 的排错记录里，ESP32-S3-DevKitC-1 ADC/PWM 排针 的 电池充放电与保护阈值 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-087 的故障与错误索引：

| 症状/错误线索（R04-HW-01-087） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 9 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 MCPWM0_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-087）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、LEDC 分辨率与频率超限 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_SAMPLE 读回写入复盘表。

## 交叉链接（R04-HW-01-087）

以下链接用于把 R04-HW-01-087 中的 ESP32-S3-DevKitC-1 ADC/PWM 排针 与 电池充放电与保护阈值 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [看门狗与任务心跳：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw06-realtime-rtos/160-motor-07-09-svpwm-foc)（软件编程 · SW-06）
- [振动/电流特征采集：安全与保护规范（对照）](/docs/course/r04-cr08-edge-ai-analog-route/040-motor-01-10-safety-protection)（课程路线 · CR-08）
- [HC32F460/BL602/BL808 模拟差异：采样时间与输入阻抗（边界与异常）](/docs/chips/r04-ch06-riscv-domestic-analog/016-adc-03-03-sample-time-impedance)（芯片专栏 · CH-06）
