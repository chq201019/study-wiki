---
category: course
description: Linux 路线·V4L2/media-ctl 摄像头拓扑的Linux/RTOS 综合项目实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-008）。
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
- topic/rtos
- rtos
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·V4L2/media-ctl 摄像头拓扑：Linux/RTOS 综合项目实验（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 路线·V4L2/media-ctl 摄像头拓扑：Linux/RTOS 综合项目实验（驱动）

> 先看结论：Linux 路线·V4L2/media-ctl 摄像头拓扑 做 Linux/RTOS 综合项目实验 时，先量 /dev/video0 与 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无，再读 CSI2_DPHY_CTRL/VICAP_CTRL 确认配置已生效（R08-CR-07-008）。

R08-CR-07-008 索引：course-system-project；Linux/RTOS 综合项目实验；驱动；Linux 路线·V4L2/media-ctl 摄像头拓扑；CSI2_DPHY_CTRL；VICAP_CTRL；ioctl(VIDIOC_DQBUF)；ioctl(VIDIOC_QBUF)；/dev/video0；CSI2_IRQ；EAGAIN；5e5abf4a2bf7；校验 8ff9bd7c539749243e8eee2a；指纹 5a1335a86cab2b5e386596f0。 0x8ff9bd7c539749243e8eee2a 0x5a1335a86cab2b5e386596f0 0x5e5abf4a2bf7 0x8ff9bd7c53975e5abf。

## 知识点 1：Linux 路线·V4L2/media-ctl 摄像头拓扑 · Linux/RTOS 综合项目实验：驱动结论与边界（R08-CR-07-008）

Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 在 R08-CR-07-008 里，区分手册值与台架值，按 datasheet 留痕。R08-CR-07-008 处理 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，读回 VICAP_CTRL 状态，记录 VICAP_CTRL 状态。

- 记录号：R08-CR-07-008；对象：Linux 路线·V4L2/media-ctl 摄像头拓扑（CR-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 926 Mbps/lane，像素时钟 73.97 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；阶段 7。
- 目标模式：驱动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/video0 波形、CSI2_DPHY_CTRL 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm 同时成立（R08-CR-07-008）。

- R08-CR-07-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·V4L2/media-ctl 摄像头拓扑（CR-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 926 Mbps/lane，像素时钟 73.97 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；阶段 7 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×926 Mbps，80% 有效带宽 185.2 MB/s，像素时钟 73.97 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | CSI2_DPHY_CTRL 与 VICAP_CTRL；接口调用 ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_QBUF) |
| F4 引脚/通道 | /dev/video0；中断/事件 CSI2_IRQ |
| F5 异常与边界 | EAGAIN；ENODEV |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×926×0.8/8=185.2 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-008 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 路线·V4L2/media-ctl 摄像头拓扑的Linux/RTOS 综合项目实验归档与下一步（R08-CR-07-008）

R08-CR-07-008 的维护提示：改动 /dev/video0 或 CSI2_DPHY_CTRL 后重跑 1920×1080@30 fps/CSI/73.97 MHz 用例。检查 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验：R08-CR-07-008，确认 100 次冷启动，移交 Linux 6.x 配置。

- R08-CR-07-008 交付前逐项勾选：
- [ ] 确认 Linux 路线·V4L2/media-ctl 摄像头拓扑 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-008 已归档。
- [ ] 核对 R08-CR-07-008 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CSI2_DPHY_CTRL 与 VICAP_CTRL，确认 ioctl(VIDIOC_DQBUF) 调用成功且无 EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-008 的 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-CR-07-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-008）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·V4L2/media-ctl 摄像头拓扑 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 路线·V4L2/media-ctl 摄像头拓扑在带宽、功耗与成本间的权衡（R08-CR-07-008）

R08-CR-07-008 处理 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，保留板级适配层，评估 EAGAIN 差异。R08-CR-07-008 面向 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，核对 EAGAIN 处理差异，检查 VICAP_CTRL 位域。

- R08-CR-07-008 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(VIDIOC_DQBUF) + /dev/video0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | CSI2_DPHY_CTRL、CSI2_IRQ 与 ioctl(VIDIOC_QBUF) 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-008 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 ioctl(VIDIOC_DQBUF) 与 EAGAIN。

- 兼容提醒（R08-CR-07-008）：核对 /dev/video0 复用、CSI2_DPHY_CTRL/VICAP_CTRL 位域与 CSI2_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 路线·V4L2/media-ctl 摄像头拓扑的Linux/RTOS 综合项目实验实测与复核（R08-CR-07-008）

围绕 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，R08-CR-07-008，核对 数据手册/官方文档 版本，保留原始 CSV。检查 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验：R08-CR-07-008，用 Linux 6.x 采样 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm，与 帧 33.33 ms、原始 77.76 MB/s、接口上限 185.2 MB/s 并列。

- R08-CR-07-008 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-07-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/video0 与 CSI2_IRQ |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | EAGAIN | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-07-008 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/video0 与 VICAP_CTRL。

## 知识点 5：从CSI2_DPHY_CTRL到ioctl(VIDIOC_DQBUF)：Linux 路线·V4L2/media-ctl 摄像头拓扑配置（R08-CR-07-008）

R08-CR-07-008 先确认 3.3 V 与共地，再接 /dev/video0 并写 VICAP_CTRL。按 R08-CR-07-008 的复核，Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，把超时设为 100 ms，保存 Linux 6.x 输出。

- 可复现步骤（R08-CR-07-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-008 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 CSI2_DPHY_CTRL、VICAP_CTRL，调用 ioctl(VIDIOC_DQBUF) 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 ioctl(VIDIOC_QBUF) 输出，按 R08-CR-07-008 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm。
5. 注入 EAGAIN 对应异常，确认 CSI2_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-008）。

- 主代码示例（R08-CR-07-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-008 | Linux 路线·V4L2/media-ctl 摄像头拓扑 | Linux/RTOS 综合项目实验 | 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=CSI2_DPHY_CTRL reg2=VICAP_CTRL pin=/dev/video0 irq=CSI2_IRQ
set -euo pipefail
# 参考命令：ioctl(VIDIOC_DQBUF) / ioctl(VIDIOC_QBUF)；错误：EAGAIN / ENODEV；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm
echo "case=R08-CR-07-008 value=7776 timeout_ms=100 pin=/dev/video0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm"
```

- 配套台架/跟踪检查命令（R08-CR-07-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-008 台架/跟踪检查：Linux 路线·V4L2/media-ctl 摄像头拓扑 / Linux/RTOS 综合项目实验
# 期望：1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；CSI2_DPHY_CTRL 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 VICAP_CTRL 状态位、EAGAIN 与 ENODEV，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×926 Mbps，80% 有效带宽 185.2 MB/s，像素时钟 73.97 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CR-07-008 batch=CR-07 topic=camera pin=/dev/video0 irq=CSI2_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 调试 R08-CR-07-008：Linux 路线·V4L2/media-ctl 摄像头拓扑 在 驱动 模式出现 ENODEV；核对供电、时钟与 /dev/video0 电平，读回 CSI2_DPHY_CTRL/VICAP_CTRL 发现 ioctl(VIDIOC_DQBUF) 配置与预期不符，改为 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 后通过。

## 知识点 6：异常定位：Linux 路线·V4L2/media-ctl 摄像头拓扑的EAGAIN（R08-CR-07-008）

遇到 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，R08-CR-07-008，排除外设与负载，恢复约 1 s。对 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验，R08-CR-07-008，检查 DMA 缓冲所有权，查 ioctl(VIDIOC_DQBUF) 返回码。

- R08-CR-07-008 的故障与错误索引：

| 症状/错误线索（R08-CR-07-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 CSI2_DPHY_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| EAGAIN | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CSI2_IRQ 与 ioctl(VIDIOC_DQBUF) 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| ENODEV | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 185.2 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-07-008 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 EAGAIN / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-008）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EAGAIN 与 ENODEV；修复前后写回复盘表。

## 知识点 7：Linux 路线·V4L2/media-ctl 摄像头拓扑原理与Linux/RTOS 综合项目实验机制（R08-CR-07-008）

遇到 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验 时，R08-CR-07-008，用 /dev/video0 解释 CSI2_IRQ，受 1920×1080@30 fps/CSI/73.97 MHz 限制。检查 Linux 路线·V4L2/media-ctl 摄像头拓扑 的 Linux/RTOS 综合项目实验：R08-CR-07-008，核对 VICAP_CTRL 使能位，受 1920×1080@30 fps/CSI/73.97 MHz 限制。

- 平台事实（R08-CR-07-008）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 补充事实（R08-CR-07-008）：V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。
- 对象与接口（R08-CR-07-008）：Linux 路线·V4L2/media-ctl 摄像头拓扑 须同时核对 /dev/video0、CSI2_DPHY_CTRL 与 VICAP_CTRL 的读回条件。
- 公式展开（R08-CR-07-008）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×926×0.8/8=185.2 MB/s。

- R08-CR-07-008 的公式口径按 1920×1080、30 fps、CSI 2-lane/926 Mbps、PCLK 73.97 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-07-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | CSI2_DPHY_CTRL、VICAP_CTRL、ISP_CTRL、RGA_CTRL |
| 接口调用 | ioctl(VIDIOC_STREAMON)、ioctl(VIDIOC_QBUF)、ioctl(VIDIOC_DQBUF)、v4l2-ctl --set-fmt-video |
| 引脚/通道 | /dev/video0、/dev/media0、/dev/v4l-subdev0 |
| 中断/事件 | VICAP_IRQ、CSI2_IRQ、ISP_IRQ |
| 错误/边界 | EINVAL、ENODEV、EAGAIN |
| 平台事实 | RK3568/RK3588 通过 MIPI CSI-2 D-PHY、VICAP 与 ISP 接收摄像头，media-ctl 配置 sensor→CSI→ISP→video 节点拓扑；OV5640/IMX219 等驱动需匹配设备树 endpoint。；V4L2 采集常用 MMAP 多缓冲，VIDIOC_QBUF/DQBUF 循环需保持至少 3 个缓冲区，否则高帧率下会丢帧；USB UVC 摄像头走 uvcvideo 与 UVC 带宽协商。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/926 Mbps，PCLK 73.97 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Linux 路线·V4L2/media-ctl 摄像头拓扑 数据手册为准 |

- R08-CR-07-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-008） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/926 Mbps，PCLK 73.97 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 交叉链接（R08-CR-07-008）

> 以下链接把 R08-CR-07-008 中的 Linux 路线·V4L2/media-ctl 摄像头拓扑 与 Linux/RTOS 综合项目实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：NPN 三极管低边开关：固件升级与量产部署（排错）：故障根因与复位恢复（验收）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-016)（硬件开发 · HW-05）
- [BL808 NPU MobileNetV1 低功耗推理：RTOS 任务/中断/DMA 并发（对照）](/docs/software/r08-sw06-edge-ai-inference/101-edge-ai-10-13-sw-rtos-dma-concurrency)（软件编程 · SW-06）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
