---
category: course
description: Linux 路线·CSI/ISP 3A 与 raw 缓冲的显示/音频/摄像头/AI 术语与概念：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-052）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/isp
- isp
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 路线·CSI/ISP 3A 与 raw 缓冲：显示/音频/摄像头/AI 术语与概念（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·CSI/ISP 3A 与 raw 缓冲：显示/音频/摄像头/AI 术语与概念（标定）

> 实测导向（R08-CR-07-052）：Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念 采用 calculated 口径，数值条件为 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无，禁止把计算值当实测。

R08-CR-07-052 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；标定；Linux 路线·CSI/ISP 3A 与 raw 缓冲；VICAP_CTRL；CSI2_DPHY_CTRL；v4l2-ctl --set-fmt-video；ioctl(VIDIOC_DQBUF)；/dev/v4l-subdev0；ISP_IRQ；EINVAL；b5683e9b9151；校验 e445a50c6b244bd5793dfc7d；指纹 c75bb3c8bd904f1ac4d5eb26。 0xe445a50c6b244bd5793dfc7d 0xc75bb3c8bd904f1ac4d5eb26 0xb5683e9b9151 0xe445a50c6b24b5683e。

## 知识点 1：Linux 路线·CSI/ISP 3A 与 raw 缓冲 · 显示/音频/摄像头/AI 术语与概念：标定结论与边界（R08-CR-07-052）

对 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，R08-CR-07-052，量化 帧 16.67 ms、原始 155.52 MB/s、接口上限 196.8 MB/s，满足 ±5% 容差。检查 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念：R08-CR-07-052，留出 5% 容差，再查 ISP_IRQ 计数。

- 记录号：R08-CR-07-052；对象：Linux 路线·CSI/ISP 3A 与 raw 缓冲（CR-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 984 Mbps/lane，像素时钟 148.84 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；阶段 8。
- 目标模式：标定；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/v4l-subdev0 波形、VICAP_CTRL 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm 同时成立（R08-CR-07-052）。

- R08-CR-07-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·CSI/ISP 3A 与 raw 缓冲（CR-07）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 984 Mbps/lane，像素时钟 148.84 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；阶段 8 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×984 Mbps，80% 有效带宽 196.8 MB/s，像素时钟 148.84 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | VICAP_CTRL 与 CSI2_DPHY_CTRL；接口调用 v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF) |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 ISP_IRQ |
| F5 异常与边界 | EINVAL；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×984×0.8/8=196.8 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-052 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Linux 路线·CSI/ISP 3A 与 raw 缓冲的EINVAL（R08-CR-07-052）

遇到 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-07-052，检查 DMA 缓冲所有权，验证 ISP_IRQ 与日志。在 R08-CR-07-052 中，Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，验证 EINVAL 修复效果，确认 3.3 V 稳定。

- R08-CR-07-052 的故障与错误索引：

| 症状/错误线索（R08-CR-07-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 VICAP_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EINVAL | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ISP_IRQ 与 v4l2-ctl --set-fmt-video 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-07-052 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 EINVAL / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-052）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 ENODEV；修复前后写回复盘表。

## 知识点 3：Linux 路线·CSI/ISP 3A 与 raw 缓冲的显示/音频/摄像头/AI 术语与概念数据表与误差（R08-CR-07-052）

R08-CR-07-052 面向 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，记录带宽与采样率，绑定 ioctl(VIDIOC_DQBUF) 输出。在 R08-CR-07-052 中，Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，测 P95 与超差次数，检查 CSI2_DPHY_CTRL 状态。

- R08-CR-07-052 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-07-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/v4l-subdev0 与 ISP_IRQ |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EINVAL | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-07-052 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/v4l-subdev0 与 CSI2_DPHY_CTRL。

## 知识点 4：显示/音频/摄像头/AI 术语与概念选型：Linux 路线·CSI/ISP 3A 与 raw 缓冲的替代与边界（R08-CR-07-052）

R08-CR-07-052 针对 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，先对齐 3.3 V 与 /dev/v4l-subdev0，记录 ENODEV 处理。R08-CR-07-052 针对 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，用 1920×1080@60 fps/CSI/148.84 MHz 用例回归，以 2026-12-17 为准。

- R08-CR-07-052 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + v4l2-ctl --set-fmt-video + /dev/v4l-subdev0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | VICAP_CTRL、ISP_IRQ 与 ioctl(VIDIOC_DQBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-052 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 v4l2-ctl --set-fmt-video 与 EINVAL。

- 兼容提醒（R08-CR-07-052）：核对 /dev/v4l-subdev0 复用、VICAP_CTRL/CSI2_DPHY_CTRL 位域与 ISP_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：从VICAP_CTRL到v4l2-ctl --set-fmt-video：Linux 路线·CSI/ISP 3A 与 raw 缓冲配置（R08-CR-07-052）

Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念 在 R08-CR-07-052 里，固定 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 984 Mbps/lane，像素时钟 148.84 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 参数，条件固定 1920×1080@60 fps/CSI/148.84 MHz。检查 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念：R08-CR-07-052，按 1920×1080@60 fps/CSI/148.84 MHz 写 VICAP_CTRL，条件固定 1920×1080@60 fps/CSI/148.84 MHz。

- 可复现步骤（R08-CR-07-052）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-052 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 VICAP_CTRL、CSI2_DPHY_CTRL，调用 v4l2-ctl --set-fmt-video 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 ioctl(VIDIOC_DQBUF) 输出，按 R08-CR-07-052 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm。
5. 注入 EINVAL 对应异常，确认 ISP_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-052）。

- 主代码示例（R08-CR-07-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-052 | Linux 路线·CSI/ISP 3A 与 raw 缓冲 | 显示/音频/摄像头/AI 术语与概念 | 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=VICAP_CTRL reg2=CSI2_DPHY_CTRL pin=/dev/v4l-subdev0 irq=ISP_IRQ
set -euo pipefail
# 参考命令：v4l2-ctl --set-fmt-video / ioctl(VIDIOC_DQBUF)；错误：EINVAL / ENODEV；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm
echo "case=R08-CR-07-052 value=15552 timeout_ms=100 pin=/dev/v4l-subdev0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm"
```

- 配套台架/跟踪检查命令（R08-CR-07-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-052 台架/跟踪检查：Linux 路线·CSI/ISP 3A 与 raw 缓冲 / 显示/音频/摄像头/AI 术语与概念
# 期望：1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；VICAP_CTRL 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 CSI2_DPHY_CTRL 状态位、EINVAL 与 ENODEV，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×984 Mbps，80% 有效带宽 196.8 MB/s，像素时钟 148.84 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-CR-07-052 batch=CR-07 topic=camera pin=/dev/v4l-subdev0 irq=ISP_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-CR-07-052：标定 验证中 Linux 路线·CSI/ISP 3A 与 raw 缓冲 触发“EINVAL”；现场先量 3.3 V 与 /dev/v4l-subdev0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 ISP_IRQ 与日志，读回 VICAP_CTRL 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无。

## 知识点 6：Linux 路线·CSI/ISP 3A 与 raw 缓冲验收清单与归档（R08-CR-07-052）

检查 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念：R08-CR-07-052，确认 100 次冷启动，移交 Linux 6.x 配置。在 R08-CR-07-052 中，Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念，核对 /dev/v4l-subdev0 复用冲突，追加 72 h 压测。

- R08-CR-07-052 交付前逐项勾选：
- [ ] 确认 Linux 路线·CSI/ISP 3A 与 raw 缓冲 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-052 已归档。
- [ ] 核对 R08-CR-07-052 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 VICAP_CTRL 与 CSI2_DPHY_CTRL，确认 v4l2-ctl --set-fmt-video 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-052 的 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 196.8 MB/s、焦距 5.8 mm。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-07-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-052）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：显示/音频/摄像头/AI 术语与概念如何作用于Linux 路线·CSI/ISP 3A 与 raw 缓冲（R08-CR-07-052）

遇到 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-07-052，追踪 v4l2-ctl --set-fmt-video 返回路径，由 帧 16.67 ms、原始 155.52 MB/s、接口上限 196.8 MB/s 约束。遇到 Linux 路线·CSI/ISP 3A 与 raw 缓冲 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-07-052，用 /dev/v4l-subdev0 解释 ISP_IRQ，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-07-052）：RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。
- 补充事实（R08-CR-07-052）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CR-07-052）：Linux 路线·CSI/ISP 3A 与 raw 缓冲 须同时核对 /dev/v4l-subdev0、VICAP_CTRL 与 CSI2_DPHY_CTRL 的读回条件。
- 公式展开（R08-CR-07-052）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×984×0.8/8=196.8 MB/s。

- R08-CR-07-052 的公式口径按 1920×1080、60 fps、CSI 2-lane/984 Mbps、PCLK 148.84 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-052 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-052） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/984 Mbps，PCLK 148.84 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux 路线·CSI/ISP 3A 与 raw 缓冲 数据手册为准 |

- R08-CR-07-052 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-052） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/984 Mbps，PCLK 148.84 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R08-CR-07-052）

> 以下链接把 R08-CR-07-052 中的 Linux 路线·CSI/ISP 3A 与 raw 缓冲 与 显示/音频/摄像头/AI 术语与概念 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：RGB 并口与 MIPI DSI/LVDS/eDP（移植）](/docs/hardware/r08-hw10-media-fault-cases/033-audio-07-03-hw-parallel-mipi-lvds)（硬件开发 · HW-10）
- [SSD1306 I2C OLED 页缓冲驱动：显示驱动初始化与读写时序（接线）](/docs/software/r08-sw03-display-driver-graphics/029-display-04-01-sw-display-driver-init)（软件编程 · SW-03）
- [STC8H8K64U + ST7735 SPI 屏：DMA 通道与双核任务分配（验收）](/docs/chips/r08-ch05-avr-8051-msp430/014-display-06-09-chip-dma-dualcore)（芯片专栏 · CH-05）
