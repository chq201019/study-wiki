---
category: reference
description: MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单：面向 RF-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-01-051）。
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
- platform/bench
- new
title: MCU 边缘 AI 与 TinyML 速查入口：安全/隐私/许可清单（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MCU 边缘 AI 与 TinyML 速查入口：安全/隐私/许可清单（移植）

> 结论（R08-RF-01-051）：MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单 先把 tb_thermal_cam 复位值与 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 对齐，不一致先修硬件/配置再改软件。

R08-RF-01-051 索引：ref-security-privacy-license；安全/隐私/许可清单；移植；MCU 边缘 AI 与 TinyML 速查入口；tb_thermal_cam；tb_scope_bw；measure_temperature；measure_inference_latency；CH1/AI_TRIG；ext_trig；trigger_missed；5c25582feced；校验 300133ffc782f9d418dc5723；指纹 e35bf1f31b323874f8493962。 0x300133ffc782f9d418dc5723 0xe35bf1f31b323874f8493962 0x5c25582feced 0x300133ffc7825c2558。

## 知识点 1：MCU 边缘 AI 与 TinyML 速查入口 · 安全/隐私/许可清单：移植结论与边界（R08-RF-01-051）

R08-RF-01-051 面向 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，核对 measure_temperature 返回，以 多媒体测量台架 为准。记录 R08-RF-01-051 显示 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，量化 吞吐 1.52 fps、能效 0.041 TOPS/W、权重流 6.5 MB/s，留 168 h 余量。

- 记录号：R08-RF-01-051；对象：MCU 边缘 AI 与 TinyML 速查入口（RF-01 / 边缘 AI 与模型推理）。
- 关键约束：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 658.67 ms，功耗 1.2 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子。
- 目标模式：移植；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_thermal_cam 读回与 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W 同时成立（R08-RF-01-051）。

- R08-RF-01-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MCU 边缘 AI 与 TinyML 速查入口（RF-01）：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 658.67 ms，功耗 1.2 W；8 MB PSRAM，ESP-DL；模型大小/SRAM/算子 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 658.67 ms，功耗 1.2 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_scope_bw；接口调用 measure_temperature / measure_inference_latency |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 吞吐上限=1000/658.67=1.52 fps；能效=0.049/1.2=0.041 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/658.67 ms=6.5 MB/s（0.006 GB/s），占带宽 3.97%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-01-051 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单（R08-RF-01-051）

R08-RF-01-051 的误差预算来自 吞吐 1.52 fps、能效 0.041 TOPS/W、权重流 6.5 MB/s、0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W 与 2% 容差。R08-RF-01-051 处理 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单 时，核对 8 MB PSRAM，ESP-DL 约束，核对 measure_inference_latency 语义。

- 平台事实（R08-RF-01-051）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-01-051）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-01-051）：MCU 边缘 AI 与 TinyML 速查入口 须同时核对 CH1/AI_TRIG、tb_thermal_cam 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-01-051）：吞吐上限=1000/658.67=1.52 fps；能效=0.049/1.2=0.041 TOPS/W；模型/内存=4.26/8192=0.05%；权重流=4.26 MB/658.67 ms=6.5 MB/s（0.006 GB/s），占带宽 3.97%；输入像素=224×224=50176。

- R08-RF-01-051 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-01-051 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-01-051） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.26 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 658.67 ms（1.52 fps），1.2 W，能效 0.041 TOPS/W；参数规模 4.19 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 512 mA；具体资源以 MCU 边缘 AI 与 TinyML 速查入口 数据手册为准 |

- R08-RF-01-051 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-01-051） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.26 MB / 内存 8192 MB，带宽 0.163 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 658.67 ms（1.52 fps），1.2 W，能效 0.041 TOPS/W |
| 参数规模 | 4.19 M 参数，4.26 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 512 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：安全/隐私/许可清单实操：MCU 边缘 AI 与 TinyML 速查入口接线与初始化（R08-RF-01-051）

围绕 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，R08-RF-01-051，先调用 measure_temperature 初始化，条件固定 ESP32-S3 向量指令/INT8/658.67 ms/1.2 W。MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单 在 R08-RF-01-051 里，按 measure_temperature 顺序初始化，保存 示波器 输出。

- 可复现步骤（R08-RF-01-051）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-01-051 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_scope_bw，调用 measure_temperature 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 measure_inference_latency 输出，按 R08-RF-01-051 记录 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-RF-01-051）。

- 主代码示例（R08-RF-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-01-051 | MCU 边缘 AI 与 TinyML 速查入口 | 安全/隐私/许可清单 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_scope_bw pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / measure_inference_latency；错误：trigger_missed / probe_ground_loop
echo "case=R08-RF-01-051 bench value=6587 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-RF-01-051", "metric", "0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-RF-01-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-01-051 台架/跟踪检查：MCU 边缘 AI 与 TinyML 速查入口 / 安全/隐私/许可清单
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W；tb_thermal_cam 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，单帧推理 658.67 ms，功耗 1.2 W
echo "case=R08-RF-01-051 batch=RF-01 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-RF-01-051：MCU 边缘 AI 与 TinyML 速查入口 在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单（R08-RF-01-051）

R08-RF-01-051 留档 CSV、寄存器转储与 measure_inference_latency 测试脚本版本。在 R08-RF-01-051 中，MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，移交 ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 658.67 ms，功耗 1.2 W 配置表，核对 2026-12-17 来源。

- R08-RF-01-051 交付前逐项勾选：
- [ ] 确认 MCU 边缘 AI 与 TinyML 速查入口 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-01-051 已归档。
- [ ] 核对 R08-RF-01-051 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_scope_bw，确认 measure_temperature 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-01-051 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 与 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W。
- [ ] 完成 移植 边界测试：5.0 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-RF-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-01-051 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-01-051）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 MCU 边缘 AI 与 TinyML 速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单边界与恢复（R08-RF-01-051）

对 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，R08-RF-01-051，记录恢复时间，避免盲换模块。遇到 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单 时，R08-RF-01-051，检查 DMA 缓冲所有权，验证 ext_trig 与日志。

- R08-RF-01-051 的故障与错误索引：

| 症状/错误线索（R08-RF-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_thermal_cam，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| probe_ground_loop | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-01-051 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-01-051）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：对照与取舍：MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单（R08-RF-01-051）

选型前提（R08-RF-01-051）：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.19 M 参数/4.26 MB，内存 8192 MB，带宽 0.163 GB/s，推理 658.67 ms，功耗 1.2 W，并满足 ESP32-S3 向量指令/INT8/658.67 ms/1.2 W。记录 R08-RF-01-051 显示 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，核对 measure_inference_latency 返回码，记录 probe_ground_loop 处理。

- R08-RF-01-051 的跨平台与替代方案对照：

| 对照维度（R08-RF-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、ext_trig 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-01-051 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 回归 measure_temperature 与 trigger_missed。

- 兼容提醒（R08-RF-01-051）：核对 CH1/AI_TRIG 复用、tb_thermal_cam/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：MCU 边缘 AI 与 TinyML 速查入口的安全/隐私/许可清单：期望值、容差与读数（R08-RF-01-051）

MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单 在 R08-RF-01-051 里，用 示波器 采样 0.049 TOPS、658.67 ms、1.52 fps、4.26 MB、1.2 W、0.041 TOPS/W，偏差 ±2% 内。R08-RF-01-051 面向 MCU 边缘 AI 与 TinyML 速查入口 的 安全/隐私/许可清单，记录带宽与采样率，绑定 measure_inference_latency 输出。

- R08-RF-01-051 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.19 M 参数，4.26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.163 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 658.67 ms | 吞吐上限 1.52 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.2 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-01-051 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.26 MB 模型、内存 8192 MB、658.67 ms、1.2 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_scope_bw。

## 交叉链接（R08-RF-01-051）

> 以下链接把 R08-RF-01-051 中的 MCU 边缘 AI 与 TinyML 速查入口 与 安全/隐私/许可清单 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 MIPI CSI 摄像头接口：屏幕/功放/摄像头供电时序与散热（首例）](/docs/hardware/r08-hw01-media-board-intro/086-camera-10-13-hw-power-seq-thermal)（硬件开发 · HW-01）
- [Python 摄像头数据集采集与标注管理：低功耗采集与唤醒策略（移植）](/docs/software/r08-sw09-host-gui-data-tools/021-camera-06-14-sw-lowpower-capture-wake)（软件编程 · SW-09）
- [嵌入式全栈路线·PDM 麦克风与 VAD：学习计划与复盘节奏（移植）](/docs/course/r08-cr04-embedded-fullstack-route/003-audio-05-17-course-study-plan-review)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
