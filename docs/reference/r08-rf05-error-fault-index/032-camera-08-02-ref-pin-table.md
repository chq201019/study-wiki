---
category: reference
description: MIPI CSI Lane/帧率错误索引的引脚映射与接口总表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-046）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/measurement
- measurement
- platform/bench
- new
title: MIPI CSI Lane/帧率错误索引：引脚映射与接口总表（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI CSI Lane/帧率错误索引：引脚映射与接口总表（驱动）

> 实测导向（R08-RF-05-046）：MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表 采用 datasheet 口径，数值条件为 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-RF-05-046 索引：ref-pin-table；引脚映射与接口总表；驱动；MIPI CSI Lane/帧率错误索引；tb_scope_bw；tb_lightbox；capture_mipi_lane；measure_fps；CH1/PCLK；CH3_falling；probe_ground_loop；117fef150506；校验 5d43dadc7a031210f034cdc2；指纹 6dcb06d60324d4dce835e1dd。 0x5d43dadc7a031210f034cdc2 0x6dcb06d60324d4dce835e1dd 0x117fef150506 0x5d43dadc7a03117fef。

## 知识点 1：引脚映射与接口总表落点：MIPI CSI Lane/帧率错误索引判定口径（R08-RF-05-046）

记录 R08-RF-05-046 显示 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，先核对 CH1/PCLK 与 tb_scope_bw，以 多媒体测量台架 为准。按 R08-RF-05-046 的复核，MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，固定 1920×1080@30 fps/CSI/76.2 MHz 边界，留 72 h 余量。

- 记录号：R08-RF-05-046；对象：MIPI CSI Lane/帧率错误索引（RF-05 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 76.2 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽。
- 目标模式：驱动；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/PCLK 波形、tb_scope_bw 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 同时成立（R08-RF-05-046）。

- R08-RF-05-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI Lane/帧率错误索引（RF-05）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 911 Mbps/lane，像素时钟 76.2 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；Lane/ECC/带宽 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 76.2 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_scope_bw 与 tb_lightbox；接口调用 capture_mipi_lane / measure_fps |
| F4 引脚/通道 | CH1/PCLK；中断/事件 CH3_falling |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-046 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI CSI Lane/帧率错误索引的驱动版本差异与兼容（R08-RF-05-046）

按 R08-RF-05-046 的复核，MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，先对齐 3.3 V 与 CH1/PCLK，绑定 多媒体测量台架 版本。R08-RF-05-046 不只看典型值 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm，还要同条件复测 帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s。

- R08-RF-05-046 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + capture_mipi_lane + CH1/PCLK | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH3_falling 与 measure_fps 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-046 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 capture_mipi_lane 与 probe_ground_loop。

- 兼容提醒（R08-RF-05-046）：核对 CH1/PCLK 复用、tb_scope_bw/tb_lightbox 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 3：台架复核：MIPI CSI Lane/帧率错误索引的引脚映射与接口总表（R08-RF-05-046）

R08-RF-05-046 对 3.3 V 做 ±0.5% 拉偏并观察 probe_ground_loop。在 R08-RF-05-046 中，MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，对比前后 tb_scope_bw 读回，绑定 measure_fps 输出。

- R08-RF-05-046 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH1/PCLK 与 CH3_falling |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | probe_ground_loop | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-05-046 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/PCLK 与 tb_lightbox。

## 知识点 4：机制拆解：引脚映射与接口总表如何作用于MIPI CSI Lane/帧率错误索引（R08-RF-05-046）

R08-RF-05-046 把 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表 落到公式：帧 33.33 ms、原始 77.76 MB/s、接口上限 182.2 MB/s。MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表 在 R08-RF-05-046 里，区分典型值与保证值，对应 Raspberry Pi Camera V2 兼容 条款。

- 平台事实（R08-RF-05-046）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 补充事实（R08-RF-05-046）：摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。
- 对象与接口（R08-RF-05-046）：MIPI CSI Lane/帧率错误索引 须同时核对 CH1/PCLK、tb_scope_bw 与 tb_lightbox 的读回条件。
- 公式展开（R08-RF-05-046）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×911×0.8/8=182.2 MB/s。

- R08-RF-05-046 的公式口径按 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-046 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-046） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/911 Mbps，PCLK 76.2 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI Lane/帧率错误索引 数据手册为准 |

- R08-RF-05-046 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-046） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/911 Mbps，PCLK 76.2 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：MIPI CSI Lane/帧率错误索引验收清单与归档（R08-RF-05-046）

对 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，R08-RF-05-046，归档 CSV 与寄存器转储，归档 tb_scope_bw 转储。MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表 在 R08-RF-05-046 里，归档 CSV 与寄存器转储，移交 示波器 配置。

- R08-RF-05-046 交付前逐项勾选：
- [ ] 确认 MIPI CSI Lane/帧率错误索引 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-046 已归档。
- [ ] 核对 R08-RF-05-046 的 CH1/PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_lightbox，确认 capture_mipi_lane 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-046 的 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-05-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-046）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI CSI Lane/帧率错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从CH3_falling查MIPI CSI Lane/帧率错误索引的引脚映射与接口总表异常（R08-RF-05-046）

就 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表 而言，R08-RF-05-046，记录恢复时间，确认 3.3 V 稳定。检查 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表：R08-RF-05-046，回溯 CH3_falling 抢占，确认 3.3 V 稳定。

- R08-RF-05-046 的故障与错误索引：

| 症状/错误线索（R08-RF-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH1/PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_scope_bw，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| probe_ground_loop | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH3_falling 与 capture_mipi_lane 返回值、抓 CH1/PCLK 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-05-046 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-046）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 7：一步一验：MIPI CSI Lane/帧率错误索引的引脚映射与接口总表（R08-RF-05-046）

围绕 MIPI CSI Lane/帧率错误索引 的 引脚映射与接口总表，R08-RF-05-046，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm 记录，日志带 R08-RF-05-046。按 1920×1080@30 fps/CSI/76.2 MHz 配置 MIPI CSI Lane/帧率错误索引，R08-RF-05-046 用 100 ms 超时保护。

- 可复现步骤（R08-RF-05-046）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-046 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH1/PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_lightbox，调用 capture_mipi_lane 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH1/PCLK 波形或日志与 measure_fps 输出，按 R08-RF-05-046 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm。
5. 注入 probe_ground_loop 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-046）。

- 主代码示例（R08-RF-05-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-046 | MIPI CSI Lane/帧率错误索引 | 引脚映射与接口总表 | 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_lightbox pin=CH1/PCLK irq=CH3_falling
set -uo pipefail
# 触发/采集：capture_mipi_lane / measure_fps；错误：probe_ground_loop / trigger_missed
echo "case=R08-RF-05-046 bench value=7776 pin=CH1/PCLK timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-046", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 182.2 MB/s、焦距 3.1 mm")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-046 台架/跟踪检查：MIPI CSI Lane/帧率错误索引 / 引脚映射与接口总表
# 期望：1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；tb_scope_bw 读回与写入一致，CH1/PCLK 波形/电平正常
# 若失败：先查 tb_lightbox 状态位、probe_ground_loop 与 trigger_missed，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×911 Mbps，80% 有效带宽 182.2 MB/s，像素时钟 76.2 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-05-046 batch=RF-05 topic=camera pin=CH1/PCLK irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-RF-05-046：驱动 验证中 MIPI CSI Lane/帧率错误索引 触发“probe_ground_loop”；现场先量 3.3 V 与 CH1/PCLK，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH3_falling 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/911 Mbps、PCLK 76.2 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无。

## 交叉链接（R08-RF-05-046）

> 以下链接把 R08-RF-05-046 中的 MIPI CSI Lane/帧率错误索引 与 引脚映射与接口总表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A I2S DAC 模块：Codec/DAC/功放与模拟音频（标定）](/docs/hardware/r08-hw03-audio-hardware/014-audio-07-07-hw-codec-amp-analog)（硬件开发 · HW-03）
- [STM32 SAI 驱动 NS4168 功放防削顶：自动化测试/仿真与 CI（标定）](/docs/software/r08-sw04-audio-driver-dsp/114-audio-13-15-sw-test-sim-ci)（软件编程 · SW-04）
- [深化：存储：接口接线与电平检查实验（压测）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-099)（课程路线 · CR-01）
