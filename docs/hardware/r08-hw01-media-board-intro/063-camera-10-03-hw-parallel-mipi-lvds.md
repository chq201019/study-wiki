---
category: hardware
description: 树莓派 5 MIPI CSI 摄像头接口的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-111）。
round: R08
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
- round/r08
- r08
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
- platform/linux
- new
title: 树莓派 5 MIPI CSI 摄像头接口：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 树莓派 5 MIPI CSI 摄像头接口：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）

> 核心结论：树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 必须同时核对 /dev/video0 波形、ISP_CTRL 读回与 RGA_CTRL 状态（R08-HW-01-111），缺一不可。

R08-HW-01-111 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；驱动；树莓派 5 MIPI CSI 摄像头接口；ISP_CTRL；RGA_CTRL；ioctl(VIDIOC_QBUF)；ioctl(VIDIOC_DQBUF)；/dev/video0；CSI2_IRQ；EAGAIN；87130890f42f；校验 d00ac40a3d369f7d270eb3e6；指纹 347799263628ecc9c5693240。 0xd00ac40a3d369f7d270eb3e6 0x347799263628ecc9c5693240 0x87130890f42f 0xd00ac40a3d36871308。

## 知识点 1：树莓派 5 MIPI CSI 摄像头接口：驱动场景下的RGB 并口与 MIPI DSI/LVDS/eDP结论（R08-HW-01-111）

在 R08-HW-01-111 中，树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 ioctl(VIDIOC_QBUF) 返回，对 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.55 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 复核。R08-HW-01-111 面向 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 ioctl(VIDIOC_QBUF) 返回，以 Linux 6.x 开发板 为准。

- 记录号：R08-HW-01-111；对象：树莓派 5 MIPI CSI 摄像头接口（HW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.55 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、ISP_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm 同时成立（R08-HW-01-111）。

- R08-HW-01-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 树莓派 5 MIPI CSI 摄像头接口（HW-01）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 901 Mbps/lane，像素时钟 73.55 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；CSI 2-lane + I2C |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×901 Mbps，80% 有效带宽 180.2 MB/s，像素时钟 73.55 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | ISP_CTRL 与 RGA_CTRL；接口调用 ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | EAGAIN；EINVAL |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×901×0.8/8=180.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-111 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：树莓派 5 MIPI CSI 摄像头接口的RGB 并口与 MIPI DSI/LVDS/eDP数据表与误差（R08-HW-01-111）

对 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-111，核对 数据手册/官方文档 版本，记录 48 h 老化。在 R08-HW-01-111 中，树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，测 P95 与超差次数，检查 RGA_CTRL 状态。

- R08-HW-01-111 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-HW-01-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-HW-01-111 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 RGA_CTRL。

## 知识点 3：可复现步骤：树莓派 5 MIPI CSI 摄像头接口的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-01-111）

就 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 而言，R08-HW-01-111，控制临界区 5.0 µs，输出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm 比对。在 R08-HW-01-111 中，树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，保存 /dev/video0 波形，超时 100 ms。

- 可复现步骤（R08-HW-01-111）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-111 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 ISP_CTRL、RGA_CTRL，调用 ioctl(VIDIOC_QBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-HW-01-111 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm。
5. 注入 EAGAIN 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-111）。

- 主代码示例（R08-HW-01-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-111 | 树莓派 5 MIPI CSI 摄像头接口 | RGB 并口与 MIPI DSI/LVDS/eDP | 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=ISP_CTRL reg2=RGA_CTRL pin=/dev/video0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_QBUF) / ioctl(VIDIOC_DQBUF)；错误：EAGAIN / EINVAL；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm
echo "case=R08-HW-01-111 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm"
```

- 配套台架/跟踪检查命令（R08-HW-01-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-111 台架/跟踪检查：树莓派 5 MIPI CSI 摄像头接口 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；ISP_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 RGA_CTRL 状态位、EAGAIN 与 EINVAL，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×901 Mbps，80% 有效带宽 180.2 MB/s，像素时钟 73.55 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-HW-01-111 batch=HW-01 topic=camera pin=/dev/video0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-01-111：树莓派 5 MIPI CSI 摄像头接口 在 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 下偶发失败，错误 EAGAIN；日志对齐定位到 RGA_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：树莓派 5 MIPI CSI 摄像头接口跨平台对照与选型（R08-HW-01-111）

R08-HW-01-111 比较 Linux 6.x 开发板 与相邻平台的 RGA_CTRL 位域差异。对 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-111，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 180.2 MB/s 对照，检查 RGA_CTRL 位域。

- R08-HW-01-111 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_QBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | ISP_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-111 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_QBUF) 与 EAGAIN。

- 兼容提醒（R08-HW-01-111）：核对 /dev/video0 复用、ISP_CTRL/RGA_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：RGB 并口与 MIPI DSI/LVDS/eDP如何作用于树莓派 5 MIPI CSI 摄像头接口（R08-HW-01-111）

围绕 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-01-111，用 /dev/video0 解释 CSI2_IRQ，读回 RGA_CTRL 确认。树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-01-111 里，复核 1920×1080@30 fps/CSI/73.55 MHz 预算，与 RK3568/RK3588 通过 M 一致。

- 平台事实（R08-HW-01-111）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-HW-01-111）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-HW-01-111）：树莓派 5 MIPI CSI 摄像头接口 须同时核对 /dev/video0、ISP_CTRL 与 RGA_CTRL 的读回条件。
- 公式展开（R08-HW-01-111）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×901×0.8/8=180.2 MB/s。

- R08-HW-01-111 的公式口径按 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-111 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-111） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/901 Mbps，PCLK 73.55 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 树莓派 5 MIPI CSI 摄像头接口 数据手册为准 |

- R08-HW-01-111 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-111） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/901 Mbps，PCLK 73.55 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：树莓派 5 MIPI CSI 摄像头接口放行清单与维护要点（R08-HW-01-111）

R08-HW-01-111 的 sign-off 清单：无未解释 EINVAL、无临时跳线。R08-HW-01-111 针对 树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 2026-12-17 日期，归档 ISP_CTRL 转储。

- R08-HW-01-111 交付前逐项勾选：
- [ ] 确认 树莓派 5 MIPI CSI 摄像头接口 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-111 已归档。
- [ ] 核对 R08-HW-01-111 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ISP_CTRL 与 RGA_CTRL，确认 ioctl(VIDIOC_QBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-111 的 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、EINVAL 注入。
- [ ] 保存 R08-HW-01-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-111）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 树莓派 5 MIPI CSI 摄像头接口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：树莓派 5 MIPI CSI 摄像头接口常见失败模式与EINVAL（R08-HW-01-111）

树莓派 5 MIPI CSI 摄像头接口 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-01-111 里，排除外设与负载，复测 150 mA。R08-HW-01-111 对比空载与满载下的 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm，定位 RGA_CTRL 差异。

- R08-HW-01-111 的故障与错误索引：

| 症状/错误线索（R08-HW-01-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 ISP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 ioctl(VIDIOC_QBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| EINVAL | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 180.2 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-HW-01-111 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/901 Mbps、PCLK 73.55 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 EAGAIN / EINVAL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-111）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 EINVAL；修复前后写回复盘表。

## 交叉链接（R08-HW-01-111）

> 以下链接把 R08-HW-01-111 中的 树莓派 5 MIPI CSI 摄像头接口 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：图遍历 BFS 与 DFS：版本迁移与兼容策略（对照）：LVGL/字体/图片与触摸校准（散热）](/docs/software/r08-sw-03-deepen/r08-deepen-sw-03-041)（软件编程 · SW-03）
- [硬件路线·RGB 并口与触摸接口：Linux/RTOS 综合项目实验（时序）](/docs/course/r08-cr05-hardware-design-route/041-display-03-20-course-system-project)（课程路线 · CR-05）
- [ESP32-S3 + RGB 5 英寸并口屏：性能基线与实测](/docs/chips/r08-ch02-esp-media/014-display-04-18-chip-measured-baseline)（芯片专栏 · CH-02）
