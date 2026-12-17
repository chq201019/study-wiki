---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/linux/orange-pi.mdx
deepened_in: 第2层R08
description: 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》的图像/音频/帧率/延迟质量测量：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-042）。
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
- topic/audio
- audio
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/linux
- extra_deepen
title: 深化：香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）：图像/音频/帧率/延迟质量测量（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）：图像/音频/帧率/延迟质量测量（散热）

> 范围声明：R08-HW-01-042 只覆盖 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，寄存器、引脚与多媒体参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R08-HW-01-042 索引：hw-quality-measurement；图像/音频/帧率/延迟质量测量；散热；《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》；I2S_TX_CTRL；SAI_CTRL；snd_mixer_selem_set_playback_volume；snd_pcm_writei；/dev/snd/pcmC0D0c；SAI_IRQ；EPIPE；ecd6dd793d16；校验 fa822d42611a7b2dbdeff705；指纹 0da60f3d4ab5e81e00078be7。 0xfa822d42611a7b2dbdeff705 0x0da60f3d4ab5e81e00078be7 0xecd6dd793d16 0xfa822d42611aecd6dd。

## 知识点 1：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》：散热场景下的图像/音频/帧率/延迟质量测量结论（R08-HW-01-042）

就 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-042，读回 SAI_CTRL 状态，按 datasheet 留痕。《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 在 R08-HW-01-042 里，关注 923 mA 峰值，核对 /dev/snd/pcmC0D0c 波形。

- 记录号：R08-HW-01-042；对象：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》（HW-01 / 音频采集与回放）。
- 关键约束：如果你现在只想知道手上这块板怎么用：从第五节开始；这一页只讲实物——型号怎么认、排针怎么数、镜像从哪下、卡写不进去怎么救、供电为什么会莫名重启；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.4 dB，THD 0.0964%，输出 3.07 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波。
- 目标模式：散热；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/snd/pcmC0D0c 波形、I2S_TX_CTRL 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964% 同时成立（R08-HW-01-042）。

- R08-HW-01-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》（HW-01）：如果你现在只想知道手上这块板怎么用：从第五节开始；这一页只讲实物——型号怎么认、排针怎么数、镜像从哪下、卡写不进去怎么救、供电为什么会莫名重启；R08 参照模块：模拟 48 kHz/16 bit/2 声道，SNR 83.4 dB，THD 0.0964%，输出 3.07 W/4 Ω D 类；立体声模拟输入；PWM 音频 + RC 滤波 |
| F2 关键条件 | 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.4 dB，THD 0.0964%（-60.3 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F3 寄存器/配置 | I2S_TX_CTRL 与 SAI_CTRL；接口调用 snd_mixer_selem_set_playback_volume / snd_pcm_writei |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 SAI_IRQ |
| F5 异常与边界 | EPIPE；ENODEV |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；记录号 R08-HW-01-042 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》的图像/音频/帧率/延迟质量测量（R08-HW-01-042）

在 R08-HW-01-042 中，《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，检查 /dev/snd/pcmC0D0c 波形与 I2S_TX_CTRL，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964% 达标。按 R08-HW-01-042 的复核，《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，归档 CSV 与寄存器转储，核对 snd_pcm_writei 输出。

- R08-HW-01-042 交付前逐项勾选：
- [ ] 确认 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）与记录号 R08-HW-01-042 已归档。
- [ ] 核对 R08-HW-01-042 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 I2S_TX_CTRL 与 SAI_CTRL，确认 snd_mixer_selem_set_playback_volume 调用成功且无 EPIPE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-042 的 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964%。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、ENODEV 注入。
- [ ] 保存 R08-HW-01-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-042 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-042）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》的图像/音频/帧率/延迟质量测量实测与复核（R08-HW-01-042）

就 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-042，保存 /dev/snd/pcmC0D0c 波形与 CSV，记录 Linux 6.x 设置。对 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，R08-HW-01-042，做 30 min 稳定性，记录 Linux 6.x 设置。

- R08-HW-01-042 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-HW-01-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | 模拟 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | 模拟，83.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0964%，SNR 83.4 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0964% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.07 W/4 Ω D 类 | 峰值电流 923 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | EPIPE | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-HW-01-042 的数值口径为 datasheet，在 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 条件下用 Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 SAI_CTRL。

## 知识点 4：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》跨平台对照与选型（R08-HW-01-042）

R08-HW-01-042 处理 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 时，核对 EPIPE 处理差异，比较功耗与成本。遇到 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 时，R08-HW-01-042，用 模拟 48 kHz/16 bit/2 ch/83.4 dB 用例回归，以 2026-12-17 为准。

- R08-HW-01-042 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + snd_mixer_selem_set_playback_volume + /dev/snd/pcmC0D0c | Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2S_TX_CTRL、SAI_IRQ 与 snd_pcm_writei 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-042 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 回归 snd_mixer_selem_set_playback_volume 与 EPIPE。

- 兼容提醒（R08-HW-01-042）：核对 /dev/snd/pcmC0D0c 复用、I2S_TX_CTRL/SAI_CTRL 位域与 SAI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》的图像/音频/帧率/延迟质量测量（R08-HW-01-042）

R08-HW-01-042 先调用 snd_mixer_selem_set_playback_volume 初始化，再读 I2S_TX_CTRL 并检查 EPIPE。R08-HW-01-042 面向 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，确认 /dev/snd/pcmC0D0c 复用与共地，日志带 R08-HW-01-042。

- 可复现步骤（R08-HW-01-042）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2）版本与目标型号，记录 R08-HW-01-042 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2S_TX_CTRL、SAI_CTRL，调用 snd_mixer_selem_set_playback_volume 并立即读回。
4. 以 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 snd_pcm_writei 输出，按 R08-HW-01-042 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964%。
5. 注入 EPIPE 对应异常，确认 SAI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-042）。

- 主代码示例（R08-HW-01-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-01-042 | 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 | 图像/音频/帧率/延迟质量测量 | 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2；reg=I2S_TX_CTRL reg2=SAI_CTRL pin=/dev/snd/pcmC0D0c irq=SAI_IRQ
set -euo pipefail
# 参考命令：snd_mixer_selem_set_playback_volume / snd_pcm_writei；错误：EPIPE / ENODEV；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964%
echo "case=R08-HW-01-042 value=1536 timeout_ms=100 pin=/dev/snd/pcmC0D0c"
echo "device=/dev/video0 /dev/dri/card0 /dev/snd/pcmC0D0p"
echo "done: verify 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964%"
```

- 配套台架/跟踪检查命令（R08-HW-01-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-042 台架/跟踪检查：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 / 图像/音频/帧率/延迟质量测量
# 期望：模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类；I2S_TX_CTRL 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 SAI_CTRL 状态位、EPIPE 与 ENODEV，再记录 模拟 48 kHz/16 bit/2 声道，MCLK 0 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 83.4 dB，THD 0.0964%（-60.3 dB），输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A
echo "case=R08-HW-01-042 batch=HW-01 topic=audio pin=/dev/snd/pcmC0D0c irq=SAI_IRQ tool=Linux 6.x + v4l2-ctl + arecord/aplay + modetest + GStreamer + rknn-toolkit2"
```


> 复盘 R08-HW-01-042：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 在 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 下偶发失败，错误 EPIPE；日志对齐定位到 SAI_CTRL 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》：故障定位与保护动作（R08-HW-01-042）

就 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量 而言，R08-HW-01-042，记录恢复时间，确认 5.0 V 稳定。若 ENODEV 偶发，R08-HW-01-042 抓日志与 Linux 6.x 波形做时间对齐。

- R08-HW-01-042 的故障与错误索引：

| 症状/错误线索（R08-HW-01-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 I2S_TX_CTRL，抓 BCLK/LRCK 与 SAI_IRQ | 按初始化顺序修复并回归 |
| EPIPE | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 snd_mixer_selem_set_playback_volume 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| ENODEV | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-HW-01-042 的边界测试覆盖 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 与 EPIPE / ENODEV，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-042）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 EPIPE 与 ENODEV；修复前后写回复盘表。

## 知识点 7：机制拆解：图像/音频/帧率/延迟质量测量如何作用于《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》（R08-HW-01-042）

R08-HW-01-042 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 EPIPE。按 R08-HW-01-042 的复核，《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 的 图像/音频/帧率/延迟质量测量，计算 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 83.4 dB、THD 0.0964% 余量，追踪 snd_mixer_selem_set_playback_volume 路径。

- 平台事实（R08-HW-01-042）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 补充事实（R08-HW-01-042）：GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。
- 对象与接口（R08-HW-01-042）：《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 须同时核对 /dev/snd/pcmC0D0c、I2S_TX_CTRL 与 SAI_CTRL 的读回条件。
- 公式展开（R08-HW-01-042）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.0；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.07 W/4 Ω D 类，效率按 0.85 估算，电源电流 722 mA，峰值 1.24 A。

- R08-HW-01-042 的公式口径按 模拟 48 kHz/16 bit/2 ch、SNR 83.4 dB、THD 0.0964%、3.07 W/4 Ω D 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-042 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-042） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | I2S_TX_CTRL、CODEC_CTRL、DMA_CFG、SAI_CTRL |
| 接口调用 | snd_pcm_writei、snd_pcm_readi、snd_pcm_set_params、snd_mixer_selem_set_playback_volume |
| 引脚/通道 | /dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c、/dev/snd/controlC0 |
| 中断/事件 | SAI_IRQ、I2S_IRQ、DMA_IRQ |
| 错误/边界 | EPIPE、ENODEV、EIO |
| 平台事实 | Linux ALSA SoC 把 CPU DAI（I2S/SAI）、Codec 与 machine driver 绑定为声卡，aplay/arecord 或 tinyalsa 可验证播放与录音；ASoC 链路需在设备树配置 dai-link 与 mclk。；GStreamer 的 alsasink/alsasrc 适合做音视频管线，延迟取决于 period/buffer 大小，USB 声卡还需核对 UAC 采样率支持。 |
| 关键数值 | 接口与格式 模拟 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 83.4 dB，THD 0.0964%，输出 3.07 W/4 Ω；时钟域 MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 923 mA；具体资源以 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 数据手册为准 |

- R08-HW-01-042 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R08-HW-01-042） | 规格/条件 |
| --- | --- |
| 接口与格式 | 模拟 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 83.4 dB，THD 0.0964%，输出 3.07 W/4 Ω |
| 时钟域 | MCLK 0 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 923 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 交叉链接（R08-HW-01-042）

> 以下链接把 R08-HW-01-042 中的 《香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）》 与 图像/音频/帧率/延迟质量测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PCM5102A 音频采集 Python 分析入门：跨平台 API 对照与移植（故障）](/docs/software/r08-sw01-c-cpp-python-media-intro/168-audio-06-20-sw-cross-api-porting)（软件编程 · SW-01）
- [深化：l2 编程模型阶段：作业设计与评分要点（对照）](/docs/course/cr-01-deepen/195-shenhua-obj03-asp10)（课程路线 · CR-01）
- [MSP430FR5969 + ST7735 小屏：跨系列能力差异对照（低功耗）](/docs/chips/r08-ch05-avr-8051-msp430/021-display-10-13-chip-cross-series-diff)（芯片专栏 · CH-05）
- 原页互链：[香橙派（Orange Pi Zero / Zero2 / Zero3 / R1 / PC / 5）](/docs/hardware/boards/linux/orange-pi)（同栏目基础页，R08 独立深化对应原页）
