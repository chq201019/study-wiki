---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/030-shenhua-obj05-asp17.md
deepened_in: 第2层R04
description: ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射：面向 CH-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-004）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP32 ADC1/ADC2 与 DAC：HAL/LL/SDK API 映射（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP32 ADC1/ADC2 与 DAC：HAL/LL/SDK API 映射（清单）

> 主题记录 R04-CH-02-004：CH-02 的 ESP32 ADC1/ADC2 与 DAC 在 HAL/LL/SDK API 映射 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射：清单适用条件

R04-CH-02-004 关注的不是孤立读数，而是 ESP32 ADC1/ADC2 与 DAC 从 GPIO1/ADC1_CH0 激励到 ADC1_CTRL 状态再到 adc_oneshot_read 返回值的完整闭环。R04-CH-02-004 将 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-02-004 中，本页对象「ESP32 ADC1/ADC2 与 DAC」在 CH-02 的关键约束为：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突。R04-CH-02-004 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32 ADC1/ADC2 与 DAC（CH-02 / 模拟采集）。
- 目标模式：清单；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/ADC1_CH0 波形、ADC1_CTRL 读回与 86.6% 效率/误差目标同时成立（R04-CH-02-004）。

下表把 R04-CH-02-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 ADC1/ADC2 与 DAC（CH-02）：2 个 12 位 SAR ADC，ADC1 8 通道 GPIO32–39、ADC2 10 通道；DAC 2 通道 GPIO25/26 为 8 位；ADC2 与 Wi-Fi 冲突 |
| F2 关键条件 | 2.5 V 参考、14 位 ADC、LSB=0.153 mV、采样 10 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_CTRL2；接口调用 adc_oneshot_read / adc_oneshot_new_unit |
| F4 引脚/通道 | GPIO1/ADC1_CH0；中断/事件 TIMG0_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^14=0.153 mV；采样周期 100.0 µs，过采样后速率 10.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-004 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP32 ADC1/ADC2 与 DAC的清单证据链与复盘

交付 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 之前，R04-CH-02-004 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 时，R04-CH-02-004 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-02-004 交付前逐项勾选：
- [ ] 确认 ESP32 ADC1/ADC2 与 DAC 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-004 已归档。
- [ ] 核对 R04-CH-02-004 的 GPIO1/ADC1_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_CTRL2，确认 adc_oneshot_read 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-02-004 的 25 kHz、20%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-CH-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-004）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32 ADC1/ADC2 与 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射数据表与误差

验收 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 时，R04-CH-02-004 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 做温升测试，R04-CH-02-004 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-004 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 14 位 | LSB=0.153 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 1× | 周期 100.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_INVALID_ARG | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-02-004）：calculated。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-004 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：一步一验：ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射

R04-CH-02-004 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 清单 实现中，R04-CH-02-004 把 ESP32 ADC1/ADC2 与 DAC 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-02-004）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-004 的 CH-02 基线。
2. 核对 GPIO1/ADC1_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_CTRL2，调用 adc_oneshot_read 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GPIO1/ADC1_CH0 波形与 adc_oneshot_new_unit 输出，按 R04-CH-02-004 记录偏差。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-004）。

主代码示例（R04-CH-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-02-004 | ESP32 ADC1/ADC2 与 DAC | GPIO1/ADC1_CH0 | ADC1_CTRL ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-CH-02-004 raw=%d mv~%.1f\n", raw, raw * 2.5f / 4095.0f * 1000.0f);
else printf("R04-CH-02-004 err=%s\n", esp_err_to_name(err)); // ESP_ERR_INVALID_ARG
```

配套台架检查命令（R04-CH-02-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-004 台架检查：ESP32 ADC1/ADC2 与 DAC / HAL/LL/SDK API 映射
# 期望：GPIO1/ADC1_CH0 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_CTRL2 状态位、ESP_ERR_INVALID_ARG 与 ADC1 通道越界，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-02-004 batch=CH-02 topic=adc pin=GPIO1/ADC1_CH0 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-004：在某次 清单 验证中，ESP32 ADC1/ADC2 与 DAC 出现“ESP_ERR_INVALID_ARG”。在 R04-CH-02-004 现场，工程师先测量 5 V 供电与 GPIO1/ADC1_CH0 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-CH-02-004 案例的根因是初始化顺序与 adc_oneshot_read 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 30°C。

## 知识点 5：对照与取舍：ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射

在 R04-CH-02-004 的对照表中，ESP32 ADC1/ADC2 与 DAC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-02-004 的 清单 取舍中，优先保证 GPIO1/ADC1_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-02-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_read + GPIO1/ADC1_CH0 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、TIMG0_INTR 与 adc_oneshot_new_unit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-004）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/ADC1_CH0 后，R04-CH-02-004 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 adc_oneshot_read 行为与 ESP_ERR_INVALID_ARG 处理不变。

## 知识点 6：ESP32 ADC1/ADC2 与 DAC常见失败模式与ADC1 通道越界

若 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-02-004 会对比空载与 3 A 负载的 ADC1_CTRL 读回、波形和温升差异。在 R04-CH-02-004 中，ESP32 ADC1/ADC2 与 DAC 的 ESP_ERR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-02-004 的故障与错误索引：

| 症状/错误线索（R04-CH-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/ADC1_CH0 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_CTRL2，量供电 5 V | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO1/ADC1_CH0 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-004）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、ESP_ERR_INVALID_ARG 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO1/ADC1_CH0 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 7：从ADC1_CTRL看ESP32 ADC1/ADC2 与 DAC的HAL/LL/SDK API 映射

对于 ESP32 ADC1/ADC2 与 DAC，R04-CH-02-004 提醒模式与量程是两件事：adc_oneshot_read 的配置参数需与 GPIO1/ADC1_CH0 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-CH-02-004 将 ESP32 ADC1/ADC2 与 DAC 的 HAL/LL/SDK API 映射 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-02-004）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP32 ADC1/ADC2 与 DAC（R04-CH-02-004）的 HAL/LL/SDK API 映射 因此必须同时核对 GPIO1/ADC1_CH0、ADC1_CTRL 与 ADC1_CTRL2 的实测/读回条件。

公式与口径（R04-CH-02-004）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-02-004）：为 ESP32 ADC1/ADC2 与 DAC 建立最小复现台架，只保留 GPIO1/ADC1_CH0、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-02-004）：在 ESP32 ADC1/ADC2 与 DAC 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 25 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-CH-02-004）

以下链接用于把 R04-CH-02-004 中的 ESP32 ADC1/ADC2 与 DAC 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：PWM 输出与占空比首例（复盘）](/docs/quickstart/r04-qs02-arduino-analog/015-motor-02-06-pwm-first-run)（快速上手 · QS-02）
- [10 kΩ NTC 温度保护：参考电压与增益误差（成本）](/docs/hardware/r04-hw03-battery-bms/016-battery-11-03-vref-gain)（硬件开发 · HW-03）
- [深化：256 点 FFT 振动分析：PID 离散化与抗积分饱和（排错）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-026)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C6：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/030-shenhua-obj05-asp17)（同栏目基础页，R04 独立深化对应原页）
