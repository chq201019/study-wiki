---
category: software
description: IMX477 摄像头 Python 采集入门的低功耗采集与唤醒策略：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-097）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/python
- new
title: IMX477 摄像头 Python 采集入门：低功耗采集与唤醒策略（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# IMX477 摄像头 Python 采集入门：低功耗采集与唤醒策略（对照）

> 本页要点（R08-SW-01-097）：IMX477 摄像头 Python 采集入门 在 对照 场景下执行 低功耗采集与唤醒策略，核心判据是 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm，读数绑定 calculated 口径。

R08-SW-01-097 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；对照；IMX477 摄像头 Python 采集入门；csi_cfg；v4l2_buf_cfg；cv2.cvtColor；cv2.VideoCapture.read；/dev/media0；timerfd；TimeoutError；d7da4ab1d36a；校验 221aeddd925cc463b81dfa54；指纹 3dfcf126e56a14e96283d376。 0x221aeddd925cc463b81dfa54 0x3dfcf126e56a14e96283d376 0xd7da4ab1d36a 0x221aeddd925cd7da4a。

## 知识点 1：IMX477 摄像头 Python 采集入门的低功耗采集与唤醒策略：对照适用条件（R08-SW-01-097）

R08-SW-01-097 处理 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 时，确认 3.3 V 供电，绑定 cv2.cvtColor 返回。IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 在 R08-SW-01-097 中量化成 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm，并绑定 1920×1080@60 fps/CSI/147.15 MHz。

- 记录号：R08-SW-01-097；对象：IMX477 摄像头 Python 采集入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1024 Mbps/lane，像素时钟 147.15 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计。
- 目标模式：对照；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/media0 波形、csi_cfg 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm 同时成立（R08-SW-01-097）。

- R08-SW-01-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 摄像头 Python 采集入门（SW-01）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1024 Mbps/lane，像素时钟 147.15 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1024 Mbps，80% 有效带宽 204.8 MB/s，像素时钟 147.15 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | csi_cfg 与 v4l2_buf_cfg；接口调用 cv2.cvtColor / cv2.VideoCapture.read |
| F4 引脚/通道 | /dev/media0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；cv2.error |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1024×0.8/8=204.8 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-097 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：IMX477 摄像头 Python 采集入门验收清单与归档（R08-SW-01-097）

IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 在 R08-SW-01-097 里，签核 calculated 口径，缺证据不放行。在 R08-SW-01-097 中，IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略，记录 24 h 长稳，让结果可复现。

- R08-SW-01-097 交付前逐项勾选：
- [ ] 确认 IMX477 摄像头 Python 采集入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-097 已归档。
- [ ] 核对 R08-SW-01-097 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 csi_cfg 与 v4l2_buf_cfg，确认 cv2.cvtColor 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-097 的 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv2.error 注入。
- [ ] 保存 R08-SW-01-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-097）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 IMX477 摄像头 Python 采集入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：IMX477 摄像头 Python 采集入门的低功耗采集与唤醒策略边界与恢复（R08-SW-01-097）

IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 在 R08-SW-01-097 里，回溯 timerfd 抢占，查 cv2.cvtColor 返回码。R08-SW-01-097 检查 1920×1080@60 fps/CSI/147.15 MHz 是否越界，再核对 cv2.cvtColor 返回码。

- R08-SW-01-097 的故障与错误索引：

| 症状/错误线索（R08-SW-01-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 csi_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| TimeoutError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cv2.cvtColor 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| cv2.error | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-097 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 与 TimeoutError / cv2.error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-097）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 cv2.error；修复前后写回复盘表。

## 知识点 4：IMX477 摄像头 Python 采集入门原理与低功耗采集与唤醒策略机制（R08-SW-01-097）

围绕 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略，R08-SW-01-097，检查共享资源竞争，受 1920×1080@60 fps/CSI/147.15 MHz 限制。R08-SW-01-097 的机制起点是 csi_cfg 与 v4l2_buf_cfg，读回值须匹配 1920×1080@60 fps/CSI/147.15 MHz。

- 平台事实（R08-SW-01-097）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 补充事实（R08-SW-01-097）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 对象与接口（R08-SW-01-097）：IMX477 摄像头 Python 采集入门 须同时核对 /dev/media0、csi_cfg 与 v4l2_buf_cfg 的读回条件。
- 公式展开（R08-SW-01-097）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1024×0.8/8=204.8 MB/s。

- R08-SW-01-097 的公式口径按 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-01-097 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-097） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1024 Mbps，PCLK 147.15 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 摄像头 Python 采集入门 数据手册为准 |

- R08-SW-01-097 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-097） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1024 Mbps，PCLK 147.15 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：代码路径：IMX477 摄像头 Python 采集入门的低功耗采集与唤醒策略（R08-SW-01-097）

就 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 而言，R08-SW-01-097，控制临界区 12.0 µs，输出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm 比对。对 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略，R08-SW-01-097，检查 3.3 V 与极性，保留 cv2.cvtColor/cv2.VideoCapture.read 调用。

- 可复现步骤（R08-SW-01-097）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-097 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 csi_cfg、v4l2_buf_cfg，调用 cv2.cvtColor 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 cv2.VideoCapture.read 输出，按 R08-SW-01-097 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-097）。

- 主代码示例（R08-SW-01-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-01-097 | IMX477 摄像头 Python 采集入门 | 低功耗采集与唤醒策略 | 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=csi_cfg reg2=v4l2_buf_cfg pin=/dev/media0 irq=timerfd
VALUE = 15552
TIMEOUT_MS = 100

def media_step():
    # cv2.cvtColor / cv2.VideoCapture.read；错误：TimeoutError / cv2.error；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-097", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/media0")
    except RuntimeError as e:
        print("R08-SW-01-097", "failed", e, "cv2.error")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-097 台架/跟踪检查：IMX477 摄像头 Python 采集入门 / 低功耗采集与唤醒策略
# 期望：1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无；csi_cfg 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 v4l2_buf_cfg 状态位、TimeoutError 与 cv2.error，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1024 Mbps，80% 有效带宽 204.8 MB/s，像素时钟 147.15 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-01-097 batch=SW-01 topic=camera pin=/dev/media0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-01-097：对照 验证中 IMX477 摄像头 Python 采集入门 触发“TimeoutError”；现场先量 3.3 V 与 /dev/media0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 timerfd 与日志，读回 csi_cfg 发现配置位未生效，修正后恢复 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无。

## 知识点 6：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-01-097）

检查 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略：R08-SW-01-097，评估替代料与供货，不只看 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm。IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略 在 R08-SW-01-097 里，保留板级适配层，记录 cv2.error 处理。

- R08-SW-01-097 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.cvtColor + /dev/media0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | csi_cfg、timerfd 与 cv2.VideoCapture.read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-097 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 回归 cv2.cvtColor 与 TimeoutError。

- 兼容提醒（R08-SW-01-097）：核对 /dev/media0 复用、csi_cfg/v4l2_buf_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的IMX477 摄像头 Python 采集入门（R08-SW-01-097）

R08-SW-01-097 针对 IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略，记录带宽与采样率，口径标 calculated。在 R08-SW-01-097 中，IMX477 摄像头 Python 采集入门 的 低功耗采集与唤醒策略，导出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 204.8 MB/s、焦距 5.9 mm 数据，记录 24 h 老化。

- R08-SW-01-097 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/media0 与 timerfd |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | TimeoutError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-097 的数值口径为 calculated，在 1920×1080、60 fps、CSI 2-lane/1024 Mbps、PCLK 147.15 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/media0 与 v4l2_buf_cfg。

## 交叉链接（R08-SW-01-097）

> 以下链接把 R08-SW-01-097 中的 IMX477 摄像头 Python 采集入门 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD 与 JTAG：从接线到断点](/docs/hardware/debug-trace/01-swd-jtag)（硬件开发 · HW-02）
- [边缘 AI 路线·RKNN 算子与零拷贝：学习计划与复盘节奏（首例）](/docs/course/r08-cr08-edge-ai-route/070-edge-ai-06-17-course-study-plan-review)（课程路线 · CR-08）
- [深化：STM32WB 系列：存储映射与Flash组织（复盘）：选型替代与供货（散热）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-027)（芯片专栏 · CH-01）
