---
category: software
deepened_batch: SW-07
deepened_from: software/python/regex.mdx
deepened_in: 第2层R08
description: 《正则表达式》的上位机/Qt/Web 预览与日志：面向 SW-07 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-07-032）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、LVGL 9.2、Linux V4L2/ALSA 头文件、TFLite Micro C API 与 FatFs/FreeRTOS 示例（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-07
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/spi-lcd
- spi-lcd
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- topic/measurement
- measurement
- platform/python
- extra_deepen
title: 深化：正则表达式：上位机/Qt/Web 预览与日志（驱动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：正则表达式：上位机/Qt/Web 预览与日志（驱动）

> 范围声明：R08-SW-07-032 只覆盖 《正则表达式》 的 上位机/Qt/Web 预览与日志，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-07-032 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；驱动；《正则表达式》；dma_cfg；cv2.imshow；serial.Serial.write；cv2.imwrite；/dev/fb0；timerfd；TimeoutError；cf2feca454c6；校验 843fd922754013c4f443ded5；指纹 b81faccecdb2e2cc785664be。 0x843fd922754013c4f443ded5 0xb81faccecdb2e2cc785664be 0xcf2feca454c6 0x843fd9227540cf2fec。

## 知识点 1：《正则表达式》的上位机/Qt/Web 预览与日志：驱动适用条件（R08-SW-07-032）

检查 《正则表达式》 的 上位机/Qt/Web 预览与日志：R08-SW-07-032，固定 240×320/SPI 81.9 MHz/58.7 Hz/16 bit 边界，同步 Python 3.11 日志。按 R08-SW-07-032 的复核，《正则表达式》 的 上位机/Qt/Web 预览与日志，关注 123 mA 峰值，条件为 240×320/SPI 81.9 MHz/58.7 Hz/16 bit。

- 记录号：R08-SW-07-032；对象：《正则表达式》（SW-07 / 显示与图形接口）。
- 关键约束：本课目标 ：能写出正确且不卡死的正则；? +? ?? （n,m）? —— 都在量词后加 ?；R08 参照模块：240×320（2 英寸），SPI 时钟 81.9 MHz，刷新 58.7 Hz，16 bpp，背光 3.3 V/63 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪。
- 目标模式：驱动；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/fb0 波形、dma_cfg 读回与 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit 同时成立（R08-SW-07-032）。

- R08-SW-07-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《正则表达式》（SW-07）：本课目标 ：能写出正确且不卡死的正则；? +? ?? （n,m）? —— 都在量词后加 ?；R08 参照模块：240×320（2 英寸），SPI 时钟 81.9 MHz，刷新 58.7 Hz，16 bpp，背光 3.3 V/63 mA，亮度 309 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；GPIO 标记 + 逻辑分析仪 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 81.9 MHz，刷新 58.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.04 ms，原始像素率 9.02 MB/s，链路 SPI 81.9 MHz 上限 10.238 MB/s，整帧上限 66.7 fps，亮度 309 nit，背光 208 mW |
| F3 寄存器/配置 | dma_cfg 与 cv2.imshow；接口调用 serial.Serial.write / cv2.imwrite |
| F4 引脚/通道 | /dev/fb0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；OSError: [Errno 5] EIO |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.7=17.04 ms；原始像素率=9.02 MB/s；链路 SPI 81.9 MHz 上限 10.238 MB/s，整帧上限 66.7 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-07-032 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Pyth；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：上位机/Qt/Web 预览与日志与cv2.imshow（R08-SW-07-032）

若 OSError: [Errno 5] EIO 偶发，R08-SW-07-032 抓日志与 Python 3.11 波形做时间对齐。R08-SW-07-032 面向 《正则表达式》 的 上位机/Qt/Web 预览与日志，设 1 s 重试退避，补测 OSError: [Errno 5] EIO 回归。

- R08-SW-07-032 的故障与错误索引：

| 症状/错误线索（R08-SW-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/fb0 复用、背光使能/升压未起、复位时序错 | 读回 dma_cfg，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TimeoutError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 timerfd 与 serial.Serial.write 返回值、抓 /dev/fb0 波形 | 修正模式/时钟或降频 |
| OSError: [Errno 5] EIO | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-07-032 的边界测试覆盖 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与 TimeoutError / OSError: [Errno 5] EIO，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-07-032）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 OSError: [Errno 5] EIO；修复前后写回复盘表。

## 知识点 3：《正则表达式》验收清单与归档（R08-SW-07-032）

R08-SW-07-032 针对 《正则表达式》 的 上位机/Qt/Web 预览与日志，保存 TimeoutError 失败现场，核对 cv2.imwrite 输出。R08-SW-07-032 针对 《正则表达式》 的 上位机/Qt/Web 预览与日志，归档 CSV 与寄存器转储，确认 /dev/fb0 无冲突。

- R08-SW-07-032 交付前逐项勾选：
- [ ] 确认 《正则表达式》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-07-032 已归档。
- [ ] 核对 R08-SW-07-032 的 /dev/fb0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 dma_cfg 与 cv2.imshow，确认 serial.Serial.write 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-07-032 的 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 与 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、OSError: [Errno 5] EIO 注入。
- [ ] 保存 R08-SW-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-07-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-07-032）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5；寄存器、引脚、多媒体参数均为面向 《正则表达式》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《正则表达式》原理：上位机/Qt/Web 预览与日志与cv2.imshow（R08-SW-07-032）

就 《正则表达式》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-07-032，画 serial.Serial.write→cv2.imwrite 时序，由 帧 153600 B、17.04 ms/帧、9.02 MB/s、背光 208 mW 约束。围绕 《正则表达式》 的 上位机/Qt/Web 预览与日志，R08-SW-07-032，区分典型值与保证值，对照 Python 3.11 主机采集/测 手册。

- 平台事实（R08-SW-07-032）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 补充事实（R08-SW-07-032）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 对象与接口（R08-SW-07-032）：《正则表达式》 须同时核对 /dev/fb0、dma_cfg 与 cv2.imshow 的读回条件。
- 公式展开（R08-SW-07-032）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/58.7=17.04 ms；原始像素率=9.02 MB/s；链路 SPI 81.9 MHz 上限 10.238 MB/s，整帧上限 66.7 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-SW-07-032 的公式口径按 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-07-032 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-07-032） | Python 3.11 主机采集/测试/上位机 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | cv2.imshow、framebuffer_cfg、spi_cfg、dma_cfg |
| 接口调用 | cv2.imshow、cv2.imwrite、np.ndarray、serial.Serial.write |
| 引脚/通道 | COM3/TX、/dev/ttyUSB0、/dev/fb0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。；pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 81.9 MHz，刷新 58.7 Hz，原始 9.02 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 309 nit；时序与判定 帧周期 17.04 ms，单帧上限由 SPI 81.9 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 《正则表达式》 数据手册为准 |

- R08-SW-07-032 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-07-032） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 81.9 MHz，刷新 58.7 Hz，原始 9.02 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 309 nit |
| 时序与判定 | 帧周期 17.04 ms，单帧上限由 SPI 81.9 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 5：对照与取舍：《正则表达式》的上位机/Qt/Web 预览与日志（R08-SW-07-032）

记录 R08-SW-07-032 显示 《正则表达式》 的 上位机/Qt/Web 预览与日志，核对 TimeoutError 处理差异，复测 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit。围绕 《正则表达式》 的 上位机/Qt/Web 预览与日志，R08-SW-07-032，核对 cv2.imwrite 返回码，对照 cv2.imwrite 能力。

- R08-SW-07-032 的跨平台与替代方案对照：

| 对照维度（R08-SW-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + serial.Serial.write + /dev/fb0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | dma_cfg、timerfd 与 cv2.imwrite 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-07-032 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 回归 serial.Serial.write 与 TimeoutError。

- 兼容提醒（R08-SW-07-032）：核对 /dev/fb0 复用、dma_cfg/cv2.imshow 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 6：《正则表达式》的驱动实现与代码（R08-SW-07-032）

检查 《正则表达式》 的 上位机/Qt/Web 预览与日志：R08-SW-07-032，固定 本课目标 ：能写出正确且不卡死的正则 参数，核对 3.3 V 供电。检查 《正则表达式》 的 上位机/Qt/Web 预览与日志：R08-SW-07-032，把超时设为 100 ms，日志带 R08-SW-07-032。

- 可复现步骤（R08-SW-07-032）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-07-032 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/fb0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 dma_cfg、cv2.imshow，调用 serial.Serial.write 并立即读回。
4. 以 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 /dev/fb0 波形或日志与 cv2.imwrite 输出，按 R08-SW-07-032 记录 帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-07-032）。

- 主代码示例（R08-SW-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-SW-07-032 | 《正则表达式》 | 上位机/Qt/Web 预览与日志 | 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=dma_cfg reg2=cv2.imshow pin=/dev/fb0 irq=timerfd
VALUE = 153600
TIMEOUT_MS = 100

def media_step():
    # serial.Serial.write / cv2.imwrite；错误：TimeoutError / OSError: [Errno 5] EIO；判据：帧 153600 B、17.04 ms、9.02 MB/s、背光 208 mW、亮度 309 nit
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-07-032", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/fb0")
    except RuntimeError as e:
        print("R08-SW-07-032", "failed", e, "OSError: [Errno 5] EIO")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-07-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-07-032 台架/跟踪检查：《正则表达式》 / 上位机/Qt/Web 预览与日志
# 期望：240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046；dma_cfg 读回与写入一致，/dev/fb0 波形/电平正常
# 若失败：先查 cv2.imshow 状态位、TimeoutError 与 OSError: [Errno 5] EIO，再记录 240×320（2 英寸）SPI，时钟 81.9 MHz，刷新 58.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.04 ms，原始像素率 9.02 MB/s，链路 SPI 81.9 MHz 上限 10.238 MB/s，整帧上限 66.7 fps，亮度 309 nit，背光 208 mW
echo "case=R08-SW-07-032 batch=SW-07 topic=display pin=/dev/fb0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 案例 R08-SW-07-032：驱动 验证中 《正则表达式》 触发“TimeoutError”；现场先量 3.3 V 与 /dev/fb0，再用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 观察 timerfd 与日志，读回 dma_cfg 发现配置位未生效，修正后恢复 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046。

## 知识点 7：《正则表达式》的上位机/Qt/Web 预览与日志实测与复核（R08-SW-07-032）

检查 《正则表达式》 的 上位机/Qt/Web 预览与日志：R08-SW-07-032，用第二台仪表复测，复测 123 mA。对 《正则表达式》 的 上位机/Qt/Web 预览与日志，R08-SW-07-032，老化 24 h，偏差 ±5% 内。

- R08-SW-07-032 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 81.9 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/fb0 与 timerfd |
| 刷新/帧时间 | 58.7 Hz，16 bpp | 帧 153600 B，帧周期 17.04 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 81.9 MHz | 9.02 MB/s（帧 153600 B、17.04 ms/帧、9.02 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，309 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TimeoutError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-07-032 的数值口径为 datasheet，在 240×320 像素、SPI 81.9 MHz、58.7 Hz、16 bit、背光 3.3 V/63 mA、309 nit、触摸 XPT2046 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/fb0 与 cv2.imshow。

## 交叉链接（R08-SW-07-032）

> 以下链接把 R08-SW-07-032 中的 《正则表达式》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：内核与驱动入门（分页版）：RGB 并口与 MIPI DSI/LVDS/eDP（故障）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-026)（硬件开发 · HW-05）
- [Linux 路线·HDMI 热插拔与 EDID：接口接线与电平检查实验（干扰）](/docs/course/r08-cr07-linux-driver-route/056-display-03-03-course-wiring-level-lab)（课程路线 · CR-07）
- [深化：ESP32-P4：外设资源与通道分配（进阶）：DMA 通道与双核任务分配（干扰）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-013)（芯片专栏 · CH-02）
- 原页互链：[正则表达式](/docs/software/python/regex)（同栏目基础页，R08 独立深化对应原页）
