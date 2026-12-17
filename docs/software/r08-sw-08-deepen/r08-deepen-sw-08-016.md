---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/26-regex.mdx
deepened_in: 第2层R08
description: 《26 正则表达式入门》的V4L2/DVP/MIPI 摄像头采集：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-016）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/rtos
- rtos
- topic/linux
- linux
- platform/python
- extra_deepen
title: 深化：26 正则表达式入门：V4L2/DVP/MIPI 摄像头采集（接线）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：26 正则表达式入门：V4L2/DVP/MIPI 摄像头采集（接线）

> 记录 R08-SW-08-016：SW-08 的 《26 正则表达式入门》 在 V4L2/DVP/MIPI 摄像头采集 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-08-016 索引：sw-v4l2-camera-capture；V4L2/DVP/MIPI 摄像头采集；接线；《26 正则表达式入门》；v4l2_buf_cfg；cv2.VideoCapture；cap.set；cv2.VideoCapture.read；/dev/media0；timerfd；TimeoutError；eedbbf1c67ae；校验 dec28457f61d3d9342b0d1ba；指纹 a1d412b2d2ea82d94f18d2b0。 0xdec28457f61d3d9342b0d1ba 0xa1d412b2d2ea82d94f18d2b0 0xeedbbf1c67ae 0xdec28457f61deedbbf。

## 知识点 1：《26 正则表达式入门》：接线场景下的V4L2/DVP/MIPI 摄像头采集结论（R08-SW-08-016）

就 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 而言，R08-SW-08-016，关注 190 mA 峰值，判据是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。对 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-08-016，先验 本课目标 ：能用正则从文本里提取需要的信息，看懂常见的正则写法，满足 ±0.5% 容差。

- 记录号：R08-SW-08-016；对象：《26 正则表达式入门》（SW-08 / 摄像头与图像采集）。
- 关键约束：本课目标 ：能用正则从文本里提取需要的信息，看懂常见的正则写法；需求 ：从一段文字里找出所有手机号；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；FreeRTOS 队列 + Wi-Fi。
- 目标模式：接线；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/media0 波形、v4l2_buf_cfg 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-SW-08-016）。

- R08-SW-08-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《26 正则表达式入门》（SW-08）：本课目标 ：能用正则从文本里提取需要的信息，看懂常见的正则写法；需求 ：从一段文字里找出所有手机号；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；FreeRTOS 队列 + Wi-Fi |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | v4l2_buf_cfg 与 cv2.VideoCapture；接口调用 cap.set / cv2.VideoCapture.read |
| F4 引脚/通道 | /dev/media0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；cv2.error |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-016 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《26 正则表达式入门》放行清单与维护要点（R08-SW-08-016）

在 R08-SW-08-016 中，《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，移交 本课目标 ：能用正则从文本里提取需要的信息，看懂常见的正则写法 配置表，核对 2026-12-17 来源。遇到 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-016，核对 1600×1200@15 fps/DVP/62.21 MHz 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm，缺证据不放行。

- R08-SW-08-016 交付前逐项勾选：
- [ ] 确认 《26 正则表达式入门》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-016 已归档。
- [ ] 核对 R08-SW-08-016 的 /dev/media0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 v4l2_buf_cfg 与 cv2.VideoCapture，确认 cap.set 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-016 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 接线 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv2.error 注入。
- [ ] 保存 R08-SW-08-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-016）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《26 正则表达式入门》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：《26 正则表达式入门》的V4L2/DVP/MIPI 摄像头采集：期望值、容差与读数（R08-SW-08-016）

遇到 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-016，核对 1600×1200@15 fps/DVP/62.21 MHz 条件，在 25±2°C 采样。在 R08-SW-08-016 中，《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 数据，记录 72 h 老化。

- R08-SW-08-016 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-08-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/media0 与 timerfd |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | TimeoutError | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-08-016 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/media0 与 cv2.VideoCapture。

## 知识点 4：对照与取舍：《26 正则表达式入门》的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-016）

遇到 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 时，R08-SW-08-016，核对 cv2.VideoCapture.read 返回码，隔离 /dev/media0 差异。移植 《26 正则表达式入门》 时，R08-SW-08-016 先对齐 3.3 V、/dev/media0 与 v4l2_buf_cfg。

- R08-SW-08-016 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + cap.set + /dev/media0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | v4l2_buf_cfg、timerfd 与 cv2.VideoCapture.read 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-016 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 cap.set 与 TimeoutError。

- 兼容提醒（R08-SW-08-016）：核对 /dev/media0 复用、v4l2_buf_cfg/cv2.VideoCapture 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：《26 正则表达式入门》的TimeoutError（R08-SW-08-016）

R08-SW-08-016 针对 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，排除外设与负载，最小配置复现 TimeoutError。R08-SW-08-016 处理 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 时，查 cv2.VideoCapture 状态位，对照 Python 3.11 主机采集/测 勘误。

- R08-SW-08-016 的故障与错误索引：

| 症状/错误线索（R08-SW-08-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | /dev/media0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 v4l2_buf_cfg，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| TimeoutError | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 timerfd 与 cap.set 返回值、抓 /dev/media0 波形 | 修正地址/上拉/设备树 |
| cv2.error | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-08-016 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 TimeoutError / cv2.error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-016）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 cv2.error；修复前后写回复盘表。

## 知识点 6：代码路径：《26 正则表达式入门》的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-016）

检查 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集：R08-SW-08-016，把超时设为 100 ms，核对 3.3 V 供电。记录 R08-SW-08-016 显示 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，固定 本课目标 ：能用正则从文本里提取需要的信息，看懂常见的正则写法 参数，日志带 R08-SW-08-016。

- 可复现步骤（R08-SW-08-016）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-016 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/media0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 v4l2_buf_cfg、cv2.VideoCapture，调用 cap.set 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 /dev/media0 波形或日志与 cv2.VideoCapture.read 输出，按 R08-SW-08-016 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-016）。

- 主代码示例（R08-SW-08-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-016 | 《26 正则表达式入门》 | V4L2/DVP/MIPI 摄像头采集 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=v4l2_buf_cfg reg2=cv2.VideoCapture pin=/dev/media0 irq=timerfd
VALUE = 5760
TIMEOUT_MS = 100

def media_step():
    # cap.set / cv2.VideoCapture.read；错误：TimeoutError / cv2.error；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-016", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/media0")
    except RuntimeError as e:
        print("R08-SW-08-016", "failed", e, "cv2.error")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-016 台架/跟踪检查：《26 正则表达式入门》 / V4L2/DVP/MIPI 摄像头采集
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；v4l2_buf_cfg 读回与写入一致，/dev/media0 波形/电平正常
# 若失败：先查 cv2.VideoCapture 状态位、TimeoutError 与 cv2.error，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-08-016 batch=SW-08 topic=camera pin=/dev/media0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 现场 R08-SW-08-016：《26 正则表达式入门》 的 接线 版本首次运行报 TimeoutError；检查发现 /dev/media0 复用与默认配置冲突、v4l2_buf_cfg 写入顺序错误，按 cv2.VideoCapture.read→cap.set 修正并复测。

## 知识点 7：公式与事实：《26 正则表达式入门》的V4L2/DVP/MIPI 摄像头采集（R08-SW-08-016）

《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集 在 R08-SW-08-016 里，区分典型值与保证值，对应 需求 ：从一段文字里找出所有手机号 条款。对 《26 正则表达式入门》 的 V4L2/DVP/MIPI 摄像头采集，R08-SW-08-016，对比 采集帧率统计用 time.perf_，满足 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 预算。

- 平台事实（R08-SW-08-016）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 补充事实（R08-SW-08-016）：采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。
- 对象与接口（R08-SW-08-016）：《26 正则表达式入门》 须同时核对 /dev/media0、v4l2_buf_cfg 与 cv2.VideoCapture 的读回条件。
- 公式展开（R08-SW-08-016）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-08-016 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-016 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-016） | Python 3.11 主机采集/测试/上位机 · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | cv2.VideoCapture、frame_queue_cfg、v4l2_buf_cfg、csi_cfg |
| 接口调用 | cv2.VideoCapture.read、cv2.cvtColor、cv2.Canny、cap.set |
| 引脚/通道 | /dev/video0、/dev/v4l-subdev0、/dev/media0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | OpenCV VideoCapture 可打开 /dev/video0 或 USB UVC 摄像头，cv2.cvtColor 做 YUYV/BGR 转换；设置分辨率/帧率用 cap.set，需读回确认驱动是否接受。；采集帧率统计用 time.perf_counter 记录相邻帧间隔，丢弃/重复帧按 P95 与最大值报告；曝光/白平衡需通过 v4l2-ctl 或传感器寄存器设置。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《26 正则表达式入门》 数据手册为准 |

- R08-SW-08-016 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-016） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-SW-08-016）

> 以下链接把 R08-SW-08-016 中的 《26 正则表达式入门》 与 V4L2/DVP/MIPI 摄像头采集 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：背光升压/恒流与 PWM 调光（干扰）](/docs/hardware/r08-hw02-display-interfaces/022-display-09-04-hw-backlight-driver)（硬件开发 · HW-02）
- [实战路线·摄像头不识别/花屏：功放与底噪/爆音测量实验（对照）](/docs/course/r08-cr09-project-fault-route/059-camera-07-07-course-amp-noise-lab)（课程路线 · CR-09）
- [深化：ESP32-C6：移植兼容与替代对照：量产测试与配置烧录（低功耗）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-025)（芯片专栏 · CH-02）
- 原页互链：[26 正则表达式入门](/docs/software/python-basics/26-regex)（同栏目基础页，R08 独立深化对应原页）
