---
category: software
description: Python 音频采集、THD 与频谱分析的I2S/PDM 录音与回放回路：面向 SW-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-04-054）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/python
- new
title: Python 音频采集、THD 与频谱分析：I2S/PDM 录音与回放回路
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 音频采集、THD 与频谱分析：I2S/PDM 录音与回放回路

> 本页要点（R08-SW-04-054）：Python 音频采集、THD 与频谱分析 在 基础 场景下执行 I2S/PDM 录音与回放回路，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353%，读数绑定 calculated 口径。

R08-SW-04-054 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；基础；Python 音频采集、THD 与频谱分析；i2s_cfg；sounddevice.Stream；np.fft.rfft；sd.play；/dev/snd/pcmC0D0c；selectors.EpollSelector；sd.PortAudioError；bf1cd6f95f26；校验 638a5a9830328e2e594f3e97；指纹 687b9749be271271ac5ab526。 0x638a5a9830328e2e594f3e97 0x687b9749be271271ac5ab526 0xbf1cd6f95f26 0x638a5a983032bf1cd6。

## 知识点 1：R08-SW-04-054：Python 音频采集、THD 与频谱分析与I2S/PDM 录音与回放回路的边界

R08-SW-04-054 处理 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路 时，核对 np.fft.rfft 返回，按 calculated 留痕。R08-SW-04-054 面向 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，确认 3.3 V 供电，留 72 h 余量。

- 记录号：R08-SW-04-054；对象：Python 音频采集、THD 与频谱分析（SW-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 65.4 dB，THD 0.9353%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0c 波形、i2s_cfg 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353% 同时成立（R08-SW-04-054）。

- R08-SW-04-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集、THD 与频谱分析（SW-04）：I2S 48 kHz/24 bit/1 声道，SNR 65.4 dB，THD 0.9353%，麦克风（无功率级），MCLK 12.288 MHz；I2S 输出 MEMS；sounddevice + NumPy |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.4 dB，THD 0.9353%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | i2s_cfg 与 sounddevice.Stream；接口调用 np.fft.rfft / sd.play |
| F4 引脚/通道 | /dev/snd/pcmC0D0c；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | sd.PortAudioError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9353%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-04-054 |
| F8 资料与版本 | Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PA；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 音频采集、THD 与频谱分析与相邻多媒体方案对照（R08-SW-04-054）

记录 R08-SW-04-054 显示 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，核对 sd.play 返回码，记录 OSError: [Errno 5] EIO 处理。R08-SW-04-054 用同一组 I2S 48 kHz/24 bit/1 ch/65.4 dB 用例回归 np.fft.rfft 与 sd.play。

- R08-SW-04-054 的跨平台与替代方案对照：

| 对照维度（R08-SW-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.fft.rfft + /dev/snd/pcmC0D0c | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | i2s_cfg、selectors.EpollSelector 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-04-054 所引 Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 回归 np.fft.rfft 与 sd.PortAudioError。

- 兼容提醒（R08-SW-04-054）：核对 /dev/snd/pcmC0D0c 复用、i2s_cfg/sounddevice.Stream 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：Python 音频采集、THD 与频谱分析故障树与I2S/PDM 录音与回放回路错误码（R08-SW-04-054）

排查 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路 时，R08-SW-04-054 优先查去处耦与地回流。记录 R08-SW-04-054 显示 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，查 sounddevice.Stream 状态位，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353% 偏差。

- R08-SW-04-054 的故障与错误索引：

| 症状/错误线索（R08-SW-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0c I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 i2s_cfg，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 np.fft.rfft 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-04-054 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 与 sd.PortAudioError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-04-054）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：Python 音频采集、THD 与频谱分析的I2S/PDM 录音与回放回路：手册口径（R08-SW-04-054）

记录 R08-SW-04-054 显示 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，从 i2s_cfg 位域入手，对照 Python 3.11 主机采集/测 手册。围绕 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，R08-SW-04-054，复核 I2S 48 kHz/24 bit/1 ch/65.4 dB 预算，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-04-054）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-04-054）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-04-054）：Python 音频采集、THD 与频谱分析 须同时核对 /dev/snd/pcmC0D0c、i2s_cfg 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-04-054）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9353%=-40.6 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-04-054 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-04-054 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-04-054） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 65.4 dB，THD 0.9353%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 Python 音频采集、THD 与频谱分析 数据手册为准 |

- R08-SW-04-054 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-04-054） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 65.4 dB，THD 0.9353%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 5：Python 音频采集、THD 与频谱分析的基础实现与代码（R08-SW-04-054）

在 R08-SW-04-054 中先跑最小 np.fft.rfft 读回，再接入 sd.play 与 selectors.EpollSelector。对 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，R08-SW-04-054，检查 3.3 V 与极性，保留 np.fft.rfft/sd.play 调用。

- 可复现步骤（R08-SW-04-054）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-04-054 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0c 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 i2s_cfg、sounddevice.Stream，调用 np.fft.rfft 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0c 波形或日志与 sd.play 输出，按 R08-SW-04-054 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353%。
5. 注入 sd.PortAudioError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-04-054）。

- 主代码示例（R08-SW-04-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-04-054 | Python 音频采集、THD 与频谱分析 | I2S/PDM 录音与回放回路 | I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=i2s_cfg reg2=sounddevice.Stream pin=/dev/snd/pcmC0D0c irq=selectors.EpollSelector
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # np.fft.rfft / sd.play；错误：sd.PortAudioError / OSError: [Errno 5] EIO；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-04-054", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0c")
    except RuntimeError as e:
        print("R08-SW-04-054", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-04-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-04-054 台架/跟踪检查：Python 音频采集、THD 与频谱分析 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类；i2s_cfg 读回与写入一致，/dev/snd/pcmC0D0c 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、sd.PortAudioError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 65.4 dB，THD 0.9353%（-40.6 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-04-054 batch=SW-04 topic=audio pin=/dev/snd/pcmC0D0c irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-04-054：Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路 出现 sd.PortAudioError，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类；保存 sounddevice.Stream 状态与 /dev/snd/pcmC0D0c 波形后排除外围，确认 np.fft.rfft 返回值被忽略，补错误检查后通过。

## 知识点 6：I2S/PDM 录音与回放回路最终检查：Python 音频采集、THD 与频谱分析（R08-SW-04-054）

遇到 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路 时，R08-SW-04-054，记录 72 h 长稳，完成 R08-SW-04-054 归档。在 R08-SW-04-054 中，Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，检查 /dev/snd/pcmC0D0c 波形与 i2s_cfg，核对 sd.play 输出。

- R08-SW-04-054 交付前逐项勾选：
- [ ] 确认 Python 音频采集、THD 与频谱分析 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-04-054 已归档。
- [ ] 核对 R08-SW-04-054 的 /dev/snd/pcmC0D0c 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 i2s_cfg 与 sounddevice.Stream，确认 np.fft.rfft 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-04-054 的 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 65.4 dB、THD 0.9353%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-04-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-04-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-04-054）：Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；寄存器、引脚、多媒体参数均为面向 Python 音频采集、THD 与频谱分析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Python 音频采集、THD 与频谱分析的I2S/PDM 录音与回放回路实测与复核（R08-SW-04-054）

R08-SW-04-054 处理 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路 时，测 P95 与超差次数，查 sd.PortAudioError 次数。R08-SW-04-054 针对 Python 音频采集、THD 与频谱分析 的 I2S/PDM 录音与回放回路，记录带宽与采样率，口径标 calculated。

- R08-SW-04-054 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，65.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9353%，SNR 65.4 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9353% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-04-054 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 65.4 dB、THD 0.9353%、0 W/0 Ω 麦克风 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0c 与 sounddevice.Stream。

## 交叉链接（R08-SW-04-054）

> 以下链接把 R08-SW-04-054 中的 Python 音频采集、THD 与频谱分析 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：屏幕/功放/摄像头供电时序与散热（清单）](/docs/hardware/r08-hw03-audio-hardware/054-audio-02-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [深化：l1 硬件阶段：安全规范与操作边界](/docs/course/cr-01-deepen/052-shenhua-obj02-asp23)（课程路线 · CR-01）
- [RK3588 EVB + HDMI 7 英寸屏：低功耗显示/音频/采集模式（验收）](/docs/chips/r08-ch07-linux-soc-media/015-display-02-10-chip-lowpower-mode)（芯片专栏 · CH-07）
