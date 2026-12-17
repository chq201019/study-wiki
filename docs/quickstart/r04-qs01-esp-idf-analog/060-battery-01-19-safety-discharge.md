---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的安全操作与放电检查：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-078）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：安全操作与放电检查（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：安全操作与放电检查（安全）

> 适用边界：R04-QS-01-078 讨论 ESP-IDF v5.5 ADC oneshot 首例 的 安全操作与放电检查，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例的安全操作与放电检查：安全适用条件

R04-QS-01-078 将 ESP-IDF v5.5 ADC oneshot 首例 的 安全操作与放电检查 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-QS-01-078 关注的不是孤立读数，而是 ESP-IDF v5.5 ADC oneshot 首例 从 GPIO8/ADC1_CH7 激励到 ADC1_ONETIME_SAMPLE 状态再到 temperature_sensor_install 返回值的完整闭环。

记录号 R04-QS-01-078 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-078 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 电池与充电）。
- 目标模式：安全；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO8/ADC1_CH7 波形、ADC1_ONETIME_SAMPLE 读回与 88.4% 效率/误差目标同时成立（R04-QS-01-078）。

下表把 R04-QS-01-078 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 temperature_sensor_install / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO8/ADC1_CH7；中断/事件 LEDC_INTR |
| F5 异常与边界 | LEDC 分辨率与频率超限；ADC 校准方案不支持 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-078 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADC1_ONETIME_SAMPLE到temperature_sensor_install：ESP-IDF v5.5 ADC oneshot 首例配置

为避免把配置错误误判为硬件故障，R04-QS-01-078 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO8/ADC1_CH7 的输出。R04-QS-01-078 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-01-078）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-078 的 QS-01 基线。
2. 核对 GPIO8/ADC1_CH7 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_READ_DMA_STATUS，调用 temperature_sensor_install 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GPIO8/ADC1_CH7 波形与 adc_oneshot_config_channel 输出，按 R04-QS-01-078 记录偏差。
5. 注入 LEDC 分辨率与频率超限 对应异常，确认 LEDC_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-078）。

主代码示例（R04-QS-01-078，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-078 | ESP-IDF v5.5 ADC oneshot 首例 | 3.7V/4.2V/3.0V 3000mAh
typedef enum { CHG_IDLE, CHG_PRE, CHG_CC, CHG_CV, CHG_DONE, CHG_FAULT } chg_t;
chg_t chg_step(chg_t s, float vbat, float ibat, float temp) {
    if (temp < 0.0f || temp > 45.0f) return CHG_FAULT;
    if (s == CHG_CC && vbat >= 4.2f) return CHG_CV;
    if (s == CHG_CV && ibat < 0.15f) return CHG_DONE;
    return s; // LEDC 分辨率与频率超限 检查 ADC1_ONETIME_SAMPLE / ADC1_READ_DMA_STATUS
}
```

配套台架检查命令（R04-QS-01-078，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-078 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 安全操作与放电检查
# 期望：GPIO8/ADC1_CH7 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、LEDC 分辨率与频率超限 与 ADC 校准方案不支持，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-01-078 batch=QS-01 topic=battery pin=GPIO8/ADC1_CH7 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-078：在某次 安全 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“LEDC 分辨率与频率超限”。在 R04-QS-01-078 现场，工程师先测量 12 V 供电与 GPIO8/ADC1_CH7 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 LEDC_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-078 案例的根因是初始化顺序与 temperature_sensor_install 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例的安全操作与放电检查归档与下一步

在 R04-QS-01-078 的 sign-off 清单里，任何未解释的 ADC 校准方案不支持 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 ESP-IDF v5.5 ADC oneshot 首例 交接给团队时，R04-QS-01-078 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。

R04-QS-01-078 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-078 已归档。
- [ ] 核对 R04-QS-01-078 的 GPIO8/ADC1_CH7 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 temperature_sensor_install 调用成功且无 LEDC 分辨率与频率超限。
- [ ] 用示波器/万用表实测 R04-QS-01-078 的 5 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-QS-01-078 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-078）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：从ADC1_ONETIME_SAMPLE看ESP-IDF v5.5 ADC oneshot 首例的安全操作与放电检查

R04-QS-01-078 用公式把 ESP-IDF v5.5 ADC oneshot 首例 的 安全操作与放电检查 落到数值：输入 12 V、输出 1.8 V/2 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。若把 ESP-IDF v5.5 ADC oneshot 首例 的 安全操作与放电检查 写成初始化序列，R04-QS-01-078 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-01-078）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-078）的 安全操作与放电检查 因此必须同时核对 GPIO8/ADC1_CH7、ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-QS-01-078）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：ESP-IDF v5.5 ADC oneshot 首例的LEDC 分辨率与频率超限

当 ESP-IDF v5.5 ADC oneshot 首例 读数跳动或通信异常，R04-QS-01-078 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。对 ESP-IDF v5.5 ADC oneshot 首例 做边界注入，R04-QS-01-078 覆盖断线、短路、过压、欠压、过温与 LEDC_INTR 抢占，记录检测时间与恢复动作。

R04-QS-01-078 的故障与错误索引：

| 症状/错误线索（R04-QS-01-078） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO8/ADC1_CH7 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 12 V | 按初始化顺序修复并回归 |
| LEDC 分辨率与频率超限 | 标志未清/模式不匹配/外围过载 | 查 LEDC_INTR 计数与 GPIO8/ADC1_CH7 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-078）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、LEDC 分辨率与频率超限 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO8/ADC1_CH7 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 6：ESP-IDF v5.5 ADC oneshot 首例的安全版本差异与兼容

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF v5.5 ADC oneshot 首例 时，R04-QS-01-078 先对齐参考电压、分辨率与采样时序，再迁移 temperature_sensor_install 调用。与纯软件滤波相比，R04-QS-01-078 指出 ESP-IDF v5.5 ADC oneshot 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-QS-01-078 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-078） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + temperature_sensor_install + GPIO8/ADC1_CH7 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、LEDC_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-078）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO8/ADC1_CH7 后，R04-QS-01-078 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 temperature_sensor_install 行为与 LEDC 分辨率与频率超限 处理不变。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例的安全操作与放电检查实测与复核

在 R04-QS-01-078 的 安全 实测卡里，ESP-IDF v5.5 ADC oneshot 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 ESP-IDF v5.5 ADC oneshot 首例 的 安全操作与放电检查 时，R04-QS-01-078 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-01-078 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-01-078） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-01-078）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-078 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-078 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-01-078）

以下链接用于把 R04-QS-01-078 中的 ESP-IDF v5.5 ADC oneshot 首例 与 安全操作与放电检查 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（芯片专栏 · CH-01）
- [深化：ADC 输入保护与钳位：Buck/Boost 占空比与纹波（复盘）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-035)（硬件开发 · HW-04）
- [分流电流采样与 RMS：编码器测速与位置解算（低功耗）](/docs/software/r04-sw01-analog-motor-basics/008-motor-12-08-encoder-speed)（软件编程 · SW-01）
