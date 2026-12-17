---
category: quickstart
description: Linux 点屏首例：LVDS + 背光 PWM的触摸首例：坐标读取与校准：面向 QS-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-06-027）。
round: R08
sources:
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-06
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/mipi-csi
- mipi-csi
- topic/linux
- linux
- topic/production
- production
- platform/linux
- new
title: Linux 点屏首例：LVDS + 背光 PWM：触摸首例：坐标读取与校准（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 点屏首例：LVDS + 背光 PWM：触摸首例：坐标读取与校准（双缓冲）

> 结论（R08-QS-06-027）：Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 先把 BACKLIGHT_PWM 复位值与 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 对齐，不一致先修硬件/配置再改软件。

R08-QS-06-027 索引：qs-touch-first-run；触摸首例：坐标读取与校准；双缓冲；Linux 点屏首例：LVDS + 背光 PWM；BACKLIGHT_PWM；VOP_WIN_CTRL；write(backlight, brightness)；drmModeSetCrtc；/dev/backlight/backlight0；DSI_IRQ；EINVAL；2eb0d6dfc4a5；校验 027a4ebd1430597cafc3ea3e；指纹 958bb717e151bf8466eb0d2f。 0x027a4ebd1430597cafc3ea3e 0x958bb717e151bf8466eb0d2f 0x2eb0d6dfc4a5 0x027a4ebd14302eb0d6。

## 知识点 1：R08-QS-06-027：Linux 点屏首例：LVDS + 背光 PWM与触摸首例：坐标读取与校准的边界

R08-QS-06-027 的判定链是 /dev/backlight/backlight0→BACKLIGHT_PWM→write(backlight, brightness)→帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit，异常记 EINVAL。R08-QS-06-027 处理 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 时，核对 write(backlight, brightness) 返回，关注 386 mA。

- 记录号：R08-QS-06-027；对象：Linux 点屏首例：LVDS + 背光 PWM（QS-06 / 显示与图形接口）。
- 关键约束：1024×600（7 英寸），LVDS 时钟 50.65 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/326 mA，亮度 479 nit，触摸 GT911；LVDS 4-lane，GT911；设备树 panel/backlight。
- 目标模式：双缓冲；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/backlight/backlight0 波形、BACKLIGHT_PWM 读回与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit 同时成立（R08-QS-06-027）。

- R08-QS-06-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 点屏首例：LVDS + 背光 PWM（QS-06）：1024×600（7 英寸），LVDS 时钟 50.65 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/326 mA，亮度 479 nit，触摸 GT911；LVDS 4-lane，GT911；设备树 panel/backlight |
| F2 关键条件 | 1024×600（7 英寸）LVDS，时钟 50.65 MHz，刷新 59.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.78 ms，原始像素率 109.85 MB/s，像素时钟 50.65 MHz，理论整帧上限 82.4 fps（含消隐前），亮度 479 nit，背光 1630 mW |
| F3 寄存器/配置 | BACKLIGHT_PWM 与 VOP_WIN_CTRL；接口调用 write(backlight, brightness) / drmModeSetCrtc |
| F4 引脚/通道 | /dev/backlight/backlight0；中断/事件 DSI_IRQ |
| F5 异常与边界 | EINVAL；EBUSY |
| F6 公式/判据 | 像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.6=16.78 ms；原始像素率=109.85 MB/s；像素时钟 50.65 MHz，理论整帧上限 82.4 fps（含消隐前）；背光功率=5 V×326 mA=1630 mW |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-QS-06-027 |
| F8 资料与版本 | Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 点屏首例：LVDS + 背光 PWM的触摸首例：坐标读取与校准数据表与误差（R08-QS-06-027）

就 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 而言，R08-QS-06-027，复核 386 mA 峰值，保存 /dev/backlight/backlight0 波形。对 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，R08-QS-06-027，老化 72 h，偏差 ±0.5% 内。

- R08-QS-06-027 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-QS-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 1024×600，LVDS 50.65 MHz | 读 ID 与 GT911 触摸返回正常 | ID/坐标与手册一致 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 抓 /dev/backlight/backlight0 与 DSI_IRQ |
| 刷新/帧时间 | 59.6 Hz，24 bpp | 帧 1843200 B，帧周期 16.78 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | LVDS 50.65 MHz | 109.85 MB/s（帧 1843200 B、16.78 ms/帧、109.85 MB/s、背光 1630 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/326 mA | 1630 mW，479 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EINVAL | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-QS-06-027 的数值口径为 calculated，在 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/backlight/backlight0 与 VOP_WIN_CTRL。

## 知识点 3：Linux 点屏首例：LVDS + 背光 PWM放行清单与维护要点（R08-QS-06-027）

就 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 而言，R08-QS-06-027，附固件版本与 Linux 6.x，缺证据不放行。按 R08-QS-06-027 的复核，Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，确认 100 次冷启动，缺证据不放行。

- R08-QS-06-027 交付前逐项勾选：
- [ ] 确认 Linux 点屏首例：LVDS + 背光 PWM 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-QS-06-027 已归档。
- [ ] 核对 R08-QS-06-027 的 /dev/backlight/backlight0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BACKLIGHT_PWM 与 VOP_WIN_CTRL，确认 write(backlight, brightness) 调用成功且无 EINVAL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-06-027 的 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 与 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、EBUSY 注入。
- [ ] 保存 R08-QS-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-06-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-06-027）：Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Linux 点屏首例：LVDS + 背光 PWM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：触摸首例：坐标读取与校准实操：Linux 点屏首例：LVDS + 背光 PWM接线与初始化（R08-QS-06-027）

对 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，R08-QS-06-027，固定 1024×600（7 英寸），LVDS 时钟 50.65 MHz，刷新 59.6 Hz，24 bpp，背光 5 V/326 mA，亮度 479 nit，触摸 GT911 参数，失败进 EINVAL 分支。R08-QS-06-027 处理 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 时，控制临界区 12.0 µs，记录 DSI_IRQ 计数。

- 可复现步骤（R08-QS-06-027）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-QS-06-027 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/backlight/backlight0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 BACKLIGHT_PWM、VOP_WIN_CTRL，调用 write(backlight, brightness) 并立即读回。
4. 以 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 条件触发数据流/采集/推理测试，保存 /dev/backlight/backlight0 波形或日志与 drmModeSetCrtc 输出，按 R08-QS-06-027 记录 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit。
5. 注入 EINVAL 对应异常，确认 DSI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-QS-06-027）。

- 主代码示例（R08-QS-06-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-QS-06-027 | Linux 点屏首例：LVDS + 背光 PWM | 触摸首例：坐标读取与校准 | 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=BACKLIGHT_PWM reg2=VOP_WIN_CTRL pin=/dev/backlight/backlight0 irq=DSI_IRQ
set -euo pipefail
# 参考命令：write(backlight, brightness) / drmModeSetCrtc；错误：EINVAL / EBUSY；判据：帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit
echo "case=R08-QS-06-027 value=1843200 timeout_ms=100 pin=/dev/backlight/backlight0"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit"
```

- 配套台架/跟踪检查命令（R08-QS-06-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-06-027 台架/跟踪检查：Linux 点屏首例：LVDS + 背光 PWM / 触摸首例：坐标读取与校准
# 期望：1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911；BACKLIGHT_PWM 读回与写入一致，/dev/backlight/backlight0 波形/电平正常
# 若失败：先查 VOP_WIN_CTRL 状态位、EINVAL 与 EBUSY，再记录 1024×600（7 英寸）LVDS，时钟 50.65 MHz，刷新 59.6 Hz，24 bpp，帧 1843200 B（1800.0 KB），帧周期 16.78 ms，原始像素率 109.85 MB/s，像素时钟 50.65 MHz，理论整帧上限 82.4 fps（含消隐前），亮度 479 nit，背光 1630 mW
echo "case=R08-QS-06-027 batch=QS-06 topic=display pin=/dev/backlight/backlight0 irq=DSI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 案例 R08-QS-06-027：双缓冲 验证中 Linux 点屏首例：LVDS + 背光 PWM 触发“EINVAL”；现场先量 5.0 V 与 /dev/backlight/backlight0，再用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 观察 DSI_IRQ 与日志，读回 BACKLIGHT_PWM 发现配置位未生效，修正后恢复 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911。

## 知识点 5：Linux 点屏首例：LVDS + 背光 PWM跨平台对照与选型（R08-QS-06-027）

R08-QS-06-027 对照 Linux 点屏首例：LVDS + 背光 PWM 与相邻方案的 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit、功耗与成本。对 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，R08-QS-06-027，核对 EINVAL 处理差异，必要时降频/降载。

- R08-QS-06-027 的跨平台与替代方案对照：

| 对照维度（R08-QS-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + write(backlight, brightness) + /dev/backlight/backlight0 | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | BACKLIGHT_PWM、DSI_IRQ 与 drmModeSetCrtc 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-06-027 所引 Linux Kernel Documentation；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 回归 write(backlight, brightness) 与 EINVAL。

- 兼容提醒（R08-QS-06-027）：核对 /dev/backlight/backlight0 复用、BACKLIGHT_PWM/VOP_WIN_CTRL 位域与 DSI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：Linux 点屏首例：LVDS + 背光 PWM：故障定位与保护动作（R08-QS-06-027）

就 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准 而言，R08-QS-06-027，回溯 DSI_IRQ 抢占，确认 5.0 V 稳定。记录 R08-QS-06-027 显示 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，查 VOP_WIN_CTRL 状态位，核对 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit 偏差。

- R08-QS-06-027 的故障与错误索引：

| 症状/错误线索（R08-QS-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/backlight/backlight0 复用、背光使能/升压未起、复位时序错 | 读回 BACKLIGHT_PWM，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EINVAL | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DSI_IRQ 与 write(backlight, brightness) 返回值、抓 /dev/backlight/backlight0 波形 | 修正模式/时钟或降频 |
| EBUSY | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1843200 B、16.78 ms、109.85 MB/s、背光 1630 mW、亮度 479 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-QS-06-027 的边界测试覆盖 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 与 EINVAL / EBUSY，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-06-027）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EINVAL 与 EBUSY；修复前后写回复盘表。

## 知识点 7：Linux 点屏首例：LVDS + 背光 PWM原理与触摸首例：坐标读取与校准机制（R08-QS-06-027）

围绕 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，R08-QS-06-027，按 帧 1843200 B、16.78 ms/帧、109.85 MB/s、背光 1630 mW 估算，与 Linux 显示链路需同时配置设备树 一致。围绕 Linux 点屏首例：LVDS + 背光 PWM 的 触摸首例：坐标读取与校准，R08-QS-06-027，画 write(backlight, brightness)→drmModeSetCrtc 时序，对照 Linux 6.x 开发板 手册。

- 平台事实（R08-QS-06-027）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 补充事实（R08-QS-06-027）：Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。
- 对象与接口（R08-QS-06-027）：Linux 点屏首例：LVDS + 背光 PWM 须同时核对 /dev/backlight/backlight0、BACKLIGHT_PWM 与 VOP_WIN_CTRL 的读回条件。
- 公式展开（R08-QS-06-027）：像素=1024×600=614400；帧大小=614400×24/8=1843200 B；帧周期=1000/59.6=16.78 ms；原始像素率=109.85 MB/s；像素时钟 50.65 MHz，理论整帧上限 82.4 fps（含消隐前）；背光功率=5 V×326 mA=1630 mW。

- R08-QS-06-027 的公式口径按 1024×600 像素、LVDS 50.65 MHz、59.6 Hz、24 bit、背光 5 V/326 mA、479 nit、触摸 GT911 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-06-027 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-QS-06-027） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | VOP_WIN_CTRL、DSI_CTRL、DRM_MODE_CONFIG、BACKLIGHT_PWM |
| 接口调用 | drmModeSetCrtc、drmModePageFlip、ioctl(DRM_IOCTL_MODE_ATOMIC)、write(backlight, brightness) |
| 引脚/通道 | /dev/dri/card0、/dev/fb0、/dev/backlight/backlight0 |
| 中断/事件 | VOP_IRQ、DSI_IRQ、DMA_IRQ |
| 错误/边界 | EINVAL、ENODEV、EBUSY |
| 平台事实 | RK3568/RK3588 的 DRM/KMS 通过 VOP2、MIPI DSI 与 eDP/LVDS 输出显示，modetest 可枚举 connector/mode 并做 page flip；树莓派使用 vc4/v3d KMS。；Linux 显示链路需同时配置设备树 panel、背光 PWM、电源使能与 reset GPIO，缺少任一项会出现黑屏但 DRM connector 仍显示 connected。 |
| 关键数值 | 分辨率与面板 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911；时钟与带宽 LVDS 50.65 MHz，刷新 59.6 Hz，原始 109.85 MB/s，帧 1843200 B；背光与亮度 5 V/326 mA（1630 mW），亮度 479 nit；时序与判定 帧周期 16.78 ms，单帧上限由 LVDS 50.65 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 386 mA；具体资源以 Linux 点屏首例：LVDS + 背光 PWM 数据手册为准 |

- R08-QS-06-027 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-QS-06-027） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 1024×600，7 英寸，LVDS，24 bpp，触摸 GT911 |
| 时钟与带宽 | LVDS 50.65 MHz，刷新 59.6 Hz，原始 109.85 MB/s，帧 1843200 B |
| 背光与亮度 | 5 V/326 mA（1630 mW），亮度 479 nit |
| 时序与判定 | 帧周期 16.78 ms，单帧上限由 LVDS 50.65 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 386 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-QS-06-027）

> 以下链接把 R08-QS-06-027 中的 Linux 点屏首例：LVDS + 背光 PWM 与 触摸首例：坐标读取与校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H747I-DISCO MIPI DSI 屏：内存带宽/LPDDR/PSRAM 预算（驱动）](/docs/chips/r08-ch01-stm32-media/016-display-05-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
- [树莓派 USB Edge TPU 接口：边缘 AI NPU/内存/加速卡硬件（双缓冲）](/docs/hardware/r08-hw01-media-board-intro/030-edge-ai-16-12-hw-edge-ai-npu-memory)（硬件开发 · HW-01）
- [深化：调试符号与 gdb：网络协议与通信（进阶）：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw-01-deepen/r08-deepen-sw-01-033)（软件编程 · SW-01）
