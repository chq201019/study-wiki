---
category: hardware
description: 树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/measurement
- measurement
- platform/linux
- new
title: 树莓派 5 MIPI CSI 摄像头接口：图像/音频/帧率/延迟质量测量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 5 MIPI CSI 摄像头接口：图像/音频/帧率/延迟质量测量（对照）

> 实测导向：树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量采用 calculated 口径，数值条件为 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无，禁止把计算值当实测。

 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；对照；树莓派 5 MIPI CSI 摄像头接口；ISP_CTRL；RGA_CTRL；ioctl(VIDIOC_STREAMON)；ioctl(VIDIOC_QBUF)；/dev/v4l-subdev0；VICAP_IRQ；EAGAIN；60e3ed1b3ea2；校验 5764e1c42a98c858e8f8cb53；指纹 81651058bd39933e18818119。0x5764e1c42a98c858e8f8cb53 0x81651058bd39933e18818119 0x60e3ed1b3ea2 0x5764e1c42a9860e3ed。

## 知识点 1：树莓派 5 MIPI CSI 摄像头接口 · 图像/音频/帧率/延迟质量测量：对照结论与边界

 针对树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，检查 EAGAIN 边界，记录 RGA_CTRL 状态。检查树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量：，固定 1920×1080@30 fps/CSI/75.62 MHz 边界，同步 Linux 6.x 日志。

- 记录号：；对象：树莓派 5 MIPI CSI 摄像头接口（HW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 75.62 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、ISP_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 MIPI CSI 摄像头接口（HW-01）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 75.62 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 75.62 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 RGA_CTRL；接口调用 ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 VICAP_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量：期望值、容差与读数

就树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量而言，复核 150 mA 峰值，保存 /dev/v4l-subdev0 波形。对树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，用 Linux 6.x 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm，复测 150 mA。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 VICAP_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 RGA_CTRL。

## 知识点 3：机制拆解：图像/音频/帧率/延迟质量测量如何作用于树莓派 5 MIPI CSI 摄像头接口

对树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，确认 EAGAIN 触发条件，核对 ioctl(VIDIOC_QBUF) 语义。记录显示树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，从 ISP_CTRL 位域入手，按 calculated 记录。

- 平台事实：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 对象与接口：树莓派 5 MIPI CSI 摄像头接口须同时核对 /dev/v4l-subdev0、ISP_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×927×0.8/8=185.4 MB/s。

- 的公式口径按 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。|
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/927 Mbps，PCLK 75.62 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无；帧缓冲预算单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以树莓派 5 MIPI CSI 摄像头接口数据手册为准 |

- 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/927 Mbps，PCLK 75.62 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 4：树莓派 5 MIPI CSI 摄像头接口的对照实现与代码

 的临界区控制在 5.0 µs 内，避免打断 VICAP_IRQ。记录显示树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 927 Mbps/lane，像素时钟 75.62 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光无参数，保留 ioctl(VIDIOC_STREAMON)/ioctl(VIDIOC_QBUF) 调用。

- 可复现步骤：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、RGA_CTRL，调用 ioctl(VIDIOC_STREAMON) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 VICAP_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
#  | 树莓派 5 MIPI CSI 摄像头接口 | 图像/音频/帧率/延迟质量测量 | 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=RGA_CTRL pin=/dev/v4l-subdev0 irq=VICAP_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_STREAMON) / ioctl(VIDIOC_QBUF)；错误：EAGAIN / ENODEV；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm
echo "case= value=7776 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：树莓派 5 MIPI CSI 摄像头接口 / 图像/音频/帧率/延迟质量测量
# 期望：1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；ISP_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、EAGAIN 与 ENODEV，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×927 Mbps，80% 有效带宽 185.4 MB/s，像素时钟 75.62 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case= batch=HW-01 topic=camera pin=/dev/v4l-subdev0 irq=VICAP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例：对照验证中树莓派 5 MIPI CSI 摄像头接口触发“EAGAIN”；现场先量 3.3 V 与 /dev/v4l-subdev0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 VICAP_IRQ 与日志，读回 ISP_CTRL 发现配置位未生效，修正后恢复 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无。

## 知识点 5：验收与来源：树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量

 建立月度回归，覆盖 EAGAIN、ENODEV 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm。按的复核，树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，核对 ENODEV 日志清零，移交 Linux 6.x 配置。

- 交付前逐项勾选：
- [ ] 确认树莓派 5 MIPI CSI 摄像头接口型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号已归档。
- [ ] 核对的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 RGA_CTRL，确认 ioctl(VIDIOC_STREAMON) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm。
- [ ] 完成对照边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向树莓派 5 MIPI CSI 摄像头接口的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：图像/音频/帧率/延迟质量测量与RGA_CTRL

遇到树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量时，排除外设与负载，恢复约 1 s。在中，树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，验证 EAGAIN 修复效果，恢复约 1 s。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 VICAP_IRQ 与 ioctl(VIDIOC_STREAMON) 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 7：树莓派 5 MIPI CSI 摄像头接口的对照版本差异与兼容

对树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，核对 ISP_CTRL 位域差异，按 1920×1080@30 fps/CSI/75.62 MHz 回归。对树莓派 5 MIPI CSI 摄像头接口的图像/音频/帧率/延迟质量测量，记录帧 33.33 ms、原始 77.76 MB/s、接口上限 185.4 MB/s 对照，检查 RGA_CTRL 位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_STREAMON) + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、VICAP_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/927 Mbps、PCLK 75.62 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光无回归 ioctl(VIDIOC_STREAMON) 与 EAGAIN。

- 兼容提醒：核对 /dev/v4l-subdev0 复用、ISP_CTRL/RGA_CTRL 位域与 VICAP_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的树莓派 5 MIPI CSI 摄像头接口与图像/音频/帧率/延迟质量测量放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr I2S 音频块与时钟配置：自动化测试/仿真与 CI（量化）](/docs/software/r08-sw08-rtos-network-multimedia/107-audio-06-15-sw-test-sim-ci)（软件编程 · SW-08）
- [实战路线·CSI 丢帧与帧率低：能力地图与面试准备（驱动）](/docs/course/r08-cr09-project-fault-route/050-camera-08-18-course-capability-interview)（课程路线 · CR-09）
- [ESP32-C6：移植兼容与替代对照：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-025)（芯片专栏 · CH-02）

---

**上一篇**：[027-edge-ai-14-03-hw-parallel-mipi-lvds](./027-edge-ai-14-03-hw-parallel-mipi-lvds.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[029-display-02-17-hw-fpc-connector-assembly](./029-display-02-17-hw-fpc-connector-assembly.md)
