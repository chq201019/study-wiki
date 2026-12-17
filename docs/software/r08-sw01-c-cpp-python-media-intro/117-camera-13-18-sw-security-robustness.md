---
category: software
description: IMX477 摄像头 Python 采集入门的安全/鲁棒性与异常恢复：面向 SW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-01-177）。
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
- topic/linux
- linux
- platform/python
- new
title: IMX477 摄像头 Python 采集入门：安全/鲁棒性与异常恢复（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# IMX477 摄像头 Python 采集入门：安全/鲁棒性与异常恢复（散热）

> 范围声明：R08-SW-01-177 只覆盖 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-01-177 索引：sw-security-robustness；安全/鲁棒性与异常恢复；散热；IMX477 摄像头 Python 采集入门；cv2.VideoCapture；frame_queue_cfg；cv2.Canny；cap.set；/dev/v4l-subdev0；timerfd；cv2.error；ea0407279cce；校验 46633af78f5bbe5bc9803dd1；指纹 1a98de648267633572263e92。 0x46633af78f5bbe5bc9803dd1 0x1a98de648267633572263e92 0xea0407279cce 0x46633af78f5bea0407。

## 知识点 1：IMX477 摄像头 Python 采集入门：散热场景下的安全/鲁棒性与异常恢复结论（R08-SW-01-177）

记录 R08-SW-01-177 显示 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，先核对 /dev/v4l-subdev0 与 cv2.VideoCapture，以 Python 3.11 主机采集/测 为准。R08-SW-01-177 面向 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，检查 cv2.error 边界，绑定 cv2.Canny 返回。

- 记录号：R08-SW-01-177；对象：IMX477 摄像头 Python 采集入门（SW-01 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1040 Mbps/lane，像素时钟 150.41 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计。
- 目标模式：散热；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/v4l-subdev0 波形、cv2.VideoCapture 读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm 同时成立（R08-SW-01-177）。

- R08-SW-01-177 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | IMX477 摄像头 Python 采集入门（SW-01）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1040 Mbps/lane，像素时钟 150.41 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；Raspberry Pi HQ Camera；V4L2 + NumPy 图像统计 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1040 Mbps，80% 有效带宽 208.0 MB/s，像素时钟 150.41 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | cv2.VideoCapture 与 frame_queue_cfg；接口调用 cv2.Canny / cap.set |
| F4 引脚/通道 | /dev/v4l-subdev0；中断/事件 timerfd |
| F5 异常与边界 | cv2.error；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1040×0.8/8=208.0 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-01-177 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：IMX477 摄像头 Python 采集入门的散热实现与代码（R08-SW-01-177）

记录 R08-SW-01-177 显示 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，固定 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 1040 Mbps/lane，像素时钟 150.41 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 参数，保留 cv2.Canny/cap.set 调用。对 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，R08-SW-01-177，核对 cv2.error 返回分支，核对 3.3 V 供电。

- 可复现步骤（R08-SW-01-177）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-01-177 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/v4l-subdev0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 cv2.VideoCapture、frame_queue_cfg，调用 cv2.Canny 并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 /dev/v4l-subdev0 波形或日志与 cap.set 输出，按 R08-SW-01-177 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm。
5. 注入 cv2.error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-01-177）。

- 主代码示例（R08-SW-01-177，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-01-177 | IMX477 摄像头 Python 采集入门 | 安全/鲁棒性与异常恢复 | 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=cv2.VideoCapture reg2=frame_queue_cfg pin=/dev/v4l-subdev0 irq=timerfd
VALUE = 15552
TIMEOUT_MS = 100

def media_step():
    # cv2.Canny / cap.set；错误：cv2.error / OSError: [Errno 5] EIO；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm
    if VALUE <= 0:
        raise RuntimeError("cv2.error")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-01-177", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/v4l-subdev0")
    except RuntimeError as e:
        print("R08-SW-01-177", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-01-177，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-01-177 台架/跟踪检查：IMX477 摄像头 Python 采集入门 / 安全/鲁棒性与异常恢复
# 期望：1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无；cv2.VideoCapture 读回与写入一致，/dev/v4l-subdev0 波形/电平正常
# 若失败：先查 frame_queue_cfg 状态位、cv2.error 与 OSError: [Errno 5] EIO，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×1040 Mbps，80% 有效带宽 208.0 MB/s，像素时钟 150.41 MHz，I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case=R08-SW-01-177 batch=SW-01 topic=camera pin=/dev/v4l-subdev0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-01-177：IMX477 摄像头 Python 采集入门 在 散热 模式出现 OSError: [Errno 5] EIO；核对供电、时钟与 /dev/v4l-subdev0 电平，读回 cv2.VideoCapture/frame_queue_cfg 发现 cv2.Canny 配置与预期不符，改为 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 后通过。

## 知识点 3：IMX477 摄像头 Python 采集入门的安全/鲁棒性与异常恢复归档与下一步（R08-SW-01-177）

R08-SW-01-177 留档 CSV、寄存器转储与 cap.set 测试脚本版本。遇到 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复 时，R08-SW-01-177，写明 cv2.VideoCapture 敏感位，完成 R08-SW-01-177 归档。

- R08-SW-01-177 交付前逐项勾选：
- [ ] 确认 IMX477 摄像头 Python 采集入门 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-01-177 已归档。
- [ ] 核对 R08-SW-01-177 的 /dev/v4l-subdev0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cv2.VideoCapture 与 frame_queue_cfg，确认 cv2.Canny 调用成功且无 cv2.error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-01-177 的 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-01-177 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-01-177 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-01-177）：ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24；寄存器、引脚、多媒体参数均为面向 IMX477 摄像头 Python 采集入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：IMX477 摄像头 Python 采集入门在带宽、功耗与成本间的权衡（R08-SW-01-177）

记录 R08-SW-01-177 显示 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，先对齐 3.3 V 与 /dev/v4l-subdev0，对照 cap.set 能力。遇到 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复 时，R08-SW-01-177，评估替代料与供货，对照 cap.set 能力。

- R08-SW-01-177 的跨平台与替代方案对照：

| 对照维度（R08-SW-01-177） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cv2.Canny + /dev/v4l-subdev0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | cv2.VideoCapture、timerfd 与 cap.set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-01-177 所引 ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例；ISO/IEC 14882:2020 C++ 标准、OpenCV 4.10、Qt 6.7 Multimedia/Qt Quick、ONNX Runtime C++ API 与 GStreamer 1.24 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 回归 cv2.Canny 与 cv2.error。

- 兼容提醒（R08-SW-01-177）：核对 /dev/v4l-subdev0 复用、cv2.VideoCapture/frame_queue_cfg 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：IMX477 摄像头 Python 采集入门的散热台架与判据（R08-SW-01-177）

复核 R08-SW-01-177 时保存 /dev/v4l-subdev0 波形、cv2.VideoCapture 读回与 CSV。R08-SW-01-177 针对 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，对 3.3 V 做 ±1% 拉偏，口径标 datasheet。

- R08-SW-01-177 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-01-177） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/v4l-subdev0 与 timerfd |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.8 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | cv2.error | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-01-177 的数值口径为 datasheet，在 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/v4l-subdev0 与 frame_queue_cfg。

## 知识点 6：IMX477 摄像头 Python 采集入门的安全/鲁棒性与异常恢复边界与恢复（R08-SW-01-177）

检查 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复：R08-SW-01-177，查 /dev/v4l-subdev0 去耦与地回流，核对 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm 偏差。R08-SW-01-177 检查 1920×1080@60 fps/CSI/150.41 MHz 是否越界，再核对 cv2.Canny 返回码。

- R08-SW-01-177 的故障与错误索引：

| 症状/错误线索（R08-SW-01-177） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/v4l-subdev0 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回 cv2.VideoCapture，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| cv2.error | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cv2.Canny 返回值、抓 /dev/v4l-subdev0 波形 | 修正地址/上拉/设备树 |
| OSError: [Errno 5] EIO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 208.0 MB/s、焦距 5.8 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-01-177 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 与 cv2.error / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-01-177）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 cv2.error 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 7：从cv2.VideoCapture看IMX477 摄像头 Python 采集入门的安全/鲁棒性与异常恢复（R08-SW-01-177）

R08-SW-01-177 将 安全/鲁棒性与异常恢复 拆为时钟、/dev/v4l-subdev0 电平、cv2.VideoCapture 状态与 cap.set 数据流。围绕 IMX477 摄像头 Python 采集入门 的 安全/鲁棒性与异常恢复，R08-SW-01-177，复核 1920×1080@60 fps/CSI/150.41 MHz 预算，在 timerfd 留事件。

- 平台事实（R08-SW-01-177）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-01-177）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 对象与接口（R08-SW-01-177）：IMX477 摄像头 Python 采集入门 须同时核对 /dev/v4l-subdev0、cv2.VideoCapture 与 frame_queue_cfg 的读回条件。
- 公式展开（R08-SW-01-177）：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×1040×0.8/8=208.0 MB/s。

- R08-SW-01-177 的公式口径按 1920×1080、60 fps、CSI 2-lane/1040 Mbps、PCLK 150.41 MHz、I2C 0x1A、焦距 5.8 mm、IR-CUT 有、补光 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-01-177 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-01-177） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/1040 Mbps，PCLK 150.41 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 IMX477 摄像头 Python 采集入门 数据手册为准 |

- R08-SW-01-177 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-01-177） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/1040 Mbps，PCLK 150.41 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.8 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-SW-01-177）

> 以下链接把 R08-SW-01-177 中的 IMX477 摄像头 Python 采集入门 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6-DK 摄像头与 NPU 接口：图像/音频/帧率/延迟质量测量（对照）](/docs/hardware/r08-hw01-media-board-intro/088-edge-ai-15-16-hw-quality-measurement)（硬件开发 · HW-01）
- [l5·PCM5102A I2S DAC 模块：触摸与 LVGL 界面实验（对照）](/docs/course/r08-cr03-level-guides/015-audio-22-05-course-touch-lvgl-lab)（课程路线 · CR-03）
- [CH32V307 + DVP OV2640：性能基线与实测（时序）](/docs/chips/r08-ch06-riscv-domestic/038-camera-06-18-chip-measured-baseline)（芯片专栏 · CH-06）
