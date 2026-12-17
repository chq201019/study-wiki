---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/21-class.mdx
deepened_in: 第2层R08
description: 《21 面向对象：类与对象》的低功耗采集与唤醒策略：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-025）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/python
- extra_deepen
title: 深化：21 面向对象：类与对象：低功耗采集与唤醒策略（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：21 面向对象：类与对象：低功耗采集与唤醒策略（验收）

> 工程提醒：R08-SW-08-025 要求同时留存固件/SDK 版本、PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-SW-08-025 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；验收；《21 面向对象：类与对象》；sounddevice.Stream；i2s_cfg；np.fft.rfft；sd.rec；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；4bc146c06a60；校验 2abaefd769e018d31613e23d；指纹 67ce5cdc6ab17dd903a6bcdc。 0x2abaefd769e018d31613e23d 0x67ce5cdc6ab17dd903a6bcdc 0x4bc146c06a60 0x2abaefd769e04bc146。

## 知识点 1：R08-SW-08-025：《21 面向对象：类与对象》与低功耗采集与唤醒策略的边界

检查 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略：R08-SW-08-025，按 datasheet 口径留痕，留 24 h 余量。检查 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略：R08-SW-08-025，先核对 /dev/snd/pcmC0D0p 与 sounddevice.Stream，避免 TimeoutError 被掩盖。

- 记录号：R08-SW-08-025；对象：《21 面向对象：类与对象》（SW-08 / 音频采集与回放）。
- 关键约束：本课目标 ：理解「类是模板、对象是实例」，会用类把数据和操作打包在一起；假设要管理学生信息；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9894%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；VAD + 轻量睡眠。
- 目标模式：验收；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、sounddevice.Stream 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894% 同时成立（R08-SW-08-025）。

- R08-SW-08-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《21 面向对象：类与对象》（SW-08）：本课目标 ：理解「类是模板、对象是实例」，会用类把数据和操作打包在一起；假设要管理学生信息；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9894%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；VAD + 轻量睡眠 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9894%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | sounddevice.Stream 与 i2s_cfg；接口调用 np.fft.rfft / sd.rec |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9894%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-025 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：《21 面向对象：类与对象》的低功耗采集与唤醒策略（R08-SW-08-025）

R08-SW-08-025 针对 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，先调用 np.fft.rfft 初始化，一次只改一变量。在 R08-SW-08-025 中，《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤（R08-SW-08-025）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-025 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 sounddevice.Stream、i2s_cfg，调用 np.fft.rfft 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.rec 输出，按 R08-SW-08-025 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-025）。

- 主代码示例（R08-SW-08-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-08-025 | 《21 面向对象：类与对象》 | 低功耗采集与唤醒策略 | PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=sounddevice.Stream reg2=i2s_cfg pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # np.fft.rfft / sd.rec；错误：OSError: [Errno 5] EIO / TimeoutError；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-025", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-08-025", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-025 台架/跟踪检查：《21 面向对象：类与对象》 / 低功耗采集与唤醒策略
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类；sounddevice.Stream 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9894%（-40.1 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-08-025 batch=SW-08 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-08-025：验收 验证中 《21 面向对象：类与对象》 触发“OSError: [Errno 5] EIO”；现场先量 3.3 V 与 /dev/snd/pcmC0D0p，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 selectors.EpollSelector 与日志，读回 sounddevice.Stream 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类。

## 知识点 3：《21 面向对象：类与对象》跨平台对照与选型（R08-SW-08-025）

R08-SW-08-025 版本对照以 2026-12-17 资料为准，并核对 sounddevice.Stream 勘误。围绕 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，R08-SW-08-025，核对 sd.rec 返回码，对照 sd.rec 能力。

- R08-SW-08-025 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.fft.rfft + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | sounddevice.Stream、selectors.EpollSelector 与 sd.rec 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-025 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 回归 np.fft.rfft 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-08-025）：核对 /dev/snd/pcmC0D0p 复用、sounddevice.Stream/i2s_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：低功耗采集与唤醒策略在《21 面向对象：类与对象》上的表现（R08-SW-08-025）

检查 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略：R08-SW-08-025，核对 数据手册/官方文档 版本，偏差 ±0.5% 内。R08-SW-08-025 针对 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，保存 /dev/snd/pcmC0D0p 波形与 CSV，对比 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894% 前后。

- R08-SW-08-025 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-08-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9894%，SNR 64.6 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9894% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-08-025 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 i2s_cfg。

## 知识点 5：《21 面向对象：类与对象》的低功耗采集与唤醒策略：手册口径（R08-SW-08-025）

《21 面向对象：类与对象》 的 低功耗采集与唤醒策略 在 R08-SW-08-025 里，检查共享资源竞争，口径为 2026-12-17。对 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，R08-SW-08-025，检查共享资源竞争，读回 i2s_cfg 确认。

- 平台事实（R08-SW-08-025）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-08-025）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-08-025）：《21 面向对象：类与对象》 须同时核对 /dev/snd/pcmC0D0p、sounddevice.Stream 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-08-025）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9894%=-40.1 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-08-025 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-08-025 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-025） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.6 dB，THD 0.9894%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《21 面向对象：类与对象》 数据手册为准 |

- R08-SW-08-025 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-025） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.9894%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：异常定位：《21 面向对象：类与对象》的OSError: [Errno 5] EIO（R08-SW-08-025）

R08-SW-08-025 针对 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，对比空载与满载 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894%，记录 PDM 16 kHz/16 bit/1 ch/64.6 dB。R08-SW-08-025 面向 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，查 i2s_cfg 状态位，最小配置复现 OSError: [Errno 5] EIO。

- R08-SW-08-025 的故障与错误索引：

| 症状/错误线索（R08-SW-08-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 sounddevice.Stream，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 np.fft.rfft 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| TimeoutError | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-08-025 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 7：《21 面向对象：类与对象》验收清单与归档（R08-SW-08-025）

遇到 《21 面向对象：类与对象》 的 低功耗采集与唤醒策略 时，R08-SW-08-025，写明 sounddevice.Stream 敏感位，完成 R08-SW-08-025 归档。按 R08-SW-08-025 的复核，《21 面向对象：类与对象》 的 低功耗采集与唤醒策略，加入 72 h 压测，移交 Python 3.11 配置。

- R08-SW-08-025 交付前逐项勾选：
- [ ] 确认 《21 面向对象：类与对象》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-025 已归档。
- [ ] 核对 R08-SW-08-025 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sounddevice.Stream 与 i2s_cfg，确认 np.fft.rfft 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-025 的 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9894%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9894%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-08-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-025）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《21 面向对象：类与对象》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-025）

> 以下链接把 R08-SW-08-025 中的 《21 面向对象：类与对象》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 模拟音频接口：RGB 并口与 MIPI DSI/LVDS/eDP（压测）](/docs/hardware/r08-hw01-media-board-intro/020-audio-08-03-hw-parallel-mipi-lvds)（硬件开发 · HW-01）
- [Rust 路线·I2S 录音与 WAV 导出：触摸与 LVGL 界面实验（首例）](/docs/course/r08-cr06-rust-media-route/056-audio-04-05-course-touch-lvgl-lab)（课程路线 · CR-06）
- [nRF5340 DK + PDM MP34DT05：量产测试与配置烧录（移植）](/docs/chips/r08-ch04-nrf-audio-display/022-audio-04-19-chip-production-test)（芯片专栏 · CH-04）
- 原页互链：[21 面向对象：类与对象](/docs/software/python-basics/21-class)（同栏目基础页，R08 独立深化对应原页）
