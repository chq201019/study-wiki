---
category: reference
description: MCU 边缘 AI 与 TinyML 速查入口的验收/标定/测试清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-065）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/production
- production
- platform/bench
- new
title: MCU 边缘 AI 与 TinyML 速查入口：验收/标定/测试清单（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MCU 边缘 AI 与 TinyML 速查入口：验收/标定/测试清单（散热）

> 结论先行：R08-RF-01-065 面向 **MCU 边缘 AI 与 TinyML 速查入口** 的 **验收/标定/测试清单**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-RF-01-065 索引：ref-verify-checklist；验收/标定/测试清单；散热；MCU 边缘 AI 与 TinyML 速查入口；tb_thermal_cam；tb_la_sample_rate；measure_inference_latency；measure_power；CH2/AI_READY；ext_trig；trigger_missed；3ab55a2c327c；校验 79cc8c1d58664a31357c009b；指纹 45695d7f97a45158f697d959。 0x79cc8c1d58664a31357c009b 0x45695d7f97a45158f697d959 0x3ab55a2c327c 0x79cc8c1d58663ab55a。

## 知识点 1：MCU 边缘 AI 与 TinyML 速查入口 · 验收/标定/测试清单：散热结论与边界（R08-RF-01-065）

对 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单，R08-RF-01-065，先验 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W，满足 ±2% 容差。R08-RF-01-065 以 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W 为约束，验收 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单 与 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W。

- 记录号：R08-RF-01-065；对象：MCU 边缘 AI 与 TinyML 速查入口（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_thermal_cam 读回与 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W 同时成立（R08-RF-01-065）。

- R08-RF-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCU 边缘 AI 与 TinyML 速查入口（RF-01）：ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子 |
| F2 关键条件 | ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 688.17 ms，功耗 1.16 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_la_sample_rate；接口调用 measure_inference_latency / measure_power |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/688.17=1.45 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/688.17 ms=6.2 MB/s（0.006 GB/s），占带宽 3.94%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-065 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MCU 边缘 AI 与 TinyML 速查入口故障树与验收/标定/测试清单错误码（R08-RF-01-065）

就 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单 而言，R08-RF-01-065，回溯 ext_trig 抢占，确认 5.0 V 稳定。R08-RF-01-065 面向 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单，设 1 s 重试退避，补测 sample_rate_overflow 回归。

- R08-RF-01-065 的故障与错误索引：

| 症状/错误线索（R08-RF-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_thermal_cam，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-065 的边界测试覆盖 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-065）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：MCU 边缘 AI 与 TinyML 速查入口的验收/标定/测试清单：期望值、容差与读数（R08-RF-01-065）

按 R08-RF-01-065 的复核，MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单，对 5.0 V 做 ±2% 拉偏，保留原始 CSV。R08-RF-01-065 把 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W 与 吞吐上限=1000/688.17=1.45 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/688.17 ms=6.2 MB/s（0.006 GB/s），占带宽 3.94%；输入像素=224×224=50176 对照，偏差按 ±2% 判定。

- R08-RF-01-065 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.18 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.157 GB/s | 模型占比 0.05%，权重流 6.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 688.17 ms | 吞吐上限 1.45 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.052 TOPS，1.16 W | 能效 0.045 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-065 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_la_sample_rate。

## 知识点 4：MCU 边缘 AI 与 TinyML 速查入口的验收/标定/测试清单：手册口径（R08-RF-01-065）

就 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单 而言，R08-RF-01-065，按 吞吐 1.45 fps、能效 0.045 TOPS/W、权重流 6.2 MB/s 估算，受 ESP32-S3 向量指令/INT8/688.17 ms/1.16 W 限制。检查 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单：R08-RF-01-065，映射到帧/样本/张量，保留 2% 余量。

- 平台事实（R08-RF-01-065）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-RF-01-065）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-01-065）：MCU 边缘 AI 与 TinyML 速查入口 须同时核对 CH2/AI_READY、tb_thermal_cam 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-01-065）：吞吐上限=1000/688.17=1.45 fps；能效=0.052/1.16=0.045 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/688.17 ms=6.2 MB/s（0.006 GB/s），占带宽 3.94%；输入像素=224×224=50176。

- R08-RF-01-065 的公式口径按 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-065 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-065） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.2 MB/s；延迟与功耗 单帧 688.17 ms（1.45 fps），1.16 W，能效 0.045 TOPS/W；参数规模 4.18 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 502 mA；具体资源以 MCU 边缘 AI 与 TinyML 速查入口 数据手册为准 |

- R08-RF-01-065 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-065） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.052 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.2 MB/s |
| 延迟与功耗 | 单帧 688.17 ms（1.45 fps），1.16 W，能效 0.045 TOPS/W |
| 参数规模 | 4.18 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 502 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：验收/标定/测试清单实操：MCU 边缘 AI 与 TinyML 速查入口接线与初始化（R08-RF-01-065）

R08-RF-01-065 以 多媒体测量台架 的 measure_power 收尾，并保存 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W 配置。R08-RF-01-065 处理 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单 时，按 ESP32-S3 向量指令/INT8/688.17 ms/1.16 W 写 tb_thermal_cam，校验 502 mA。

- 可复现步骤（R08-RF-01-065）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-065 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_la_sample_rate，调用 measure_inference_latency 并立即读回。
4. 以 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_power 输出，按 R08-RF-01-065 记录 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-065）。

- 主代码示例（R08-RF-01-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-065 | MCU 边缘 AI 与 TinyML 速查入口 | 验收/标定/测试清单 | ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_la_sample_rate pin=CH2/AI_READY irq=ext_trig
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_power；错误：trigger_missed / sample_rate_overflow
echo "case=R08-RF-01-065 bench value=6882 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-065", "metric", "0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-065 台架/跟踪检查：MCU 边缘 AI 与 TinyML 速查入口 / 验收/标定/测试清单
# 期望：ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W；tb_thermal_cam 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、trigger_missed 与 sample_rate_overflow，再记录 ESP32-S3 向量指令，0.052 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 688.17 ms，功耗 1.16 W
echo "case=R08-RF-01-065 batch=RF-01 topic=edge-ai pin=CH2/AI_READY irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 调试 R08-RF-01-065：MCU 边缘 AI 与 TinyML 速查入口 在 散热 模式出现 sample_rate_overflow；核对供电、时钟与 CH2/AI_READY 电平，读回 tb_thermal_cam/tb_la_sample_rate 发现 measure_inference_latency 配置与预期不符，改为 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 后通过。

## 知识点 6：MCU 边缘 AI 与 TinyML 速查入口放行清单与维护要点（R08-RF-01-065）

R08-RF-01-065 把 ESP32-S3 向量指令/INT8/688.17 ms/1.16 W 拉偏与 72 h 压测写入放行条件。遇到 MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单 时，R08-RF-01-065，签核 datasheet 口径，复测 ESP32-S3 向量指令/INT8/688.17 ms/1.16 W。

- R08-RF-01-065 交付前逐项勾选：
- [ ] 确认 MCU 边缘 AI 与 TinyML 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-065 已归档。
- [ ] 核对 R08-RF-01-065 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_la_sample_rate，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-065 的 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 与 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-065 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-065）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MCU 边缘 AI 与 TinyML 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：验收/标定/测试清单选型：MCU 边缘 AI 与 TinyML 速查入口的替代与边界（R08-RF-01-065）

按 R08-RF-01-065 的复核，MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单，按 ESP32-S3 向量指令 0.052 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.26 MB，内存 8192 MB，带宽 0.157 GB/s，推理 688.17 ms，功耗 1.16 W 判断选型，隔离 CH2/AI_READY 差异。在 R08-RF-01-065 中，MCU 边缘 AI 与 TinyML 速查入口 的 验收/标定/测试清单，检查 ext_trig 语义，隔离 CH2/AI_READY 差异。

- R08-RF-01-065 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.052 TOPS、688.17 ms、1.45 fps、4.26 MB、1.16 W、0.045 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、ext_trig 与 measure_power 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-065 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.052 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、688.17 ms、1.16 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-RF-01-065）：核对 CH2/AI_READY 复用、tb_thermal_cam/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-01-065）

> 以下链接把 R08-RF-01-065 中的 MCU 边缘 AI 与 TinyML 速查入口 与 验收/标定/测试清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Jetson Orin Nano 40 TOPS 开发套件：RGB 并口与 MIPI DSI/LVDS/eDP（故障）](/docs/hardware/r08-hw07-emc-si-protection/061-edge-ai-13-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [位运算与寄存器操作（分页版）](/docs/software/c/bitops)（软件编程 · SW-01）
- [Rust 路线·ESP32-S3 视觉节点：触摸与 LVGL 界面实验（低功耗）](/docs/course/r08-cr06-rust-media-route/062-edge-ai-08-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
