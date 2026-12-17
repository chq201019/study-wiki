---
category: course
description: Linux 路线·DRM/KMS MIPI DSI 点亮的接口接线与电平检查实验：面向 CR-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-07-023）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/mipi-csi
- mipi-csi
- topic/linux
- linux
- platform/linux
- new
title: Linux 路线·DRM/KMS MIPI DSI 点亮：接口接线与电平检查实验（移植）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 路线·DRM/KMS MIPI DSI 点亮：接口接线与电平检查实验（移植）

> 阅读提示：R08-CR-07-023 属于 课程路线 · CR-07「Linux 驱动路线之 DRM/KMS/ALSA/V4L2/IIO/媒体子系统：V4L2、ALSA SoC、DRM、GStreamer」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-CR-07-023 索引：course-wiring-level-lab；接口接线与电平检查实验；移植；Linux 路线·DRM/KMS MIPI DSI 点亮；BACKLIGHT_PWM；DSI_CTRL；ioctl(DRM_IOCTL_MODE_ATOMIC)；drmModeSetCrtc；/dev/fb0；DSI_IRQ；EINVAL；022ea1348e6f；校验 fb28f5bf3500c40be4ff72ab；指纹 e47fd6197d40454e4446cbdc。 0xfb28f5bf3500c40be4ff72ab 0xe47fd6197d40454e4446cbdc 0x022ea1348e6f 0xfb28f5bf3500022ea1。

## 知识点 1：R08-CR-07-023：Linux 路线·DRM/KMS MIPI DSI 点亮与接口接线与电平检查实验的边界

Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 在 R08-CR-07-023 中量化成 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit，并绑定 720×1280/MIPI DSI 56.37 MHz/58.2 Hz/24 bit。Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 在 R08-CR-07-023 里，核对 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回，绑定 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回。

- 记录号：R08-CR-07-023；对象：Linux 路线·DRM/KMS MIPI DSI 点亮（CR-07 / 显示与图形接口）。
- 关键约束：720×1280（5 英寸），MIPI DSI 时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，背光 3.3 V/212 mA，亮度 434 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1。
- 目标模式：移植；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/fb0 波形、BACKLIGHT_PWM 读回与 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit 同时成立（R08-CR-07-023）。

- R08-CR-07-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 路线·DRM/KMS MIPI DSI 点亮（CR-07）：720×1280（5 英寸），MIPI DSI 时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，背光 3.3 V/212 mA，亮度 434 nit，触摸 GT911；MIPI DSI 4-lane，GT911；阶段 1 |
| F2 关键条件 | 720×1280（5 英寸）MIPI DSI，时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.18 ms，原始像素率 160.91 MB/s，像素时钟 56.37 MHz，理论整帧上限 61.2 fps（含消隐前），亮度 434 nit，背光 700 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 DSI_CTRL；接口调用 ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/fb0；中断/事件 DSI_IRQ |
| F5 异常与边界 | EINVAL；EBUSY |
| F6 公式/判据 | 像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.2=17.18 ms；原始像素率=160.91 MB/s；像素时钟 56.37 MHz，理论整帧上限 61.2 fps（含消隐前）；背光功率=3.3 V×212 mA=700 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-CR-07-023 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 路线·DRM/KMS MIPI DSI 点亮接线、配置与代码（R08-CR-07-023）

Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 在 R08-CR-07-023 里，固定 720×1280（5 英寸），MIPI DSI 时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，背光 3.3 V/212 mA，亮度 434 nit，触摸 GT911 参数，条件固定 720×1280/MIPI DSI 56.37 MHz/58.2 Hz/24 bit。对 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验，R08-CR-07-023，控制临界区 8.0 µs，条件固定 720×1280/MIPI DSI 56.37 MHz/58.2 Hz/24 bit。

- 可复现步骤（R08-CR-07-023）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-CR-07-023 的 CR-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、DSI_CTRL，调用 ioctl(DRM_IOCTL_MODE_ATOMIC) 并立即读回。
4. 以 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 drmModeSetCrtc 输出，按 R08-CR-07-023 记录 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit。
5. 注入 EINVAL 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-07-023）。

- 主代码示例（R08-CR-07-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-07-023 | Linux 路线·DRM/KMS MIPI DSI 点亮 | 接口接线与电平检查实验 | 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=DSI_CTRL pin=/dev/fb0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：ioctl(DRM_IOCTL_MODE_ATOMIC) / drmModeSetCrtc；错误：EINVAL / EBUSY；判据：帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit
echo "case=R08-CR-07-023 value=2764800 timeout_ms=100 pin=/dev/fb0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit"
```

- 配套台架/跟踪检查命令（R08-CR-07-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-07-023 台架/跟踪检查：Linux 路线·DRM/KMS MIPI DSI 点亮 / 接口接线与电平检查实验
# 期望：720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911；BACKLIGHT_PWM 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 DSI_CTRL 状态位、EINVAL 与 EBUSY，再记录 720×1280（5 英寸）MIPI DSI，时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，帧 2764800 B（2700.0 KB），帧周期 17.18 ms，原始像素率 160.91 MB/s，像素时钟 56.37 MHz，理论整帧上限 61.2 fps（含消隐前），亮度 434 nit，背光 700 mW
echo "case=R08-CR-07-023 batch=CR-07 topic=display pin=/dev/fb0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 排障 R08-CR-07-023：Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 出现 EINVAL，复现条件 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911；保存 DSI_CTRL 状态与 /dev/fb0 波形后排除外围，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值被忽略，补错误检查后通过。

## 知识点 3：Linux 路线·DRM/KMS MIPI DSI 点亮常见失败模式与EBUSY（R08-CR-07-023）

R08-CR-07-023 记录恢复时间、DSI_IRQ 计数与 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit 前后差异。记录 R08-CR-07-023 显示 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验，对比空载与满载 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit，对照 Linux 6.x 开发板 勘误。

- R08-CR-07-023 的故障与错误索引：

| 症状/错误线索（R08-CR-07-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 ioctl(DRM_IOCTL_MODE_ATOMIC) 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CR-07-023 的边界测试覆盖 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 与 EINVAL / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-07-023）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EBUSY；修复前后写回复盘表。

## 知识点 4：Linux 路线·DRM/KMS MIPI DSI 点亮的移植台架与判据（R08-CR-07-023）

就 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 而言，R08-CR-07-023，对 3.3 V 做 ±0.5% 拉偏，检查 DSI_CTRL 状态。Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 在 R08-CR-07-023 里，用 Linux 6.x 采样 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit，在 25±2°C 采样。

- R08-CR-07-023 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CR-07-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 720×1280，MIPI DSI 56.37 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/fb0 与 DSI_IRQ |
| 刷新/帧时间 | 58.2 Hz，24 bpp | 帧 2764800 B，帧周期 17.18 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | MIPI DSI 56.37 MHz | 160.91 MB/s（帧 2764800 B、17.18 ms/帧、160.91 MB/s、背光 700 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/212 mA | 700 mW，434 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CR-07-023 的数值口径为 calculated，在 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/fb0 与 DSI_CTRL。

## 知识点 5：移植视角：接口接线与电平检查实验的另一种实现（R08-CR-07-023）

R08-CR-07-023 在带宽、功耗与成本间取舍，基准是 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit。按 R08-CR-07-023 的复核，Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验，按 720×1280（5 英寸），MIPI DSI 时钟 56.37 MHz，刷新 58.2 Hz，24 bpp，背光 3.3 V/212 mA，亮度 434 nit，触摸 GT911 判断选型，隔离 /dev/fb0 差异。

- R08-CR-07-023 的跨平台与替代方案对照：

| 对照维度（R08-CR-07-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ioctl(DRM_IOCTL_MODE_ATOMIC) + /dev/fb0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、DSI_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-07-023 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 回归 ioctl(DRM_IOCTL_MODE_ATOMIC) 与 EINVAL。

- 兼容提醒（R08-CR-07-023）：核对 /dev/fb0 复用、BACKLIGHT_PWM/DSI_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 路线·DRM/KMS MIPI DSI 点亮验收清单与归档（R08-CR-07-023）

R08-CR-07-023 面向 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验，建立 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit 月度回归，附 EINVAL 失败现场。遇到 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验 时，R08-CR-07-023，记录 72 h 长稳，完成 R08-CR-07-023 归档。

- R08-CR-07-023 交付前逐项勾选：
- [ ] 确认 Linux 路线·DRM/KMS MIPI DSI 点亮 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-CR-07-023 已归档。
- [ ] 核对 R08-CR-07-023 的 /dev/fb0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 DSI_CTRL，确认 ioctl(DRM_IOCTL_MODE_ATOMIC) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-07-023 的 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 与 帧 2764800 B、17.18 ms、160.91 MB/s、背光 700 mW、亮度 434 nit。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-CR-07-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-07-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-07-023）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Linux Kernel Documentation；寄存器、引脚、多媒体参数均为面向 Linux 路线·DRM/KMS MIPI DSI 点亮 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：接口接线与电平检查实验如何作用于Linux 路线·DRM/KMS MIPI DSI 点亮（R08-CR-07-023）

从 BACKLIGHT_PWM 位域看，R08-CR-07-023 把 接口接线与电平检查实验 归因于时钟、模式与 DSI_CTRL 使能。围绕 Linux 路线·DRM/KMS MIPI DSI 点亮 的 接口接线与电平检查实验，R08-CR-07-023，复核 720×1280/MIPI DSI 56.37 MHz/58.2 Hz/24 bit 预算，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-CR-07-023）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-CR-07-023）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-CR-07-023）：Linux 路线·DRM/KMS MIPI DSI 点亮 须同时核对 /dev/fb0、BACKLIGHT_PWM 与 DSI_CTRL 的读回条件。
- 公式展开（R08-CR-07-023）：像素=720×1280=921600；帧大小=921600×24/8=2764800 B；帧周期=1000/58.2=17.18 ms；原始像素率=160.91 MB/s；像素时钟 56.37 MHz，理论整帧上限 61.2 fps（含消隐前）；背光功率=3.3 V×212 mA=700 mW。

- R08-CR-07-023 的公式口径按 720×1280 像素、MIPI DSI 56.37 MHz、58.2 Hz、24 bit、背光 3.3 V/212 mA、434 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-07-023 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-07-023） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911；时钟与带宽 MIPI DSI 56.37 MHz，刷新 58.2 Hz，原始 160.91 MB/s，帧 2764800 B；背光与亮度 3.3 V/212 mA（700 mW），亮度 434 nit；时序与判定 帧周期 17.18 ms，单帧上限由 MIPI DSI 56.37 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 272 mA；具体资源以 Linux 路线·DRM/KMS MIPI DSI 点亮 数据手册为准 |

- R08-CR-07-023 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-CR-07-023） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 720×1280，5 英寸，MIPI DSI，24 bpp，触摸 GT911 |
| 时钟与带宽 | MIPI DSI 56.37 MHz，刷新 58.2 Hz，原始 160.91 MB/s，帧 2764800 B |
| 背光与亮度 | 3.3 V/212 mA（700 mW），亮度 434 nit |
| 时序与判定 | 帧周期 17.18 ms，单帧上限由 MIPI DSI 56.37 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 272 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-CR-07-023）

> 以下链接把 R08-CR-07-023 中的 Linux 路线·DRM/KMS MIPI DSI 点亮 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：地平面与回流：很多'干扰'其实是回流没走对：屏幕/功放/摄像头供电时序与散热（低功耗）](/docs/hardware/r08-hw-08-deepen/r08-deepen-hw-08-028)（硬件开发 · HW-08）
- [RK3568 RKNN C++ 推理入门：TFLite Micro/ONNX/NCNN 推理（接线）](/docs/software/r08-sw01-c-cpp-python-media-intro/166-edge-ai-12-09-sw-edge-inference-runtime)（软件编程 · SW-01）
- [nRF5340 Edge Impulse 关键词识别：寄存器位域与复位值（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/009-edge-ai-07-15-chip-register-bitfield)（芯片专栏 · CH-04）
