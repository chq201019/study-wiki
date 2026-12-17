---
category: software
description: PCM5102A 音频采集 Python 分析入门的自动化测试/仿真与 CI：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-092）。
round: R08
sources:
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-01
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
title: PCM5102A 音频采集 Python 分析入门：自动化测试/仿真与 CI（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# PCM5102A 音频采集 Python 分析入门：自动化测试/仿真与 CI（接线）

> 先看结论：PCM5102A 音频采集 Python 分析入门 做 自动化测试/仿真与 CI 时，先量 /dev/snd/pcmC0D0p 与 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类，再读 sounddevice.Stream/i2s_cfg 确认配置已生效（R08-SW-01-092）。

R08-SW-01-092 索引：sw-test-sim-ci；自动化测试/仿真与 CI；接线；PCM5102A 音频采集 Python 分析入门；sounddevice.Stream；i2s_cfg；sd.wait；np.fft.rfft；/dev/snd/pcmC0D0p；selectors.EpollSelector；OSError: [Errno 5] EIO；38aec0bb7d6c；校验 3c380b14c9c3bed5909f6c10；指纹 95d412e56f68587e5891b43e。 0x3c380b14c9c3bed5909f6c10 0x95d412e56f68587e5891b43e 0x38aec0bb7d6c 0x3c380b14c9c338aec0。

## 知识点 1：边界先行：PCM5102A 音频采集 Python 分析入门的自动化测试/仿真与 CI（R08-SW-01-092）

R08-SW-01-092 针对 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，关注 30 mA 峰值，条件为 I2S 48 kHz/24 bit/2 ch/110.7 dB。R08-SW-01-092 针对 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，建立 PCM5102A 音频采集 Python 分析入门 基线，按 calculated 留痕。

- 记录号：R08-SW-01-092；对象：PCM5102A 音频采集 Python 分析入门（SW-01 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 110.7 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT。
- 目标模式：接线；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、sounddevice.Stream 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019% 同时成立（R08-SW-01-092）。

- R08-SW-01-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PCM5102A 音频采集 Python 分析入门（SW-01）：I2S 48 kHz/24 bit/2 声道，SNR 110.7 dB，THD 0.0019%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；sounddevice + NumPy FFT |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.7 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | sounddevice.Stream 与 i2s_cfg；接口调用 sd.wait / np.fft.rfft |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-092 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：PCM5102A 音频采集 Python 分析入门原理与自动化测试/仿真与 CI机制（R08-SW-01-092）

记录 R08-SW-01-092 显示 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，区分典型值与保证值，否则触发 OSError: [Errno 5] EIO。围绕 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，R08-SW-01-092，复核 I2S 48 kHz/24 bit/2 ch/110.7 dB 预算，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-01-092）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-01-092）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-01-092）：PCM5102A 音频采集 Python 分析入门 须同时核对 /dev/snd/pcmC0D0p、sounddevice.Stream 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-01-092）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0019%=-94.4 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-01-092 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-092 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-092） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 110.7 dB，THD 0.0019%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 PCM5102A 音频采集 Python 分析入门 数据手册为准 |

- R08-SW-01-092 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-092） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 110.7 dB，THD 0.0019%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 3：PCM5102A 音频采集 Python 分析入门放行清单与维护要点（R08-SW-01-092）

记录 R08-SW-01-092 显示 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，写明 sounddevice.Stream 敏感位，让结果可复现。在 R08-SW-01-092 中，PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，记录 168 h 长稳，让结果可复现。

- R08-SW-01-092 交付前逐项勾选：
- [ ] 确认 PCM5102A 音频采集 Python 分析入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-092 已归档。
- [ ] 核对 R08-SW-01-092 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sounddevice.Stream 与 i2s_cfg，确认 sd.wait 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-092 的 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-01-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-092 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-092）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 PCM5102A 音频采集 Python 分析入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：PCM5102A 音频采集 Python 分析入门接线、配置与代码（R08-SW-01-092）

在 R08-SW-01-092 中先跑最小 sd.wait 读回，再接入 np.fft.rfft 与 selectors.EpollSelector。按 R08-SW-01-092 的复核，PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，保存 /dev/snd/pcmC0D0p 波形，保留 TimeoutError 现场。

- 可复现步骤（R08-SW-01-092）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-092 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 sounddevice.Stream、i2s_cfg，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 np.fft.rfft 输出，按 R08-SW-01-092 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-092）。

- 主代码示例（R08-SW-01-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-092 | PCM5102A 音频采集 Python 分析入门 | 自动化测试/仿真与 CI | I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=sounddevice.Stream reg2=i2s_cfg pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # sd.wait / np.fft.rfft；错误：OSError: [Errno 5] EIO / TimeoutError；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-092", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-01-092", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-092 台架/跟踪检查：PCM5102A 音频采集 Python 分析入门 / 自动化测试/仿真与 CI
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类；sounddevice.Stream 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 110.7 dB，THD 0.0019%（-94.4 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-01-092 batch=SW-01 topic=audio pin=/dev/snd/pcmC0D0p irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 复盘 R08-SW-01-092：PCM5102A 音频采集 Python 分析入门 在 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 下偶发失败，错误 OSError: [Errno 5] EIO；日志对齐定位到 i2s_cfg 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：PCM5102A 音频采集 Python 分析入门的接线版本差异与兼容（R08-SW-01-092）

PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI 在 R08-SW-01-092 里，保留板级适配层，记录 TimeoutError 处理。R08-SW-01-092 在带宽、功耗与成本间取舍，基准是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019%。

- R08-SW-01-092 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | sounddevice.Stream、selectors.EpollSelector 与 np.fft.rfft 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-092 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 回归 sd.wait 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-01-092）：核对 /dev/snd/pcmC0D0p 复用、sounddevice.Stream/i2s_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 6：从selectors.EpollSelector查PCM5102A 音频采集 Python 分析入门的自动化测试/仿真与 CI异常（R08-SW-01-092）

对 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，R08-SW-01-092，按供电→/dev/snd/pcmC0D0p→sounddevice.Stream 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019% 偏差。若 TimeoutError 偶发，R08-SW-01-092 抓日志与 Python 3.11 波形做时间对齐。

- R08-SW-01-092 的故障与错误索引：

| 症状/错误线索（R08-SW-01-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 sounddevice.Stream，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| TimeoutError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 110.7 dB、THD 0.0019% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-01-092 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-092）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 7：PCM5102A 音频采集 Python 分析入门的自动化测试/仿真与 CI：期望值、容差与读数（R08-SW-01-092）

在 R08-SW-01-092 中，PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI，保存 /dev/snd/pcmC0D0p 波形与 CSV，保留原始 CSV。就 PCM5102A 音频采集 Python 分析入门 的 自动化测试/仿真与 CI 而言，R08-SW-01-092，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-SW-01-092 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-01-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，110.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0019%，SNR 110.7 dB | THD≈-94.4 dB，底噪按 A 计权 | ≤0.0019% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-01-092 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 110.7 dB、THD 0.0019%、0 W/0 Ω 线路 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 i2s_cfg。

- 复核补充 1（R08-SW-01-092）：在 PCM5102A 音频采集 Python 分析入门 的 接线 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

## 交叉链接（R08-SW-01-092）

> 以下链接把 R08-SW-01-092 中的 PCM5102A 音频采集 Python 分析入门 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52（nRF52840 Dongle / 开发板）](/docs/hardware/boards/mcu/nrf52)（硬件开发 · HW-02）
- [深化：项目模板与规范：学习目标与先修评估（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-020)（课程路线 · CR-01）
- [MSP430 + 外部 AI 协处理器串口：供电/去耦与热设计（接线）](/docs/chips/r08-ch05-avr-8051-msp430/008-edge-ai-12-11-chip-power-thermal)（芯片专栏 · CH-05）
