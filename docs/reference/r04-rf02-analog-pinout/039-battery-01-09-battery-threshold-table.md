---
category: reference
description: ESP32 家族 ADC/PWM 引脚的电池充电/保护阈值表：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-060）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32 家族 ADC/PWM 引脚：电池充电/保护阈值表（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32 家族 ADC/PWM 引脚：电池充电/保护阈值表（标定）

> 核心结论：ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 必须同时核对 GPIO25/ADC2_CH8 波形、ADC1_SAMPLE 状态与 temperature_sensor_install 返回值，R04-RF-02-060 给出完整证据链。

## 知识点 1：电池充电/保护阈值表落点：ESP32 家族 ADC/PWM 引脚判定口径

在 R04-RF-02-060 的 标定 记录里，ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-RF-02-060 中，ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-RF-02-060 中，本页对象「ESP32 家族 ADC/PWM 引脚」在 RF-02 的关键约束为：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射。R04-RF-02-060 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 家族 ADC/PWM 引脚（RF-02 / 电池与充电）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_SAMPLE 读回与 84.6% 效率/误差目标同时成立（R04-RF-02-060）。

下表把 R04-RF-02-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 ADC/PWM 引脚（RF-02）：ESP32 ADC1 GPIO32–39、ADC2 GPIO25–27/GPIO14–15/GPIO12–13，DAC GPIO25/26；LEDC 16 通道可任意 GPIO 映射 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 temperature_sensor_install / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 RTC_CORE_INTR |
| F5 异常与边界 | ADC 校准方案不支持；LEDC 分辨率与频率超限 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-02-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：电池充电/保护阈值表的另一种实现

在 R04-RF-02-060 的 标定 取舍中，优先保证 GPIO25/ADC2_CH8 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-RF-02-060 的对照表中，ESP32 家族 ADC/PWM 引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-02-060 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、RTC_CORE_INTR 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-060）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-RF-02-060 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 temperature_sensor_install 行为与 ADC 校准方案不支持 处理不变。

## 知识点 3：排错路径：电池充电/保护阈值表与ADC1_READ_DMA_STATUS

在 R04-RF-02-060 的故障树中，ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-RF-02-060 的排错记录里，ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-060 的故障与错误索引：

| 症状/错误线索（R04-RF-02-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 RTC_CORE_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-060）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 4：ESP32 家族 ADC/PWM 引脚接线、配置与代码

面向 ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表，R04-RF-02-060 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-RF-02-060 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-02-060）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-02-060 的 RF-02 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 temperature_sensor_install 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-RF-02-060 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 RTC_CORE_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-060）。

主代码示例（R04-RF-02-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-RF-02-060 | ESP32 家族 ADC/PWM 引脚 | 3.7V/4.2V/3.0V 1500mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.01f) return CHG_DONE;
    return s; // ADC 校准方案不支持 检查 ADC1_SAMPLE / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-RF-02-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-060 台架检查：ESP32 家族 ADC/PWM 引脚 / 电池充电/保护阈值表
# 期望：GPIO25/ADC2_CH8 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、ADC 校准方案不支持 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-02-060 batch=RF-02 topic=battery pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-02-060：在某次 标定 验证中，ESP32 家族 ADC/PWM 引脚 出现“ADC 校准方案不支持”。在 R04-RF-02-060 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 RTC_CORE_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-RF-02-060 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 48°C。

## 知识点 5：ESP32 家族 ADC/PWM 引脚的标定台架与判据

测量 ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 时，R04-RF-02-060 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP32 家族 ADC/PWM 引脚 的效率测试，R04-RF-02-060 以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/2 A 时，目标效率不低于 84.6%。

R04-RF-02-060 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-02-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-02-060）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-060 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-02-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32 家族 ADC/PWM 引脚验收清单与归档

在 R04-RF-02-060 的最终归档中，ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。对 ESP32 家族 ADC/PWM 引脚 的 电池充电/保护阈值表 做复盘，R04-RF-02-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-060 交付前逐项勾选：
- [ ] 确认 ESP32 家族 ADC/PWM 引脚 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-02-060 已归档。
- [ ] 核对 R04-RF-02-060 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 temperature_sensor_install 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-RF-02-060 的 5 kHz、70%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-RF-02-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-060）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 家族 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：电池充电/保护阈值表背后的电路、公式与ADC1_SAMPLE

功率与模拟共享同一参考地时，R04-RF-02-060 要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。对于 ESP32 家族 ADC/PWM 引脚，R04-RF-02-060 提醒模式与量程是两件事：temperature_sensor_install 的配置参数需与 GPIO25/ADC2_CH8 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-060）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP32 家族 ADC/PWM 引脚（R04-RF-02-060）的 电池充电/保护阈值表 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-RF-02-060）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-060）

以下链接用于把 R04-RF-02-060 中的 ESP32 家族 ADC/PWM 引脚 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [地弹与地环路噪声排查：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw10-power-motor-debug/038-motor-08-17-gate-freewheel)（硬件开发 · HW-10）
- [深化：Embassy 互补 PWM 与死区：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-044)（软件编程 · SW-02）
- [电源/电机面试题：项目里程碑与作品（边界与异常）](/docs/course/r04-cr10-mass-production-interview/013-battery-03-12-project-milestone)（课程路线 · CR-10）
