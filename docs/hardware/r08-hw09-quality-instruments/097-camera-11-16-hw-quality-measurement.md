---
category: hardware
description: 1080p30 USB UVC 摄像头的图像/音频/帧率/延迟质量测量：面向 HW-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-09-131）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-09
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/lens
- lens
- topic/measurement
- measurement
- platform/bench
- new
title: 1080p30 USB UVC 摄像头：图像/音频/帧率/延迟质量测量（接线）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 1080p30 USB UVC 摄像头：图像/音频/帧率/延迟质量测量（接线）

> 阅读提示：R08-HW-09-131 属于 硬件开发 · HW-09「图像/音频质量与测试仪器：示波器/逻辑分析仪/屏幕测试仪、噪声/THD、色彩/亮度、帧率/延迟、音频回环」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-HW-09-131 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；接线；1080p30 USB UVC 摄像头；tb_test_chart；tb_lightbox；measure_latency；capture_mipi_lane；CH2/VSYNC；CH3_falling；probe_ground_loop；ad6a22856ddc；校验 b9cc12c17c32d68be216ab27；指纹 b5a5f677b66fcdc3dbb0597d。 0xb9cc12c17c32d68be216ab27 0xb5a5f677b66fcdc3dbb0597d 0xad6a22856ddc 0xb9cc12c17c32ad6a22。

## 知识点 1：R08-HW-09-131：1080p30 USB UVC 摄像头与图像/音频/帧率/延迟质量测量的边界

R08-HW-09-131 的判定链是 CH2/VSYNC→tb_test_chart→measure_latency→1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm，异常记 probe_ground_loop。R08-HW-09-131 处理 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 时，核对 measure_latency 返回，判据是 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。

- 记录号：R08-HW-09-131；对象：1080p30 USB UVC 摄像头（HW-09 / 摄像头与图像采集）。
- 关键约束：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.35 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟。
- 目标模式：接线；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/VSYNC 波形、tb_test_chart 读回与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 同时成立（R08-HW-09-131）。

- R08-HW-09-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 1080p30 USB UVC 摄像头（HW-09）：1920×1080（2 MP），30 fps，USB UVC 1 路 480 Mbps，像素时钟 74.35 MHz，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；USB 2.0 UVC 免驱；UVC 帧率/丢帧与延迟 |
| F2 关键条件 | 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s |
| F3 寄存器/配置 | tb_test_chart 与 tb_lightbox；接口调用 measure_latency / capture_mipi_lane |
| F4 引脚/通道 | CH2/VSYNC；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s） |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-09-131 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：1080p30 USB UVC 摄像头的图像/音频/帧率/延迟质量测量（R08-HW-09-131）

就 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-09-131，保存 CH2/VSYNC 波形，检查 CH2/VSYNC 与 tb_lightbox。围绕 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量，R08-HW-09-131，检查 3.3 V 与极性，校验 120 mA。

- 可复现步骤（R08-HW-09-131）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-09-131 的 HW-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_test_chart、tb_lightbox，调用 measure_latency 并立即读回。
4. 以 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 CH2/VSYNC 波形或日志与 capture_mipi_lane 输出，按 R08-HW-09-131 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-HW-09-131）。

- 主代码示例（R08-HW-09-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-09-131 | 1080p30 USB UVC 摄像头 | 图像/音频/帧率/延迟质量测量 | 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_test_chart reg2=tb_lightbox pin=CH2/VSYNC irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_latency / capture_mipi_lane；错误：probe_ground_loop / trigger_missed
echo "case=R08-HW-09-131 bench value=12442 pin=CH2/VSYNC timeout_ms=100"
python3 - <<'PY'
print("R08-HW-09-131", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-HW-09-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-09-131 台架/跟踪检查：1080p30 USB UVC 摄像头 / 图像/音频/帧率/延迟质量测量
# 期望：1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；tb_test_chart 读回与写入一致，CH2/VSYNC 波形/电平正常
# 若失败：先查 tb_lightbox 状态位、probe_ground_loop 与 trigger_missed，再记录 1920×1080（2 MP），30 fps，USB UVC 480 Mbps，80% 有效带宽 48.0 MB/s；YUYV 原始率 124.4 MB/s 需 MJPEG/H.264 或 USB 3.0，UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 124.42 MB/s
echo "case=R08-HW-09-131 batch=HW-09 topic=camera pin=CH2/VSYNC irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-HW-09-131：1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 出现 probe_ground_loop，复现条件 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无；保存 tb_lightbox 状态与 CH2/VSYNC 波形后排除外围，确认 measure_latency 返回值被忽略，补错误检查后通过。

## 知识点 3：图像/音频/帧率/延迟质量测量选型：1080p30 USB UVC 摄像头的替代与边界（R08-HW-09-131）

记录 R08-HW-09-131 显示 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量，核对 capture_mipi_lane 返回码，记录 trigger_missed 处理。围绕 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量，R08-HW-09-131，评估 2% 余量，记录 trigger_missed 处理。

- R08-HW-09-131 的跨平台与替代方案对照：

| 对照维度（R08-HW-09-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/VSYNC | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_test_chart、CH3_falling 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-09-131 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 回归 measure_latency 与 probe_ground_loop。

- 兼容提醒（R08-HW-09-131）：核对 CH2/VSYNC 复用、tb_test_chart/tb_lightbox 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：图像/音频/帧率/延迟质量测量在1080p30 USB UVC 摄像头上的表现（R08-HW-09-131）

遇到 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 时，R08-HW-09-131，核对 1920×1080@30 fps/USB/74.35 MHz 条件，在 25±2°C 采样。R08-HW-09-131 把 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 并列，超差查 CH2/VSYNC 与 tb_lightbox。

- R08-HW-09-131 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-09-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | UVC 端点 0x81，USB 1 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/VSYNC 与 CH3_falling |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 124.42 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-09-131 的数值口径为 datasheet，在 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/VSYNC 与 tb_lightbox。

## 知识点 5：排错路径：图像/音频/帧率/延迟质量测量与tb_lightbox（R08-HW-09-131）

R08-HW-09-131 处理 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 时，查 tb_lightbox 状态位，对照 多媒体测量台架 勘误。对 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量，R08-HW-09-131，按供电→CH2/VSYNC→tb_test_chart 排查，核对 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 偏差。

- R08-HW-09-131 的故障与错误索引：

| 症状/错误线索（R08-HW-09-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH2/VSYNC 供电/复位/MCLK 时序错、UVC 端点 0x81 读写失败 | 读回 tb_test_chart，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 measure_latency 返回值、抓 CH2/VSYNC 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-09-131 的边界测试覆盖 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-09-131）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：1080p30 USB UVC 摄像头放行清单与维护要点（R08-HW-09-131）

R08-HW-09-131 针对 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量，归档 CSV 与寄存器转储，复测 1920×1080@30 fps/USB/74.35 MHz。R08-HW-09-131 把 1920×1080@30 fps/USB/74.35 MHz 拉偏与 72 h 压测写入放行条件。

- R08-HW-09-131 交付前逐项勾选：
- [ ] 确认 1080p30 USB UVC 摄像头 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-09-131 已归档。
- [ ] 核对 R08-HW-09-131 的 CH2/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_test_chart 与 tb_lightbox，确认 measure_latency 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-09-131 的 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 124.42 MB/s、上限 48.0 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-HW-09-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-09-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-09-131）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 1080p30 USB UVC 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从tb_test_chart看1080p30 USB UVC 摄像头的图像/音频/帧率/延迟质量测量（R08-HW-09-131）

遇到 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 时，R08-HW-09-131，追踪 measure_latency 返回路径，由 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 约束。就 1080p30 USB UVC 摄像头 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-09-131，按 帧 33.33 ms、原始 124.42 MB/s、接口上限 48.0 MB/s 估算，受 1920×1080@30 fps/USB/74.35 MHz 限制。

- 平台事实（R08-HW-09-131）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-HW-09-131）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-HW-09-131）：1080p30 USB UVC 摄像头 须同时核对 CH2/VSYNC、tb_test_chart 与 tb_lightbox 的读回条件。
- 公式展开（R08-HW-09-131）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；YUYV 2 B/px 原始率=124.4 MB/s；USB 2.0 480 Mbps 有效带宽 48.0 MB/s，故 1080p30 采用 MJPEG 压缩码流（约 8–12 MB/s）。

- R08-HW-09-131 的公式口径按 1920×1080、30 fps、USB 1-lane/480 Mbps、PCLK 74.35 MHz、UVC 端点 0x81、焦距 3.6 mm、IR-CUT 无、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-09-131 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-09-131） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（2 MP），30 fps，帧周期 33.33 ms；接口与带宽 USB 1-lane/480 Mbps，PCLK 74.35 MHz，原始 124.42 MB/s；控制与光学 UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 4.15 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 1080p30 USB UVC 摄像头 数据手册为准 |

- R08-HW-09-131 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-09-131） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（2 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | USB 1-lane/480 Mbps，PCLK 74.35 MHz，原始 124.42 MB/s |
| 控制与光学 | UVC 端点 0x81，焦距 3.6 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 4.15 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-HW-09-131）

> 以下链接把 R08-HW-09-131 中的 1080p30 USB UVC 摄像头 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF PDM 麦克风录音与抽取：安全/鲁棒性与异常恢复（故障）](/docs/software/r08-sw04-audio-driver-dsp/109-audio-03-18-sw-security-robustness)（软件编程 · SW-04）
- [硬件路线·PCIe 加速卡 ESD 与 EMC：学习目标与先修评估（压测）](/docs/course/r08-cr05-hardware-design-route/034-edge-ai-12-01-course-goals-prereq)（课程路线 · CR-05）
- [RP2040 Pico TensorFlow Lite Micro：低功耗显示/音频/采集模式（接线）](/docs/chips/r08-ch03-rp2040-rp2350/014-edge-ai-09-10-chip-lowpower-mode)（芯片专栏 · CH-03）
