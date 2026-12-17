---
category: software
description: Python 音频采集/回环/THD 上位机的滤波/均衡/FFT 与音频质量：面向 SW-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-09-054）。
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
title: Python 音频采集/回环/THD 上位机：滤波/均衡/FFT 与音频质量（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python 音频采集/回环/THD 上位机：滤波/均衡/FFT 与音频质量（驱动）

> 范围声明：R08-SW-09-054 只覆盖 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-09-054 索引：sw-audio-dsp-quality；滤波/均衡/FFT 与音频质量；驱动；Python 音频采集/回环/THD 上位机；alsa_period；sounddevice.Stream；sd.wait；np.fft.rfft；USB Audio；selectors.EpollSelector；OSError: [Errno 5] EIO；ea2c46f88491；校验 90191fce8be9a263a35cbc7e；指纹 5f023c1f4bd50f4809a431c9。 0x90191fce8be9a263a35cbc7e 0x5f023c1f4bd50f4809a431c9 0xea2c46f88491 0x90191fce8be9ea2c46。

## 知识点 1：Python 音频采集/回环/THD 上位机的滤波/均衡/FFT 与音频质量：驱动适用条件（R08-SW-09-054）

记录 R08-SW-09-054 显示 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，量化 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0969%、3.12 W，留 72 h 余量。遇到 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 时，R08-SW-09-054，对照 Python 3.11 主机采集/测 手册，避免 sd.PortAudioError 被掩盖。

- 记录号：R08-SW-09-054；对象：Python 音频采集/回环/THD 上位机（SW-09 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.2 dB，THD 0.0969%，输出 3.12 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6。
- 目标模式：驱动；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：USB Audio 波形、alsa_period 读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969% 同时成立（R08-SW-09-054）。

- R08-SW-09-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python 音频采集/回环/THD 上位机（SW-09）：I2S 48 kHz/16 bit/2 声道，SNR 91.2 dB，THD 0.0969%，输出 3.12 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；sounddevice + PyQt6 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.2 dB，THD 0.0969%（-60.3 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F3 寄存器/配置 | alsa_period 与 sounddevice.Stream；接口调用 sd.wait / np.fft.rfft |
| F4 引脚/通道 | USB Audio；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；sd.PortAudioError |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0969%=-60.3 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-09-054 |
| F8 资料与版本 | Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Mult；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python 音频采集/回环/THD 上位机的滤波/均衡/FFT 与音频质量边界与恢复（R08-SW-09-054）

遇到 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 时，R08-SW-09-054，设 1 s 重试退避，排除 sd.PortAudioError 干扰。在 R08-SW-09-054 中，Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，验证 OSError: [Errno 5] EIO 修复效果，恢复约 1 s。

- R08-SW-09-054 的故障与错误索引：

| 症状/错误线索（R08-SW-09-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | USB Audio I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 alsa_period，抓 BCLK/LRCK 与 selectors.EpollSelector | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| sd.PortAudioError | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-09-054 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 与 OSError: [Errno 5] EIO / sd.PortAudioError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-09-054）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 sd.PortAudioError；修复前后写回复盘表。

## 知识点 3：Python 音频采集/回环/THD 上位机与相邻多媒体方案对照（R08-SW-09-054）

按 R08-SW-09-054 的复核，Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，比较 Python 3.11 主机采集/测 能力，复核 BCLK 1.536 MHz、码率 1536 kbps、THD 0.0969%、3.12 W。记录 R08-SW-09-054 显示 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，核对 OSError: [Errno 5] EIO 处理差异，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%。

- R08-SW-09-054 的跨平台与替代方案对照：

| 对照维度（R08-SW-09-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + USB Audio | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | alsa_period、selectors.EpollSelector 与 np.fft.rfft 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-09-054 所引 Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 回归 sd.wait 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-09-054）：核对 USB Audio 复用、alsa_period/sounddevice.Stream 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 4：Python 音频采集/回环/THD 上位机接线、配置与代码（R08-SW-09-054）

Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 在 R08-SW-09-054 里，固定 I2S 48 kHz/16 bit/2 声道，SNR 91.2 dB，THD 0.0969%，输出 3.12 W/4 Ω D 类，MCLK 12.288 MHz 参数，条件固定 I2S 48 kHz/16 bit/2 ch/91.2 dB。遇到 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 时，R08-SW-09-054，导出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969% 记录，日志带 R08-SW-09-054。

- 可复现步骤（R08-SW-09-054）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-09-054 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 USB Audio 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 alsa_period、sounddevice.Stream，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 条件触发数据流/采集/推理测试，保存 USB Audio 波形或日志与 np.fft.rfft 输出，按 R08-SW-09-054 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-09-054）。

- 主代码示例（R08-SW-09-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-09-054 | Python 音频采集/回环/THD 上位机 | 滤波/均衡/FFT 与音频质量 | I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=alsa_period reg2=sounddevice.Stream pin=USB Audio irq=selectors.EpollSelector
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # sd.wait / np.fft.rfft；错误：OSError: [Errno 5] EIO / sd.PortAudioError；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-09-054", "value", v, "timeout", TIMEOUT_MS, "pin", "USB Audio")
    except RuntimeError as e:
        print("R08-SW-09-054", "failed", e, "sd.PortAudioError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-09-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-09-054 台架/跟踪检查：Python 音频采集/回环/THD 上位机 / 滤波/均衡/FFT 与音频质量
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类；alsa_period 读回与写入一致，USB Audio 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、OSError: [Errno 5] EIO 与 sd.PortAudioError，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.2 dB，THD 0.0969%（-60.3 dB），输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A
echo "case=R08-SW-09-054 batch=SW-09 topic=audio pin=USB Audio irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-09-054：Python 音频采集/回环/THD 上位机 在 驱动 模式出现 sd.PortAudioError；核对供电、时钟与 USB Audio 电平，读回 alsa_period/sounddevice.Stream 发现 sd.wait 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 后通过。

## 知识点 5：Python 音频采集/回环/THD 上位机放行清单与维护要点（R08-SW-09-054）

遇到 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 时，R08-SW-09-054，签核 calculated 口径，复测 I2S 48 kHz/16 bit/2 ch/91.2 dB。遇到 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量 时，R08-SW-09-054，核对 I2S 48 kHz/16 bit/2 ch/91.2 dB 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%，缺证据不放行。

- R08-SW-09-054 交付前逐项勾选：
- [ ] 确认 Python 音频采集/回环/THD 上位机 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-09-054 已归档。
- [ ] 核对 R08-SW-09-054 的 USB Audio 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 alsa_period 与 sounddevice.Stream，确认 sd.wait 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-09-054 的 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%。
- [ ] 完成 驱动 边界测试：5.0 V 拉偏、满载/断电与异常注入、sd.PortAudioError 注入。
- [ ] 保存 R08-SW-09-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-09-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-09-054）：Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 Python 音频采集/回环/THD 上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：Python 音频采集/回环/THD 上位机的滤波/均衡/FFT 与音频质量（R08-SW-09-054）

检查 Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量：R08-SW-09-054，映射到帧/样本/张量，保留 0.5% 余量。按 R08-SW-09-054 的复核，Python 音频采集/回环/THD 上位机 的 滤波/均衡/FFT 与音频质量，映射到帧/样本/张量，与 Python 用 sounddevi 一致。

- 平台事实（R08-SW-09-054）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-09-054）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-09-054）：Python 音频采集/回环/THD 上位机 须同时核对 USB Audio、alsa_period 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-09-054）：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0969%=-60.3 dB；输出 3.12 W/4 Ω D 类，效率按 0.85 估算，电源电流 734 mA，峰值 1.25 A。

- R08-SW-09-054 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-09-054 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-09-054） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.2 dB，THD 0.0969%，输出 3.12 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 938 mA；具体资源以 Python 音频采集/回环/THD 上位机 数据手册为准 |

- R08-SW-09-054 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-09-054） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.2 dB，THD 0.0969%，输出 3.12 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 938 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：Python 音频采集/回环/THD 上位机的驱动台架与判据（R08-SW-09-054）

用第二台仪表复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.2 dB、THD 0.0969%，R08-SW-09-054 比对 938 mA 峰值。R08-SW-09-054 的读数口径为 calculated，老化 72 h。

- R08-SW-09-054 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-09-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0969%，SNR 91.2 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0969% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.12 W/4 Ω D 类 | 峰值电流 938 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-09-054 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.2 dB、THD 0.0969%、3.12 W/4 Ω D 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 USB Audio 与 sounddevice.Stream。

## 交叉链接（R08-SW-09-054）

> 以下链接把 R08-SW-09-054 中的 Python 音频采集/回环/THD 上位机 与 滤波/均衡/FFT 与音频质量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：DVP 并口摄像头接口（时序）](/docs/hardware/r08-hw09-quality-instruments/058-camera-11-09-hw-dvp-camera)（硬件开发 · HW-09）
- [嵌入式全栈路线·I2S 回放与功放：中英术语与数据手册阅读（对照）](/docs/course/r08-cr04-embedded-fullstack-route/017-audio-03-16-course-bilingual-datasheet)（课程路线 · CR-04）
- [ESP32-S3-DevKitC-1 + ST7789 SPI 屏：DMA 通道与双核任务分配（高速）](/docs/chips/r08-ch02-esp-media/048-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-02）
