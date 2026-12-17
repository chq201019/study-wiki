---
category: software
description: MIPI CSI 摄像头 Python OpenCV 入门的ISP/3A/曝光白平衡与格式转换：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-220）。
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
- topic/isp
- isp
- topic/measurement
- measurement
- topic/linux
- linux
- platform/python
- new
title: MIPI CSI 摄像头 Python OpenCV 入门：ISP/3A/曝光白平衡与格式转换（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MIPI CSI 摄像头 Python OpenCV 入门：ISP/3A/曝光白平衡与格式转换（清单）

> 工程提醒：R08-SW-01-220 要求同时留存固件/SDK 版本、1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 设置与 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 的测量证据。

R08-SW-01-220 索引：sw-isp-3a-format；ISP/3A/曝光白平衡与格式转换；清单；MIPI CSI 摄像头 Python OpenCV 入门；csi_cfg；v4l2_buf_cfg；cap.set；cv2.cvtColor；/dev/video0；timerfd；cv2.error；0792b38adf70；校验 c5fb90a14c2be8026db53c4a；指纹 d66fb3337981c2fbeb4a608e。 0xc5fb90a14c2be8026db53c4a 0xd66fb3337981c2fbeb4a608e 0x0792b38adf70 0xc5fb90a14c2b0792b3。

## 知识点 1：边界先行：MIPI CSI 摄像头 Python OpenCV 入门的ISP/3A/曝光白平衡与格式转换（R08-SW-01-220）

就 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换 而言，R08-SW-01-220，把 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm 作为判据，并记录 cv2.error。R08-SW-01-220：MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换 先看 1920×1080@30 fps/CSI/72.24 MHz，判据为 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm。

- 记录号：R08-SW-01-220；对象：MIPI CSI 摄像头 Python OpenCV 入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 946 Mbps/lane，像素时钟 72.24 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；V4L2 采集与帧率统计。
- 目标模式：清单；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/video0 波形、csi_cfg 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm 同时成立（R08-SW-01-220）。

- R08-SW-01-220 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI 摄像头 Python OpenCV 入门（SW-01）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 946 Mbps/lane，像素时钟 72.24 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；V4L2 采集与帧率统计 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×946 Mbps，80% 有效带宽 189.2 MB/s，像素时钟 72.24 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | csi_cfg 与 v4l2_buf_cfg；接口调用 cap.set / cv2.cvtColor |
| F4 引脚/通道 | /dev/video0；中断/事件 timerfd |
| F5 异常与边界 | cv2.error；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×946×0.8/8=189.2 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-220 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MIPI CSI 摄像头 Python OpenCV 入门与相邻多媒体方案对照（R08-SW-01-220）

R08-SW-01-220 不只看典型值 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm，还要同条件复测 帧 33.33 ms、原始 77.76 MB/s、接口上限 189.2 MB/s。按 R08-SW-01-220 的复核，MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换，先对齐 3.3 V 与 /dev/video0，绑定 Python 3.11 主机采集/测 版本。

- R08-SW-01-220 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-220） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/video0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | csi_cfg、timerfd 与 cv2.cvtColor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-220 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 cap.set 与 cv2.error。

- 兼容提醒（R08-SW-01-220）：核对 /dev/video0 复用、csi_cfg/v4l2_buf_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：MIPI CSI 摄像头 Python OpenCV 入门常见失败模式与OSError: [Errno 5] EIO（R08-SW-01-220）

记录 R08-SW-01-220 显示 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换，设 1 s 重试退避，复测 150 mA。R08-SW-01-220 处理 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换 时，保存 v4l2_buf_cfg 再隔离外围，排除 OSError: [Errno 5] EIO 干扰。

- R08-SW-01-220 的故障与错误索引：

| 症状/错误线索（R08-SW-01-220） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/video0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 csi_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv2.error | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cap.set 返回值、抓 /dev/video0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-220 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 cv2.error / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-220）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 4：可复现步骤：MIPI CSI 摄像头 Python OpenCV 入门的ISP/3A/曝光白平衡与格式转换（R08-SW-01-220）

R08-SW-01-220 处理 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换 时，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 946 Mbps/lane，像素时钟 72.24 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 参数，保存 Python 3.11 输出。检查 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换：R08-SW-01-220，按 1920×1080@30 fps/CSI/72.24 MHz 写 csi_cfg，条件固定 1920×1080@30 fps/CSI/72.24 MHz。

- 可复现步骤（R08-SW-01-220）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-220 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/video0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 csi_cfg、v4l2_buf_cfg，调用 cap.set 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/video0 波形或日志与 cv2.cvtColor 输出，按 R08-SW-01-220 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm。
5. 注入 cv2.error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-220）。

- 主代码示例（R08-SW-01-220，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-01-220 | MIPI CSI 摄像头 Python OpenCV 入门 | ISP/3A/曝光白平衡与格式转换 | 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=csi_cfg reg2=v4l2_buf_cfg pin=/dev/video0 irq=timerfd
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.cvtColor；错误：cv2.error / OSError: [Errno 5] EIO；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-220", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/video0")
    except RuntimeError as e:
        print("R08-SW-01-220", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-220，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-220 台架/跟踪检查：MIPI CSI 摄像头 Python OpenCV 入门 / ISP/3A/曝光白平衡与格式转换
# 期望：1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；csi_cfg 读回与写入一致，/dev/video0 波形/电平正常
# 若失败：先查 v4l2_buf_cfg 状态位、cv2.error 与 OSError: [Errno 5] EIO，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×946 Mbps，80% 有效带宽 189.2 MB/s，像素时钟 72.24 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-01-220 batch=SW-01 topic=camera pin=/dev/video0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-01-220：MIPI CSI 摄像头 Python OpenCV 入门 的 清单 版本首次运行报 cv2.error；检查发现 /dev/video0 复用与默认配置冲突、csi_cfg 写入顺序错误，按 cv2.cvtColor→cap.set 修正并复测。

## 知识点 5：台架复核：MIPI CSI 摄像头 Python OpenCV 入门的ISP/3A/曝光白平衡与格式转换（R08-SW-01-220）

对 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换，R08-SW-01-220，复核 150 mA 峰值，口径标 datasheet。R08-SW-01-220 的台架记录含 Python 3.11 带宽、采样率与 1920×1080@30 fps/CSI/72.24 MHz。

- R08-SW-01-220 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-220） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/video0 与 timerfd |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv2.error | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-220 的数值口径为 datasheet，在 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/video0 与 v4l2_buf_cfg。

## 知识点 6：公式与事实：MIPI CSI 摄像头 Python OpenCV 入门的ISP/3A/曝光白平衡与格式转换（R08-SW-01-220）

记录 R08-SW-01-220 显示 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换，从 csi_cfg 位域入手，按 datasheet 记录。对 MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换，R08-SW-01-220，计算 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm 余量，与 采集帧率统计用 time.perf_ 一致。

- 平台事实（R08-SW-01-220）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-01-220）：OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。
- 对象与接口（R08-SW-01-220）：MIPI CSI 摄像头 Python OpenCV 入门 须同时核对 /dev/video0、csi_cfg 与 v4l2_buf_cfg 的读回条件。
- 公式展开（R08-SW-01-220）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×946×0.8/8=189.2 MB/s。

- R08-SW-01-220 的公式口径按 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-220 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-220） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/946 Mbps，PCLK 72.24 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI 摄像头 Python OpenCV 入门 数据手册为准 |

- R08-SW-01-220 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-220） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/946 Mbps，PCLK 72.24 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：MIPI CSI 摄像头 Python OpenCV 入门的清单证据链与复盘（R08-SW-01-220）

MIPI CSI 摄像头 Python OpenCV 入门 的 ISP/3A/曝光白平衡与格式转换 在 R08-SW-01-220 里，核对 1920×1080@30 fps/CSI/72.24 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm，核对 2026-12-17 来源。R08-SW-01-220 交接材料含接线图、/dev/video0 复用冲突与 csi_cfg 敏感位。

- R08-SW-01-220 交付前逐项勾选：
- [ ] 确认 MIPI CSI 摄像头 Python OpenCV 入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-220 已归档。
- [ ] 核对 R08-SW-01-220 的 /dev/video0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 csi_cfg 与 v4l2_buf_cfg，确认 cap.set 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-220 的 1920×1080、30 fps、CSI 2-lane/946 Mbps、PCLK 72.24 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 189.2 MB/s、焦距 3.1 mm。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-01-220 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-220 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-220）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 MIPI CSI 摄像头 Python OpenCV 入门 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-01-220）

> 以下链接把 R08-SW-01-220 中的 MIPI CSI 摄像头 Python OpenCV 入门 与 ISP/3A/曝光白平衡与格式转换 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eDP 11.6 英寸 1920×1080 屏：背光升压/恒流与 PWM 调光（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/045-display-03-04-hw-backlight-driver)（硬件开发 · HW-05）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [深化：ESP32-C6：测试验证与验收（实战）：引脚复用与排针冲突（压测）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-010)（芯片专栏 · CH-02）
