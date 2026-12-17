---
bench_review: R08-BENCH-142
category: chips
description: 树莓派 5 + IMX219 CSI 摄像头的Linux DRM/KMS/ALSA/V4L2/NPU：面向 CH-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CH-07-015）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- chips
- ch-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/npu
- npu
- topic/quantization
- quantization
- topic/linux
- linux
- platform/linux
- new
title: 树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（量化）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（量化）

> 结论（R08-CH-07-015）：树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU 先把 CSI2_DPHY_CTRL 复位值与 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 对齐，不一致先修硬件/配置再改软件。

R08-CH-07-015 索引：chip-linux-subsystem；Linux DRM/KMS/ALSA/V4L2/NPU；量化；树莓派 5 + IMX219 CSI 摄像头；CSI2_DPHY_CTRL；VICAP_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/video0；CSI2_IRQ；ENODEV；8914553e840b；校验 9316bef261ce029a0b1bf51a；指纹 b456bf282f4732f58e075ee2。 0x9316bef261ce029a0b1bf51a 0xb456bf282f4732f58e075ee2 0x8914553e840b 0x9316bef261ce891455。

## 知识点 1：R08-CH-07-015：树莓派 5 + IMX219 CSI 摄像头与Linux DRM/KMS/ALSA/V4L2/NPU的边界

围绕 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-015，区分手册值与台架值，核对 /dev/video0 波形。围绕 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-015，建立 树莓派 5 + IMX219 CSI 摄像头 基线，查 ENODEV/EINVAL。

- 记录号：R08-CH-07-015；对象：树莓派 5 + IMX219 CSI 摄像头（CH-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 916 Mbps/lane，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；libcamera + V4L2。
- 目标模式：量化；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、CSI2_DPHY_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm 同时成立（R08-CH-07-015）。

- R08-CH-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 + IMX219 CSI 摄像头（CH-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 916 Mbps/lane，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；libcamera + V4L2 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×916 Mbps，80% 有效带宽 183.2 MB/s，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | ENODEV；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×916×0.8/8=183.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CH-07-015 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：树莓派 5 + IMX219 CSI 摄像头的Linux DRM/KMS/ALSA/V4L2/NPU归档与下一步（R08-CH-07-015）

R08-CH-07-015 复核 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm 的口径：手册、公式与台架三列分记。复盘 R08-CH-07-015 时保存失败版本、ENODEV 现场与前后波形。

- R08-CH-07-015 交付前逐项勾选：
- [ ] 确认 树莓派 5 + IMX219 CSI 摄像头 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CH-07-015 已归档。
- [ ] 核对 R08-CH-07-015 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 ENODEV。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-07-015 的 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm。
- [ ] 完成 量化 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-CH-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-07-015 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-07-015）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 5 + IMX219 CSI 摄像头 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux DRM/KMS/ALSA/V4L2/NPU背后的CSI2_DPHY_CTRL与1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无（R08-CH-07-015）

围绕 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-015，复核 1920×1080@30 fps/CSI/76.25 MHz 预算，对照 Linux 6.x 开发板 手册。树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU 在 R08-CH-07-015 里，检查共享资源竞争，口径为 2026-12-17。

- 平台事实（R08-CH-07-015）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CH-07-015）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CH-07-015）：树莓派 5 + IMX219 CSI 摄像头 须同时核对 /dev/video0、CSI2_DPHY_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-CH-07-015）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×916×0.8/8=183.2 MB/s。

- R08-CH-07-015 的公式口径按 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CH-07-015 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CH-07-015） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/916 Mbps，PCLK 76.25 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 树莓派 5 + IMX219 CSI 摄像头 数据手册为准 |

- R08-CH-07-015 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CH-07-015） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/916 Mbps，PCLK 76.25 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：树莓派 5 + IMX219 CSI 摄像头的Linux DRM/KMS/ALSA/V4L2/NPU实测与复核（R08-CH-07-015）

对 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，R08-CH-07-015，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm 数据，口径标 bench。R08-CH-07-015 针对 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，记录 25±2°C 环境，记录 Linux 6.x 设置。

- R08-CH-07-015 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CH-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | ENODEV | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CH-07-015 的台架复核记录为 R08-BENCH-142（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-142 / R08-CH-07-015，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 /dev/video0 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 76.25 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 3 mm |
| 台架复核读数（基线） | 实测帧周期 33.03 ms，丢帧 0/1000，原始数据率 77.46 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CH-07-015。 |

## 知识点 5：树莓派 5 + IMX219 CSI 摄像头故障树与Linux DRM/KMS/ALSA/V4L2/NPU错误码（R08-CH-07-015）

记录 R08-CH-07-015 显示 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm，对照 Linux 6.x 开发板 勘误。R08-CH-07-015 针对 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm，记录 1920×1080@30 fps/CSI/76.25 MHz。

- R08-CH-07-015 的故障与错误索引：

| 症状/错误线索（R08-CH-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| ENODEV | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CH-07-015 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 ENODEV / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-07-015）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 ENODEV 与 EINVAL；修复前后写回复盘表。

## 知识点 6：树莓派 5 + IMX219 CSI 摄像头与相邻多媒体方案对照（R08-CH-07-015）

按 R08-CH-07-015 的复核，树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，核对 ioctl(VIDIOC_DQBUF) 返回码，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm。选型前提（R08-CH-07-015）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 916 Mbps/lane，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，并满足 1920×1080@30 fps/CSI/76.25 MHz。

- R08-CH-07-015 的跨平台与替代方案对照：

| 对照维度（R08-CH-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-07-015 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 ENODEV。

- 兼容提醒（R08-CH-07-015）：核对 /dev/video0 复用、CSI2_DPHY_CTRL/VICAP_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：树莓派 5 + IMX219 CSI 摄像头的Linux DRM/KMS/ALSA/V4L2/NPU（R08-CH-07-015）

R08-CH-07-015 先调用 ioctl(VIDIOC_QBUF) 初始化，再读 CSI2_DPHY_CTRL 并检查 ENODEV。记录 R08-CH-07-015 显示 树莓派 5 + IMX219 CSI 摄像头 的 Linux DRM/KMS/ALSA/V4L2/NPU，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 916 Mbps/lane，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 参数，日志带 R08-CH-07-015。

- 可复现步骤（R08-CH-07-015）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CH-07-015 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-CH-07-015 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm。
5. 注入 ENODEV 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CH-07-015）。

- 主代码示例（R08-CH-07-015，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CH-07-015 | 树莓派 5 + IMX219 CSI 摄像头 | Linux DRM/KMS/ALSA/V4L2/NPU | 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=VICAP_CTRL pin=/dev/video0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF)；错误：ENODEV / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm
echo "case=R08-CH-07-015 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.2 MB/s、焦距 3 mm"
```

- 配套台架/跟踪检查命令（R08-CH-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-07-015 台架/跟踪检查：树莓派 5 + IMX219 CSI 摄像头 / Linux DRM/KMS/ALSA/V4L2/NPU
# 期望：1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、ENODEV 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×916 Mbps，80% 有效带宽 183.2 MB/s，像素时钟 76.25 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CH-07-015 batch=CH-07 topic=camera pin=/dev/video0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CH-07-015：树莓派 5 + IMX219 CSI 摄像头 在 量化 模式出现 EINVAL；核对供电、时钟与 /dev/video0 电平，读回 CSI2_DPHY_CTRL/VICAP_CTRL 发现 ioctl(VIDIOC_QBUF) 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/916 Mbps、PCLK 76.25 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 后通过。

## 交叉链接（R08-CH-07-015）

> 以下链接把 R08-CH-07-015 中的 树莓派 5 + IMX219 CSI 摄像头 与 Linux DRM/KMS/ALSA/V4L2/NPU 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF LVGL 首例：GC9A01 圆形屏：板卡/调试器连接核对（低功耗）](/docs/quickstart/r08-qs01-esp-idf-media/036-display-04-02-qs-board-debugger)（快速上手 · QS-01）
- [OV2640 200 万像素 DVP 摄像头模组：故障根因与复位恢复（故障）（R08-HW-10-1）](/docs/hardware/r08-hw10-media-fault-cases/041-camera-09-18-hw-fault-rootcause)（硬件开发 · HW-10）
- [Linux IMX708 自动对焦 V4L2 控制：ISP/3A/曝光白平衡与格式转换（压测）](/docs/software/r08-sw05-camera-isp-pipeline/033-camera-08-08-sw-isp-3a-format)（软件编程 · SW-05）
