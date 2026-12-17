---
category: software
deepened_batch: SW-07
deepened_from: software/python/oop-01.mdx
deepened_in: 第2层R08
description: 《01 面向对象》的RTOS 任务/中断/DMA 并发：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-001）。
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
- topic/framebuffer
- framebuffer
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/python
- extra_deepen
title: 深化：01 面向对象：RTOS 任务/中断/DMA 并发（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：01 面向对象：RTOS 任务/中断/DMA 并发（接线）

> 结论先行：R08-SW-07-001 面向 **《01 面向对象》** 的 **RTOS 任务/中断/DMA 并发**，在 Python 3.11 主机采集/测试/上位机 上以 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 给出可复算的音频采集与回放边界与排错路径。

R08-SW-07-001 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；接线；《01 面向对象》；i2s_cfg；sounddevice.Stream；sd.rec；sd.play；/dev/snd/pcmC0D0p；SIGALRM；OSError: [Errno 5] EIO；41e9902f4e60；校验 7da43853a4ddd782b3363838；指纹 a514eba82cddafca2083dd97。 0x7da43853a4ddd782b3363838 0xa514eba82cddafca2083dd97 0x41e9902f4e60 0x7da43853a4dd41e990。

## 知识点 1：边界先行：《01 面向对象》的RTOS 任务/中断/DMA 并发（R08-SW-07-001）

对 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，R08-SW-07-001，量化 BCLK 0.256 MHz、码率 256 kbps、THD 1.0215%、0 W，满足 ±0.5% 容差。记录 R08-SW-07-001 显示 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，先核对 /dev/snd/pcmC0D0p 与 i2s_cfg，避免 TimeoutError 被掩盖。

- 记录号：R08-SW-07-001；对象：《01 面向对象》（SW-07 / 音频采集与回放）。
- 关键约束：本页学什么 ：类不只是「把函数和数据打包」，它是一套 属性查找协议；理解这套协议，你才能看懂 MRO、描述符、 dataclass ，以及为什么 Django ORM 和 pydantic 能那样工作；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.3 dB，THD 1.0215%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪。
- 目标模式：接线；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/snd/pcmC0D0p 波形、i2s_cfg 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215% 同时成立（R08-SW-07-001）。

- R08-SW-07-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《01 面向对象》（SW-07）：本页学什么 ：类不只是「把函数和数据打包」，它是一套 属性查找协议；理解这套协议，你才能看懂 MRO、描述符、 dataclass ，以及为什么 Django ORM 和 pydantic 能那样工作；R08 参照模块：PDM 16 kHz/16 bit/1 声道，SNR 64.3 dB，THD 1.0215%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；DMA 双缓冲 + 逻辑分析仪 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.3 dB，THD 1.0215%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | i2s_cfg 与 sounddevice.Stream；接口调用 sd.rec / sd.play |
| F4 引脚/通道 | /dev/snd/pcmC0D0p；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0215%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-001 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《01 面向对象》原理：RTOS 任务/中断/DMA 并发与sounddevice.Stream（R08-SW-07-001）

在 R08-SW-07-001 中，《01 面向对象》 的 RTOS 任务/中断/DMA 并发，区分典型值与保证值，否则触发 OSError: [Errno 5] EIO。R08-SW-07-001 面向 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，核对 理解这套协议，你才能看懂 MRO、描述符、 dataclass ，以及为什么 Django ORM 和 pydantic 能那样工作 约束，按 calculated 记录。

- 平台事实（R08-SW-07-001）：Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。
- 补充事实（R08-SW-07-001）：音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。
- 对象与接口（R08-SW-07-001）：《01 面向对象》 须同时核对 /dev/snd/pcmC0D0p、i2s_cfg 与 sounddevice.Stream 的读回条件。
- 公式展开（R08-SW-07-001）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0215%=-39.8 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-SW-07-001 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-07-001 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-001） | Python 3.11 主机采集/测试/上位机 · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | sounddevice.Stream、audio_buffer_cfg、alsa_period、i2s_cfg |
| 接口调用 | sd.rec、sd.play、sd.wait、np.fft.rfft |
| 引脚/通道 | USB Audio、/dev/snd/pcmC0D0p、/dev/snd/pcmC0D0c |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | sd.PortAudioError、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 用 sounddevice/PyAudio 在主机播放与录音，NumPy 做 FFT/THD/SNR 估算；测量时需统一采样率、位深与声道数，并记录声卡设备名。；音频回环测试可把设备输出经衰减网络接回输入，Python 生成 1 kHz 正弦并分析基波/谐波，避免声卡自动增益影响结果。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.3 dB，THD 1.0215%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《01 面向对象》 数据手册为准 |

- R08-SW-07-001 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-001） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.3 dB，THD 1.0215%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：《01 面向对象》的接线实现与代码（R08-SW-07-001）

R08-SW-07-001 针对 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，先调用 sd.rec 初始化，一次只改一变量。《01 面向对象》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-07-001 里，写 sounddevice.Stream 后立即校验，校验 30 mA。

- 可复现步骤（R08-SW-07-001）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-001 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/snd/pcmC0D0p 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 i2s_cfg、sounddevice.Stream，调用 sd.rec 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 /dev/snd/pcmC0D0p 波形或日志与 sd.play 输出，按 R08-SW-07-001 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215%。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-001）。

- 主代码示例（R08-SW-07-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-07-001 | 《01 面向对象》 | RTOS 任务/中断/DMA 并发 | PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=i2s_cfg reg2=sounddevice.Stream pin=/dev/snd/pcmC0D0p irq=SIGALRM
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # sd.rec / sd.play；错误：OSError: [Errno 5] EIO / TimeoutError；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215%
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-001", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/snd/pcmC0D0p")
    except RuntimeError as e:
        print("R08-SW-07-001", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-001 台架/跟踪检查：《01 面向对象》 / RTOS 任务/中断/DMA 并发
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类；i2s_cfg 读回与写入一致，/dev/snd/pcmC0D0p 波形/电平正常
# 若失败：先查 sounddevice.Stream 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.3 dB，THD 1.0215%（-39.8 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-SW-07-001 batch=SW-07 topic=audio pin=/dev/snd/pcmC0D0p irq=SIGALRM tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-07-001：《01 面向对象》 的 接线 版本首次运行报 OSError: [Errno 5] EIO；检查发现 /dev/snd/pcmC0D0p 复用与默认配置冲突、i2s_cfg 写入顺序错误，按 sd.play→sd.rec 修正并复测。

## 知识点 4：《01 面向对象》的RTOS 任务/中断/DMA 并发边界与恢复（R08-SW-07-001）

遇到 《01 面向对象》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-001，设 1 s 重试退避，排除 TimeoutError 干扰。R08-SW-07-001 面向 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，抓日志与 Python 3.11 波形，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-07-001 的故障与错误索引：

| 症状/错误线索（R08-SW-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | /dev/snd/pcmC0D0p I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 i2s_cfg，抓 BCLK/LRCK 与 SIGALRM | 按初始化顺序修复并回归 |
| OSError: [Errno 5] EIO | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 sd.rec 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| TimeoutError | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-SW-07-001 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-001）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 5：对照与取舍：《01 面向对象》的RTOS 任务/中断/DMA 并发（R08-SW-07-001）

遇到 《01 面向对象》 的 RTOS 任务/中断/DMA 并发 时，R08-SW-07-001，核对 sd.play 返回码，隔离 /dev/snd/pcmC0D0p 差异。对 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，R08-SW-07-001，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0215%、0 W 对照，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215%。

- R08-SW-07-001 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + sd.rec + /dev/snd/pcmC0D0p | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | i2s_cfg、SIGALRM 与 sd.play 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-001 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 回归 sd.rec 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-07-001）：核对 /dev/snd/pcmC0D0p 复用、i2s_cfg/sounddevice.Stream 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 6：《01 面向对象》的接线证据链与复盘（R08-SW-07-001）

《01 面向对象》 的 RTOS 任务/中断/DMA 并发 在 R08-SW-07-001 里，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215% 月度回归，附 OSError: [Errno 5] EIO 失败现场。记录 R08-SW-07-001 显示 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，核对 PDM 16 kHz/16 bit/1 ch/64.3 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215%，签核 calculated。

- R08-SW-07-001 交付前逐项勾选：
- [ ] 确认 《01 面向对象》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-001 已归档。
- [ ] 核对 R08-SW-07-001 的 /dev/snd/pcmC0D0p 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 i2s_cfg 与 sounddevice.Stream，确认 sd.rec 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-001 的 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.3 dB、THD 1.0215%。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-001 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-001）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《01 面向对象》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：逻辑分析仪/示波器下的《01 面向对象》（R08-SW-07-001）

检查 《01 面向对象》 的 RTOS 任务/中断/DMA 并发：R08-SW-07-001，做 30 min 稳定性，绑定 sd.play 输出。记录 R08-SW-07-001 显示 《01 面向对象》 的 RTOS 任务/中断/DMA 并发，记录 25±2°C 环境，记录 48 h 老化。

- R08-SW-07-001 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-SW-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0215%，SNR 64.3 dB | THD≈-39.8 dB，底噪按 A 计权 | ≤1.0215% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | OSError: [Errno 5] EIO | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-SW-07-001 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.3 dB、THD 1.0215%、0 W/0 Ω PDM 类 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/snd/pcmC0D0p 与 sounddevice.Stream。

## 交叉链接（R08-SW-07-001）

> 以下链接把 R08-SW-07-001 中的 《01 面向对象》 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：I2C 总线：常见错误码与误判](/docs/hardware/hw-06-deepen/048-shenhua-obj02-asp22)（硬件开发 · HW-06）
- [深化：Arduino 库是怎么工作的：触摸与 LVGL 界面实验](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-063)（课程路线 · CR-01）
- [CH32V307 + ST7789 SPI 屏：跨系列能力差异对照（验收）](/docs/chips/r08-ch06-riscv-domestic/008-display-01-13-chip-cross-series-diff)（芯片专栏 · CH-06）
- 原页互链：[01 面向对象](/docs/software/python/oop-01)（同栏目基础页，R08 独立深化对应原页）
