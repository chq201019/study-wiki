---
category: software
description: Python 音频采集/回环/THD 上位机的跨平台 API 对照与移植：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-063）。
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
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/python
- new
title: Python 音频采集/回环/THD 上位机：跨平台 API 对照与移植（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 音频采集/回环/THD 上位机：跨平台 API 对照与移植（高速）

> 实测导向（R08-SW-09-063）：Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 采用 calculated 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类，禁止把计算值当实测。

R08-SW-09-063 索引：sw-cross-api-porting；跨平台 API 对照与移植；高速；Python 音频采集/回环/THD 上位机；audio_buffer_cfg；i2s_cfg；np.fft.rfft；sd.play；USB Audio；selectors.EpollSelector；TimeoutError；2daba4e9336a；校验 9ef48e246db5bf152a455d12；指纹 9d3333350fe76791c420f3fc。 0x9ef48e246db5bf152a455d12 0x9d3333350fe76791c420f3fc 0x2daba4e9336a 0x9ef48e246db52daba4。

## 知识点 1：R08-SW-09-063：Python 音频采集/回环/THD 上位机与跨平台 API 对照与移植的边界

就 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 而言，R08-SW-09-063，把 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985% 作为判据，并记录 TimeoutError。R08-SW-09-063 处理 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 时，确认 5.0 V 供电，绑定 np.fft.rfft 返回。

- 记录号：R08-SW-09-063；对象：Python 音频采集/回环/THD 上位机（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.0985%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：高速；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：USB Audio 波形、audio_buffer_cfg 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985% 同时成立（R08-SW-09-063）。

- R08-SW-09-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集/回环/THD 上位机（SW-09）：I2S 48 kHz/16 bit/2 声道，SNR 91.5 dB，THD 0.0985%，输出 3.06 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.0985%（-60.1 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F3 寄存器/配置 | audio_buffer_cfg 与 i2s_cfg；接口调用 np.fft.rfft / sd.play |
| F4 引脚/通道 | USB Audio；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0985%=-60.1 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-063 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：跨平台 API 对照与移植最终检查：Python 音频采集/回环/THD 上位机（R08-SW-09-063）

Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 在 R08-SW-09-063 里，签核 calculated 口径，缺证据不放行。Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 在 R08-SW-09-063 里，核对 I2S 48 kHz/16 bit/2 ch/91.5 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%，核对 2026-12-17 来源。

- R08-SW-09-063 交付前逐项勾选：
- [ ] 确认 Python 音频采集/回环/THD 上位机 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-063 已归档。
- [ ] 核对 R08-SW-09-063 的 USB Audio 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 i2s_cfg，确认 np.fft.rfft 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-063 的 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-09-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-063）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 音频采集/回环/THD 上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Python 音频采集/回环/THD 上位机接线、配置与代码（R08-SW-09-063）

在 R08-SW-09-063 中，Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植，写 i2s_cfg 后立即校验，条件固定 I2S 48 kHz/16 bit/2 ch/91.5 dB。检查 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植：R08-SW-09-063，先跑最小 sd.play 用例，超时 100 ms。

- 可复现步骤（R08-SW-09-063）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-063 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 USB Audio 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、i2s_cfg，调用 np.fft.rfft 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 USB Audio 波形或日志与 sd.play 输出，按 R08-SW-09-063 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-063）。

- 主代码示例（R08-SW-09-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-063 | Python 音频采集/回环/THD 上位机 | 跨平台 API 对照与移植 | I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=audio_buffer_cfg reg2=i2s_cfg pin=USB Audio irq=selectors.EpollSelector
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # np.fft.rfft / sd.play；错误：TimeoutError / sd.PortAudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-063", "value", v, "timeout", TIMEOUT_MS, "pin", "USB Audio")
    except RuntimeError as e:
        print("R08-SW-09-063", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-063 台架/跟踪检查：Python 音频采集/回环/THD 上位机 / 跨平台 API 对照与移植
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类；audio_buffer_cfg 读回与写入一致，USB Audio 波形/电平正常
# 若失败：先查 i2s_cfg 状态位、TimeoutError 与 sd.PortAudioError，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.5 dB，THD 0.0985%（-60.1 dB），输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A
echo "case=R08-SW-09-063 batch=SW-09 topic=audio pin=USB Audio irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-09-063：Python 音频采集/回环/THD 上位机 在 高速 模式出现 sd.PortAudioError；核对供电、时钟与 USB Audio 电平，读回 audio_buffer_cfg/i2s_cfg 发现 np.fft.rfft 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 后通过。

## 知识点 4：Python 音频采集/回环/THD 上位机的高速台架与判据（R08-SW-09-063）

检查 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植：R08-SW-09-063，用第二台仪表复测，复测 920 mA。检查 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植：R08-SW-09-063，连续记录 100 次，在 25±2°C 采样。

- R08-SW-09-063 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0985%，SNR 91.5 dB | THD≈-60.1 dB，底噪按 A 计权 | ≤0.0985% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.06 W/4 Ω D 类 | 峰值电流 920 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | TimeoutError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-063 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 USB Audio 与 i2s_cfg。

## 知识点 5：Python 音频采集/回环/THD 上位机常见失败模式与sd.PortAudioError（R08-SW-09-063）

R08-SW-09-063 的排查链：5.0 V→USB Audio→audio_buffer_cfg→selectors.EpollSelector→48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%。若 sd.PortAudioError 偶发，R08-SW-09-063 抓日志与 Python 3.11 波形做时间对齐。

- R08-SW-09-063 的故障与错误索引：

| 症状/错误线索（R08-SW-09-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | USB Audio I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| TimeoutError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 np.fft.rfft 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-063 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 与 TimeoutError / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-063）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 sd.PortAudioError；修复前后写回复盘表。

## 知识点 6：从audio_buffer_cfg看Python 音频采集/回环/THD 上位机的跨平台 API 对照与移植（R08-SW-09-063）

R08-SW-09-063 面向 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，按 calculated 记录。围绕 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植，R08-SW-09-063，复核 I2S 48 kHz/16 bit/2 ch/91.5 dB 预算，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-09-063）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-09-063）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-09-063）：Python 音频采集/回环/THD 上位机 须同时核对 USB Audio、audio_buffer_cfg 与 i2s_cfg 的读回条件。
- 公式展开（R08-SW-09-063）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0985%=-60.1 dB；输出 3.06 W/4 Ω D 类，效率按 0.85 估算，电源电流 720 mA，峰值 1.24 A。

- R08-SW-09-063 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-063 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-063） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.5 dB，THD 0.0985%，输出 3.06 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 920 mA；具体资源以 Python 音频采集/回环/THD 上位机 数据手册为准 |

- R08-SW-09-063 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-063） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.5 dB，THD 0.0985%，输出 3.06 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 920 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：Python 音频采集/回环/THD 上位机在带宽、功耗与成本间的权衡（R08-SW-09-063）

R08-SW-09-063 面向 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植，评估替代料与供货，隔离 USB Audio 差异。R08-SW-09-063 针对 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植，用 I2S 48 kHz/16 bit/2 ch/91.5 dB 用例回归，隔离 USB Audio 差异。

- R08-SW-09-063 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.fft.rfft + USB Audio | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、selectors.EpollSelector 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-063 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.5 dB、THD 0.0985%、3.06 W/4 Ω D 类 回归 np.fft.rfft 与 TimeoutError。

- 兼容提醒（R08-SW-09-063）：核对 USB Audio 复用、audio_buffer_cfg/i2s_cfg 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-09-063）：对 Python 音频采集/回环/THD 上位机 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 USB Audio 波形、audio_buffer_cfg 读回、selectors.EpollSelector 计数与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.5 dB、THD 0.0985%。

## 交叉链接（R08-SW-09-063）

> 以下链接把 R08-SW-09-063 中的 Python 音频采集/回环/THD 上位机 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ST7789 2.0 英寸 SPI TFT：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw02-display-interfaces/086-display-01-03-hw-parallel-mipi-lvds)（硬件开发 · HW-02）
- [深化：l3 Arduino 阶段：资料阅读与手册使用（验收）：常见卡点与突破路径（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-027)（课程路线 · CR-01）
- [ATmega328P + SSD1306 I2C OLED：选型替代与供货（驱动）](/docs/chips/r08-ch05-avr-8051-msp430/024-display-01-20-chip-selection-alternate)（芯片专栏 · CH-05）
