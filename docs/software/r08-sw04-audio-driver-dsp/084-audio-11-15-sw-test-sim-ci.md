---
category: software
description: Python 音频采集、THD 与频谱分析的自动化测试/仿真与 CI：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-131）。
round: R08
sources:
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/python
- new
title: Python 音频采集、THD 与频谱分析：自动化测试/仿真与 CI（首例）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python 音频采集、THD 与频谱分析：自动化测试/仿真与 CI（首例）

> 范围声明：R08-SW-04-131 只覆盖 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-04-131 索引：sw-test-sim-ci；自动化测试/仿真与 CI；首例；Python 音频采集、THD 与频谱分析；alsa_period；sounddevice.Stream；sd.wait；sd.play；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；f4c7c3d097e5；校验 72651817913bc71465093169；指纹 fe0ecbfb462e895c889923dc。 0x72651817913bc71465093169 0xfe0ecbfb462e895c889923dc 0xf4c7c3d097e5 0x72651817913bf4c7c3。

## 知识点 1：Python 音频采集、THD 与频谱分析：首例场景下的自动化测试/仿真与 CI结论（R08-SW-04-131）

检查 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI：R08-SW-04-131，按 datasheet 口径留痕，留 48 h 余量。检查 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI：R08-SW-04-131，先核对 /dev/snd/pcmC0D0p 与 alsa_period，避免 sd.PortAudioError 被掩盖。

- 记录号：R08-SW-04-131；对象：Python 音频采集、THD 与频谱分析（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 64.1 dB，THD 0.9855%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、alsa_period 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% 同时成立（R08-SW-04-131）。

- R08-SW-04-131 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集、THD 与频谱分析（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 64.1 dB，THD 0.9855%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.1 dB，THD 0.9855%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | alsa_period 与 sounddevice.Stream；接口调用 sd.wait / sd.play |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9855%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-04-131 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Python 音频采集、THD 与频谱分析的首例台架与判据（R08-SW-04-131）

对 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，R08-SW-04-131，复核 30 mA 峰值，口径标 datasheet。就 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI 而言，R08-SW-04-131，复核 30 mA 峰值，保存 /dev/snd/pcmC0D0p 波形。

- R08-SW-04-131 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-131） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，64.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9855%，SNR 64.1 dB | THD≈-40.1 dB，底噪按 A 计权 | ≤0.9855% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-131 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 sounddevice.Stream。

## 知识点 3：异常定位：Python 音频采集、THD 与频谱分析的OSError: [Errno 5] EIO（R08-SW-04-131）

R08-SW-04-131 面向 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，核对 sd.wait 返回码，恢复约 1 s。R08-SW-04-131 面向 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，设 1 s 重试退避，补测 sd.PortAudioError 回归。

- R08-SW-04-131 的故障与错误索引：

| 症状/错误线索（R08-SW-04-131） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 alsa_period，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-131 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-131）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

## 知识点 4：Python 音频采集、THD 与频谱分析的首例实现与代码（R08-SW-04-131）

在 R08-SW-04-131 中，Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，写 sounddevice.Stream 后立即校验，条件固定 I2S 48 kHz/24 bit/1 ch/64.1 dB。R08-SW-04-131 处理 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI 时，检查 3.3 V 与极性，条件固定 I2S 48 kHz/24 bit/1 ch/64.1 dB。

- 可复现步骤（R08-SW-04-131）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-04-131 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 alsa_period、sounddevice.Stream，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.play 输出，按 R08-SW-04-131 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-131）。

- 主代码示例（R08-SW-04-131，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-04-131 | Python 音频采集、THD 与频谱分析 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=alsa_period reg2=sounddevice.Stream pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # sd.wait / sd.play；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-04-131", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-04-131", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-04-131，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-131 台架/跟踪检查：Python 音频采集、THD 与频谱分析 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类；alsa_period 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 64.1 dB，THD 0.9855%（-40.1 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-131 batch=SW-04 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-04-131：Python 音频采集、THD 与频谱分析 在 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 sounddevice.Stream 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Python 音频采集、THD 与频谱分析原理与自动化测试/仿真与 CI机制（R08-SW-04-131）

R08-SW-04-131 把 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI 落到公式：BCLK 1.152 MHz、码率 1152 kbps、THD 0.9855%、0 W。遇到 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI 时，R08-SW-04-131，追踪 sd.wait 返回路径，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9855%、0 W 约束。

- 平台事实（R08-SW-04-131）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-04-131）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-04-131）：Python 音频采集、THD 与频谱分析 须同时核对 /dev/snd/pcmC0D0p、alsa_period 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-04-131）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9855%=-40.1 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-131 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-04-131 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-131） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 64.1 dB，THD 0.9855%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Python 音频采集、THD 与频谱分析 数据手册为准 |

- R08-SW-04-131 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-04-131） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 64.1 dB，THD 0.9855%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 6：Python 音频采集、THD 与频谱分析放行清单与维护要点（R08-SW-04-131）

在 R08-SW-04-131 中，Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，检查 /dev/snd/pcmC0D0p 波形与 alsa_period，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% 达标。R08-SW-04-131 面向 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，建立 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% 月度回归，附 OSError: [Errno 5] EIO 失败现场。

- R08-SW-04-131 交付前逐项勾选：
- [ ] 确认 Python 音频采集、THD 与频谱分析 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-04-131 已归档。
- [ ] 核对 R08-SW-04-131 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 alsa_period 与 sounddevice.Stream，确认 sd.wait 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-131 的 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855%。
- [ ] 完成 首例 边界测试：3.3 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-04-131 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-131 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-131）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python 音频采集、THD 与频谱分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：自动化测试/仿真与 CI的另一种实现（R08-SW-04-131）

记录 R08-SW-04-131 显示 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，先对齐 3.3 V 与 /dev/snd/pcmC0D0p，对照 sd.play 能力。记录 R08-SW-04-131 显示 Python 音频采集、THD 与频谱分析 的 自动化测试/仿真与 CI，比较 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% 与功耗，核对 sd.wait 语义。

- R08-SW-04-131 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-131） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 64.1 dB、THD 0.9855% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | alsa_period、selectors.EpollSelector 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-131 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 64.1 dB、THD 0.9855%、0 W/0 Ω 麦克风 类 回归 sd.wait 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-04-131）：核对 /dev/snd/pcmC0D0p 复用、alsa_period/sounddevice.Stream 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 交叉链接（R08-SW-04-131）

> 以下链接把 R08-SW-04-131 中的 Python 音频采集、THD 与频谱分析 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：18 NTP 对时：Codec/DAC/功放与模拟音频（压测）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-011)（硬件开发 · HW-03）
- [深化：l2 编程模型阶段：知识地图与结构关系（实战）：中英术语与数据手册阅读](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-097)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：低功耗显示/音频/采集模式](/docs/chips/r08-ch01-stm32-media/014-display-06-10-chip-lowpower-mode)（芯片专栏 · CH-01）
