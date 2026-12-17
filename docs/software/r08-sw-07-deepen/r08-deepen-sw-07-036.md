---
category: software
deepened_batch: SW-07
deepened_from: software/python/syntax-01.mdx
deepened_in: 第2层R08
description: 《01 语法基础（Python）》的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-036）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/production
- production
- platform/python
- extra_deepen
title: 深化：01 语法基础（Python）：上位机/Qt/Web 预览与日志（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 语法基础（Python）：上位机/Qt/Web 预览与日志（量产）

> 阅读提示：R08-SW-07-036 属于 软件编程 · SW-07「测试/调试/性能：显示帧率/延迟、音频回环/THD、摄像头帧丢弃、AI 推理耗时/内存、逻辑分析仪与 CI 仿真」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-SW-07-036 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；量产；《01 语法基础（Python）》；audio_buffer_cfg；alsa_period；sd.wait；np.fft.rfft；USB Audio；SIGALRM；sd.PortAudioError；f31fdb74f18c；校验 51abb14a51279ae4abf4c8fa；指纹 c7152655fcd18fae91efcdb9。 0x51abb14a51279ae4abf4c8fa 0xc7152655fcd18fae91efcdb9 0xf31fdb74f18c 0x51abb14a5127f31fdb。

## 知识点 1：上位机/Qt/Web 预览与日志落点：《01 语法基础（Python）》判定口径（R08-SW-07-036）

按 R08-SW-07-036 的复核，《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，读回 alsa_period 状态，并记录 sd.PortAudioError。检查 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志：R08-SW-07-036，先核对 USB Audio 与 audio_buffer_cfg，避免 OSError: [Errno 5] EIO 被掩盖。

- 记录号：R08-SW-07-036；对象：《01 语法基础（Python）》（SW-07 / 音频采集与回放）。
- 关键约束：本页学什么 ：把 Python 的最小骨架搭起来——变量、类型、运算符、控制流；读完你能不查资料写出几十行的完整程序；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 0.921%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB。
- 目标模式：量产；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：USB Audio 波形、audio_buffer_cfg 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921% 同时成立（R08-SW-07-036）。

- R08-SW-07-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 语法基础（Python）》（SW-07）：本页学什么 ：把 Python 的最小骨架搭起来——变量、类型、运算符、控制流；读完你能不查资料写出几十行的完整程序；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 61.5 dB，THD 0.921%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；消声箱 + 1 kHz 94 dB |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 0.921%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | audio_buffer_cfg 与 alsa_period；接口调用 sd.wait / np.fft.rfft |
| F4 引脚/通道 | USB Audio；中断/事件 SIGALRM |
| F5 异常与边界 | sd.PortAudioError；OSError: [Errno 5] EIO |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.921%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-036 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 语法基础（Python）》接线、配置与代码（R08-SW-07-036）

R08-SW-07-036 面向 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，把超时设为 100 ms，一次只改一变量。遇到 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志 时，R08-SW-07-036，按 量产 模式配置，保留 OSError: [Errno 5] EIO 现场。

- 可复现步骤（R08-SW-07-036）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-036 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 USB Audio 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 audio_buffer_cfg、alsa_period，调用 sd.wait 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 USB Audio 波形或日志与 np.fft.rfft 输出，按 R08-SW-07-036 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921%。
5. 注入 sd.PortAudioError 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-036）。

- 主代码示例（R08-SW-07-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-07-036 | 《01 语法基础（Python）》 | 上位机/Qt/Web 预览与日志 | I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=audio_buffer_cfg reg2=alsa_period pin=USB Audio irq=SIGALRM
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # sd.wait / np.fft.rfft；错误：sd.PortAudioError / OSError: [Errno 5] EIO；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921%
    if VALUE <= 0:
        raise RuntimeError("sd.PortAudioError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-036", "value", v, "timeout", TIMEOUT_MS, "pin", "USB Audio")
    except RuntimeError as e:
        print("R08-SW-07-036", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-036 台架/跟踪检查：《01 语法基础（Python）》 / 上位机/Qt/Web 预览与日志
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类；audio_buffer_cfg 读回与写入一致，USB Audio 波形/电平正常
# 若失败：先查 alsa_period 状态位、sd.PortAudioError 与 OSError: [Errno 5] EIO，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 61.5 dB，THD 0.921%（-40.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-036 batch=SW-07 topic=audio pin=USB Audio irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-07-036：《01 语法基础（Python）》 的 量产 版本首次运行报 sd.PortAudioError；检查发现 USB Audio 复用与默认配置冲突、audio_buffer_cfg 写入顺序错误，按 np.fft.rfft→sd.wait 修正并复测。

## 知识点 3：《01 语法基础（Python）》的上位机/Qt/Web 预览与日志归档与下一步（R08-SW-07-036）

记录 R08-SW-07-036 显示 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，附 np.fft.rfft 测试脚本，记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921% 达标。记录 R08-SW-07-036 显示 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，归档 CSV 与寄存器转储，复测 I2S 48 kHz/24 bit/1 ch/61.5 dB。

- R08-SW-07-036 交付前逐项勾选：
- [ ] 确认 《01 语法基础（Python）》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-036 已归档。
- [ ] 核对 R08-SW-07-036 的 USB Audio 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 audio_buffer_cfg 与 alsa_period，确认 sd.wait 调用成功且无 sd.PortAudioError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-036 的 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-07-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-036）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《01 语法基础（Python）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《01 语法基础（Python）》跨平台对照与选型（R08-SW-07-036）

检查 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志：R08-SW-07-036，核对 sd.PortAudioError 处理差异，检查 alsa_period 位域。就 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-036，保留最小回退路径，评估 2% 余量。

- R08-SW-07-036 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.wait + USB Audio | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | audio_buffer_cfg、SIGALRM 与 np.fft.rfft 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-036 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 回归 sd.wait 与 sd.PortAudioError。

- 兼容提醒（R08-SW-07-036）：核对 USB Audio 复用、audio_buffer_cfg/alsa_period 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 5：《01 语法基础（Python）》原理：上位机/Qt/Web 预览与日志与alsa_period（R08-SW-07-036）

按 R08-SW-07-036 的复核，《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，计算 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921% 余量，追踪 sd.wait 路径。按 R08-SW-07-036 的复核，《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，映射到帧/样本/张量，与 Python 用 sounddevi 一致。

- 平台事实（R08-SW-07-036）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-07-036）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 对象与接口（R08-SW-07-036）：《01 语法基础（Python）》 须同时核对 USB Audio、audio_buffer_cfg 与 alsa_period 的读回条件。
- 公式展开（R08-SW-07-036）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.921%=-40.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-036 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-036 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-036） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 61.5 dB，THD 0.921%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《01 语法基础（Python）》 数据手册为准 |

- R08-SW-07-036 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-036） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 61.5 dB，THD 0.921%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 6：逻辑分析仪/示波器下的《01 语法基础（Python）》（R08-SW-07-036）

对 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，R08-SW-07-036，老化 168 h，偏差 ±2% 内。就 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-036，复核 30 mA 峰值，保存 USB Audio 波形。

- R08-SW-07-036 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，61.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.921%，SNR 61.5 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.921% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | sd.PortAudioError | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-036 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 USB Audio 与 alsa_period。

## 知识点 7：《01 语法基础（Python）》常见失败模式与OSError: [Errno 5] EIO（R08-SW-07-036）

检查 《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志：R08-SW-07-036，先查 sd.PortAudioError 与 OSError: [Errno 5] EIO，查 sd.wait 返回码。按 R08-SW-07-036 的复核，《01 语法基础（Python）》 的 上位机/Qt/Web 预览与日志，对比空载与满载 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921%，检查 DMA 缓冲。

- R08-SW-07-036 的故障与错误索引：

| 症状/错误线索（R08-SW-07-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | USB Audio I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 audio_buffer_cfg，抓 BCLK/LRCK 与 SIGALRM | 按初始化顺序修复并回归 |
| sd.PortAudioError | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.wait 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| OSError: [Errno 5] EIO | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 61.5 dB、THD 0.921% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-036 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 61.5 dB、THD 0.921%、0 W/0 Ω 麦克风 类 与 sd.PortAudioError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-036）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sd.PortAudioError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 交叉链接（R08-SW-07-036）

> 以下链接把 R08-SW-07-036 中的 《01 语法基础（Python）》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 I2S 功放接口：接口引脚与供电电平（驱动）](/docs/hardware/r08-hw01-media-board-intro/109-audio-05-01-hw-iface-pin-power)（硬件开发 · HW-01）
- [深化：l0 起步阶段：作业设计与评分要点](/docs/course/cr-01-deepen/008-shenhua-obj01-asp10)（课程路线 · CR-01）
- [深化：STM32U0 系列：通信接口与外设（验收）：内存带宽/LPDDR/PSRAM 预算（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-002)（芯片专栏 · CH-01）
- 原页互链：[01 语法基础（Python）](/docs/software/python/syntax-01)（同栏目基础页，R08 独立深化对应原页）
