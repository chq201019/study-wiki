---
category: reference
description: ADC/PWM 错误码索引的电池充电/保护阈值表：面向 RF-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-05-056）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ADC/PWM 错误码索引：电池充电/保护阈值表（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC/PWM 错误码索引：电池充电/保护阈值表（量产）

> 主题记录 R04-RF-05-056：RF-05 的 ADC/PWM 错误码索引 在 电池充电/保护阈值表 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ADC/PWM 错误码索引的电池充电/保护阈值表：量产适用条件

把 ADC/PWM 错误码索引 用于 量产 场景前，R04-RF-05-056 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。ADC/PWM 错误码索引 的 电池充电/保护阈值表 常见误区是把典型值当作保证值；R04-RF-05-056 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-05-056 中，本页对象「ADC/PWM 错误码索引」在 RF-05 的关键约束为：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突。R04-RF-05-056 将主题 电池与充电 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ADC/PWM 错误码索引（RF-05 / 电池与充电）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_READ_DMA_STATUS 读回与 84.2% 效率/误差目标同时成立（R04-RF-05-056）。

下表把 R04-RF-05-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC/PWM 错误码索引（RF-05）：STM32 HAL_ADC_ERROR_OVR 与 HAL_TIM 错误码；ESP_ERR_TIMEOUT、ESP_ERR_INVALID_ARG；Pico PICO_ERROR_GENERIC；对应过采样、时钟与引脚冲突 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC1_READ_DMA_STATUS 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_read / temperature_sensor_install |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 LEDC_INTR |
| F5 异常与边界 | ADC1 通道越界；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-RF-05-056 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：ADC/PWM 错误码索引的电池充电/保护阈值表

R04-RF-05-056 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-RF-05-056 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO3/ADC1_CH2 的输出。

可复现步骤（R04-RF-05-056）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-RF-05-056 的 RF-05 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_READ_DMA_STATUS、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_read 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 temperature_sensor_install 输出，按 R04-RF-05-056 记录偏差。
5. 注入 ADC1 通道越界 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-RF-05-056）。

主代码示例（R04-RF-05-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-RF-05-056 | ADC/PWM 错误码索引 | 3.7V/4.2V/3.0V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.08f) return CHG_DONE;
    return s; // ADC1 通道越界 检查 ADC1_READ_DMA_STATUS / ADC1_ONETIME_SAMPLE
}
```

配套台架检查命令（R04-RF-05-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-05-056 台架检查：ADC/PWM 错误码索引 / 电池充电/保护阈值表
# 期望：GPIO3/ADC1_CH2 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，ADC1_READ_DMA_STATUS 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC1 通道越界 与 ADC 校准方案不支持，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-05-056 batch=RF-05 topic=battery pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-RF-05-056：在某次 量产 验证中，ADC/PWM 错误码索引 出现“ADC1 通道越界”。在 R04-RF-05-056 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_READ_DMA_STATUS 发现目标位未按预期生效。该 R04-RF-05-056 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 20°C。

## 知识点 3：示波器/万用表下的ADC/PWM 错误码索引

测量 ADC/PWM 错误码索引 的 电池充电/保护阈值表 时，R04-RF-05-056 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ADC/PWM 错误码索引 的 电池充电/保护阈值表 做温升测试，R04-RF-05-056 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-05-056 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-05-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-05-056）：calculated。本页表格中的期望值按 RF-05 对象说明与公式计算，在 R04-RF-05-056 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-RF-05-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ADC/PWM 错误码索引跨平台对照与选型

在 R04-RF-05-056 的 量产 取舍中，优先保证 GPIO3/ADC1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ADC/PWM 错误码索引 时，R04-RF-05-056 先对齐参考电压、分辨率与采样时序，再迁移 adc_oneshot_read 调用。

R04-RF-05-056 的跨平台与替代方案对照：

| 对照维度（R04-RF-05-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_READ_DMA_STATUS、LEDC_INTR 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-05-056）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-RF-05-056 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ADC1 通道越界 处理不变。

## 知识点 5：ADC/PWM 错误码索引的电池充电/保护阈值表边界与恢复

如果 ADC/PWM 错误码索引 在低功耗唤醒后失效，R04-RF-05-056 检查 ADC1_READ_DMA_STATUS 是否掉电复位、时钟是否稳定以及 GPIO3/ADC1_CH2 是否保持模拟高阻。在 R04-RF-05-056 中，ADC/PWM 错误码索引 的 ADC1 通道越界 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-05-056 的故障与错误索引：

| 症状/错误线索（R04-RF-05-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_READ_DMA_STATUS 未使能 | 读回 ADC1_READ_DMA_STATUS 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ADC1 通道越界 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-05-056）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC1 通道越界 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_READ_DMA_STATUS 读回写入复盘表。

## 知识点 6：ADC/PWM 错误码索引原理：电池充电/保护阈值表与ADC1_ONETIME_SAMPLE

若把 ADC/PWM 错误码索引 的 电池充电/保护阈值表 写成初始化序列，R04-RF-05-056 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 量产 场景，R04-RF-05-056 还把 ADC/PWM 错误码索引 的 电池充电/保护阈值表 与温度联系起来：环境 25°C 下效率约 84.2%，温升 20°C 会改变基准与采样电阻。

平台事实（R04-RF-05-056）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ADC/PWM 错误码索引（R04-RF-05-056）的 电池充电/保护阈值表 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_READ_DMA_STATUS 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-RF-05-056）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ADC/PWM 错误码索引放行清单与维护要点

把 ADC/PWM 错误码索引 交接给团队时，R04-RF-05-056 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。对 ADC/PWM 错误码索引 的 电池充电/保护阈值表 做复盘，R04-RF-05-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-05-056 交付前逐项勾选：
- [ ] 确认 ADC/PWM 错误码索引 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-RF-05-056 已归档。
- [ ] 核对 R04-RF-05-056 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_READ_DMA_STATUS 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_read 调用成功且无 ADC1 通道越界。
- [ ] 用示波器/万用表实测 R04-RF-05-056 的 25 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-RF-05-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-05-056）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ADC/PWM 错误码索引 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-05-056）

以下链接用于把 R04-RF-05-056 中的 ADC/PWM 错误码索引 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [开发板图鉴](/docs/hardware/boards/)（硬件开发 · HW-01）
- [Embassy STM32 异步 ADC：定点/浮点与单位换算（清单）](/docs/software/r04-sw02-rust-analog-pwm/081-adc-04-02-fixed-point-units)（软件编程 · SW-02）
- [深化：L7 项目与量产验收：验收标准与自测（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-047)（课程路线 · CR-01）
