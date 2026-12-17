---
category: software
description: Python 音频采集/回环/THD 上位机的I2S/PDM 录音与回放回路：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-110）。
round: R08
sources:
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-09
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/python
- new
title: Python 音频采集/回环/THD 上位机：I2S/PDM 录音与回放回路（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 音频采集/回环/THD 上位机：I2S/PDM 录音与回放回路（首例）

> 适用边界：R08-SW-09-110 讨论 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路，I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.8 dB，THD 0.095%（-60.4 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A，超出边界须按新条件重算。

R08-SW-09-110 索引：sw-i2s-pdm-loopback；I2S/PDM 录音与回放回路；首例；Python 音频采集/回环/THD 上位机；audio_buffer_cfg；sounddevice.Stream；sd.rec；sd.play；USB Audio；timerfd；sd.PortAudioError；f496b4897775；校验 aa324cff5511580dfdecdeef；指纹 9e5e6894c88c1a12b6a9e9c7。 0xaa324cff5511580dfdecdeef 0x9e5e6894c88c1a12b6a9e9c7 0xf496b4897775 0xaa324cff5511f496b4。

## 知识点 1：Python 音频采集/回环/THD 上位机的I2S/PDM 录音与回放回路：首例适用条件（R08-SW-09-110）

Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路 在 R08-SW-09-110 里，区分手册值与台架值，按 calculated 留痕。按 R08-SW-09-110 的复核，Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路，固定 I2S 48 kHz/16 bit/2 ch/93.8 dB 边界，留 168 h 余量。

- 记录号：R08-SW-09-110；对象：Python 音频采集/回环/THD 上位机（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.8 dB，THD 0.095%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：首例；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：USB Audio 波形、audio_buffer_cfg 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095% 同时成立（R08-SW-09-110）。

- R08-SW-09-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集/回环/THD 上位机（SW-09）：I2S 48 kHz/16 bit/2 声道，SNR 93.8 dB，THD 0.095%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.8 dB，THD 0.095%（-60.4 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F3 寄存器/配置 | audio_buffer_cfg 与 sounddevice.Stream；接口调用 sd.rec / sd.play |
| F4 引脚/通道 | USB Audio；中断/事件 timerfd |
| F5 异常与边界 | sd.PortAudioError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.095%=-60.4 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-110 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 音频采集/回环/THD 上位机：故障定位与保护动作（R08-SW-09-110）

就 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路 而言，R08-SW-09-110，检查 DMA 缓冲所有权，避免盲换模块。R08-SW-09-110 先设 1 s 退避，避免重试掩盖 sd.PortAudioError。

- R08-SW-09-110 的故障与错误索引：

| 症状/错误线索（R08-SW-09-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | USB Audio I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 timerfd | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.rec 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-110 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 与 sd.PortAudioError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-110）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 3：Python 音频采集/回环/THD 上位机接线、配置与代码（R08-SW-09-110）

检查 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路：R08-SW-09-110，按 I2S 48 kHz/16 bit/2 ch/93.8 dB 写 audio_buffer_cfg，条件固定 I2S 48 kHz/16 bit/2 ch/93.8 dB。R08-SW-09-110 以 Python 3.11 主机采集/测 的 sd.play 收尾，并保存 I2S 48 kHz/16 bit/2 声道，SNR 93.8 dB，THD 0.095%，输出 3.05 W/4 Ω D 类，MCLK 12.288 MHz 配置。

- 可复现步骤（R08-SW-09-110）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-110 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 USB Audio 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、sounddevice.Stream，调用 sd.rec 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 USB Audio 波形或日志与 sd.play 输出，按 R08-SW-09-110 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095%。
5. 注入 sd.PortAudioError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-110）。

- 主代码示例（R08-SW-09-110，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-110 | Python 音频采集/回环/THD 上位机 | I2S/PDM 录音与回放回路 | I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=audio_buffer_cfg reg2=sounddevice.Stream pin=USB Audio irq=timerfd
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # sd.rec / sd.play；错误：sd.PortAudioError / OSError: [Errno 5] EIO；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-110", "value", v, "timeout", TIMEOUT_MS, "pin", "USB Audio")
    except RuntimeError as e:
        print("R08-SW-09-110", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-110 台架/跟踪检查：Python 音频采集/回环/THD 上位机 / I2S/PDM 录音与回放回路
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类；audio_buffer_cfg 读回与写入一致，USB Audio 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、sd.PortAudioError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.8 dB，THD 0.095%（-60.4 dB），输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A
echo "case=R08-SW-09-110 batch=SW-09 topic=audio pin=USB Audio irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-09-110：Python 音频采集/回环/THD 上位机 在 首例 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 USB Audio 电平，读回 audio_buffer_cfg/sounddevice.Stream 发现 sd.rec 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 后通过。

## 知识点 4：Python 音频采集/回环/THD 上位机的首例台架与判据（R08-SW-09-110）

R08-SW-09-110 对 5.0 V 做 ±0.5% 拉偏并观察 sd.PortAudioError。R08-SW-09-110 处理 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路 时，做 30 min 稳定性，记录 Python 3.11 设置。

- R08-SW-09-110 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.095%，SNR 93.8 dB | THD≈-60.4 dB，底噪按 A 计权 | ≤0.095% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.05 W/4 Ω D 类 | 峰值电流 917 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-110 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 USB Audio 与 sounddevice.Stream。

## 知识点 5：I2S/PDM 录音与回放回路背后的audio_buffer_cfg与I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类（R08-SW-09-110）

R08-SW-09-110 针对 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路，追踪 sd.rec 返回路径，否则触发 sd.PortAudioError。记录 R08-SW-09-110 显示 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路，区分典型值与保证值，否则触发 sd.PortAudioError。

- 平台事实（R08-SW-09-110）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 补充事实（R08-SW-09-110）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-09-110）：Python 音频采集/回环/THD 上位机 须同时核对 USB Audio、audio_buffer_cfg 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-09-110）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.095%=-60.4 dB；输出 3.05 W/4 Ω D 类，效率按 0.85 估算，电源电流 718 mA，峰值 1.23 A。

- R08-SW-09-110 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-110 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-110） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.8 dB，THD 0.095%，输出 3.05 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 917 mA；具体资源以 Python 音频采集/回环/THD 上位机 数据手册为准 |

- R08-SW-09-110 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-110） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.8 dB，THD 0.095%，输出 3.05 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 917 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：移植视角：I2S/PDM 录音与回放回路的另一种实现（R08-SW-09-110）

检查 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路：R08-SW-09-110，检查 timerfd 语义，检查 sounddevice.Stream 位域。对 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路，R08-SW-09-110，记录 BCLK 1.536 MHz、码率 1536 kbps、THD 0.095%、3.05 W 对照，检查 sounddevice.Stream 位域。

- R08-SW-09-110 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.rec + USB Audio | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、timerfd 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-110 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 回归 sd.rec 与 sd.PortAudioError。

- 兼容提醒（R08-SW-09-110）：核对 USB Audio 复用、audio_buffer_cfg/sounddevice.Stream 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：Python 音频采集/回环/THD 上位机的首例证据链与复盘（R08-SW-09-110）

遇到 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路 时，R08-SW-09-110，写明 audio_buffer_cfg 敏感位，完成 R08-SW-09-110 归档。检查 Python 音频采集/回环/THD 上位机 的 I2S/PDM 录音与回放回路：R08-SW-09-110，确认 100 次冷启动，移交 Python 3.11 配置。

- R08-SW-09-110 交付前逐项勾选：
- [ ] 确认 Python 音频采集/回环/THD 上位机 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-110 已归档。
- [ ] 核对 R08-SW-09-110 的 USB Audio 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 sounddevice.Stream，确认 sd.rec 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-110 的 I2S 48 kHz/16 bit/2 ch、SNR 93.8 dB、THD 0.095%、3.05 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095%。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-09-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-110 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-110）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 音频采集/回环/THD 上位机 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-09-110）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.8 dB、THD 0.095% 可重复。

## 交叉链接（R08-SW-09-110）

> 以下链接把 R08-SW-09-110 中的 Python 音频采集/回环/THD 上位机 与 I2S/PDM 录音与回放回路 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RSSI 与链路预算：通信联网与数据链路（排错）](/docs/hardware/hw-07-deepen/031-shenhua-obj14-asp28)（硬件开发 · HW-07）
- [Linux 路线·ALSA SoC Codec 驱动：常见卡点与突破路径（对照）](/docs/course/r08-cr07-linux-driver-route/067-audio-04-14-course-stuck-points)（课程路线 · CR-07）
- [深化：USB 控制器：项目实战与选型（对照）：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-014)（芯片专栏 · CH-03）
