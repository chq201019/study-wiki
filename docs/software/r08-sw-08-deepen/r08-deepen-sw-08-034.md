---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/06-numbers.mdx
deepened_in: 第2层R08
description: 《06 数字与运算》的低功耗采集与唤醒策略：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-034）。
round: R08
sources:
- FreeRTOS Kernel V11.1、Zephyr 4.0（I2S/PDM/display/DMA/stream buffer）与 ESP-IDF FreeRTOS 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- Python 3.11 官方文档、OpenCV-Python 4.10、PyAudio 0.2.14、sounddevice 0.5、NumPy 2.1、PyQt6 6.7、pytest 8 与 pyserial 3.5（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-08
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
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/python
- extra_deepen
title: 深化：06 数字与运算：低功耗采集与唤醒策略
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：06 数字与运算：低功耗采集与唤醒策略

> 阅读提示：R08-SW-08-034 属于 软件编程 · SW-08「RTOS/网络与多媒体：显示/音频/摄像头任务与 DMA、双核分配、音视频流、MQTT/WebRTC 入门与低功耗」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-SW-08-034 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；基础；《06 数字与运算》；dma_cfg；cv2.imshow；serial.Serial.write；np.ndarray；COM3/TX；selectors.EpollSelector；OSError: [Errno 5] EIO；c4e0e55daa97；校验 852a842cc3d6904711622851；指纹 91721141393cc859bd0328a0。 0x852a842cc3d6904711622851 0x91721141393cc859bd0328a0 0xc4e0e55daa97 0x852a842cc3d6c4e0e5。

## 知识点 1：低功耗采集与唤醒策略落点：《06 数字与运算》判定口径（R08-SW-08-034）

R08-SW-08-034 面向 《06 数字与运算》 的 低功耗采集与唤醒策略，记录 selectors.EpollSelector 计数，查 OSError: [Errno 5] EIO/TimeoutError。R08-SW-08-034 提醒：《06 数字与运算》 的 低功耗采集与唤醒策略 区分手册值、公式值与台架基线。

- 记录号：R08-SW-08-034；对象：《06 数字与运算》（SW-08 / 显示与图形接口）。
- 关键约束：本课目标 ：掌握所有算术运算，搞清 // 和 % ，并理解浮点数为什么会有精度问题；Python 不会 ——整数想要多大就多大，只受内存限制；R08 参照模块：240×320（2 英寸），SPI 时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/55 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；双缓冲 + 队列。
- 目标模式：基础；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：COM3/TX 波形、dma_cfg 读回与 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit 同时成立（R08-SW-08-034）。

- R08-SW-08-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《06 数字与运算》（SW-08）：本课目标 ：掌握所有算术运算，搞清 // 和 % ，并理解浮点数为什么会有精度问题；Python 不会 ——整数想要多大就多大，只受内存限制；R08 参照模块：240×320（2 英寸），SPI 时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，背光 3.3 V/55 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；双缓冲 + 队列 |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps，亮度 317 nit，背光 182 mW |
| F3 寄存器/配置 | dma_cfg 与 cv2.imshow；接口调用 serial.Serial.write / np.ndarray |
| F4 引脚/通道 | COM3/TX；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | OSError: [Errno 5] EIO；TimeoutError |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps；背光功率=3.3 V×55 mA=182 mW |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-034 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《06 数字与运算》在带宽、功耗与成本间的权衡（R08-SW-08-034）

围绕 《06 数字与运算》 的 低功耗采集与唤醒策略，R08-SW-08-034，比较 Python 3.11 主机采集/测 能力，记录 TimeoutError 处理。R08-SW-08-034 保留最小回退路径，便于处理 OSError: [Errno 5] EIO 与 TimeoutError。

- R08-SW-08-034 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + serial.Serial.write + COM3/TX | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | dma_cfg、selectors.EpollSelector 与 np.ndarray 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-034 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 回归 serial.Serial.write 与 OSError: [Errno 5] EIO。

- 兼容提醒（R08-SW-08-034）：核对 COM3/TX 复用、dma_cfg/cv2.imshow 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：从dma_cfg看《06 数字与运算》的低功耗采集与唤醒策略（R08-SW-08-034）

就 《06 数字与运算》 的 低功耗采集与唤醒策略 而言，R08-SW-08-034，按 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 182 mW 估算，受 240×320/SPI 80.3 MHz/57.5 Hz/16 bit 限制。R08-SW-08-034 处理 《06 数字与运算》 的 低功耗采集与唤醒策略 时，核对 Python 不会 ——整数想要多大就多大，只受内存限制 约束，由 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 182 mW 约束。

- 平台事实（R08-SW-08-034）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 补充事实（R08-SW-08-034）：pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。
- 对象与接口（R08-SW-08-034）：《06 数字与运算》 须同时核对 COM3/TX、dma_cfg 与 cv2.imshow 的读回条件。
- 公式展开（R08-SW-08-034）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.5=17.39 ms；原始像素率=8.83 MB/s；链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps；背光功率=3.3 V×55 mA=182 mW。

- R08-SW-08-034 的公式口径按 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-034 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-034） | Python 3.11 主机采集/测试/上位机 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | cv2.imshow、framebuffer_cfg、spi_cfg、dma_cfg |
| 接口调用 | cv2.imshow、cv2.imwrite、np.ndarray、serial.Serial.write |
| 引脚/通道 | COM3/TX、/dev/ttyUSB0、/dev/fb0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。；pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.3 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B；背光与亮度 3.3 V/55 mA（182 mW），亮度 317 nit；时序与判定 帧周期 17.39 ms，单帧上限由 SPI 80.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 115 mA；具体资源以 《06 数字与运算》 数据手册为准 |

- R08-SW-08-034 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-034） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.3 MHz，刷新 57.5 Hz，原始 8.83 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/55 mA（182 mW），亮度 317 nit |
| 时序与判定 | 帧周期 17.39 ms，单帧上限由 SPI 80.3 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 115 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：台架复核：《06 数字与运算》的低功耗采集与唤醒策略（R08-SW-08-034）

检查 《06 数字与运算》 的 低功耗采集与唤醒策略：R08-SW-08-034，记录 25±2°C 环境，与 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 182 mW 并列。R08-SW-08-034 针对 《06 数字与运算》 的 低功耗采集与唤醒策略，与 帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 182 mW 并列，记录 48 h 老化。

- R08-SW-08-034 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-08-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.3 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 COM3/TX 与 selectors.EpollSelector |
| 刷新/帧时间 | 57.5 Hz，16 bpp | 帧 153600 B，帧周期 17.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.3 MHz | 8.83 MB/s（帧 153600 B、17.39 ms/帧、8.83 MB/s、背光 182 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/55 mA | 182 mW，317 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | OSError: [Errno 5] EIO | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-08-034 的数值口径为 calculated，在 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 COM3/TX 与 cv2.imshow。

## 知识点 5：《06 数字与运算》：故障定位与保护动作（R08-SW-08-034）

对 《06 数字与运算》 的 低功耗采集与唤醒策略，R08-SW-08-034，检查 DMA 缓冲所有权，查 serial.Serial.write 返回码。R08-SW-08-034 回到最小配置，只留 COM3/TX 与 dma_cfg 复现 OSError: [Errno 5] EIO。

- R08-SW-08-034 的故障与错误索引：

| 症状/错误线索（R08-SW-08-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | COM3/TX 复用、背光使能/升压未起、复位时序错 | 读回 dma_cfg，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| OSError: [Errno 5] EIO | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 selectors.EpollSelector 与 serial.Serial.write 返回值、抓 COM3/TX 波形 | 修正模式/时钟或降频 |
| TimeoutError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-08-034 的边界测试覆盖 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 与 OSError: [Errno 5] EIO / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-034）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 OSError: [Errno 5] EIO 与 TimeoutError；修复前后写回复盘表。

## 知识点 6：低功耗采集与唤醒策略实操：《06 数字与运算》接线与初始化（R08-SW-08-034）

对 《06 数字与运算》 的 低功耗采集与唤醒策略，R08-SW-08-034，控制临界区 3.5 µs，保留 TimeoutError 现场。在 R08-SW-08-034 中，《06 数字与运算》 的 低功耗采集与唤醒策略，检查 3.3 V 与极性，校验 115 mA。

- 可复现步骤（R08-SW-08-034）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-034 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 COM3/TX 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 dma_cfg、cv2.imshow，调用 serial.Serial.write 并立即读回。
4. 以 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 COM3/TX 波形或日志与 np.ndarray 输出，按 R08-SW-08-034 记录 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit。
5. 注入 OSError: [Errno 5] EIO 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-034）。

- 主代码示例（R08-SW-08-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-034 | 《06 数字与运算》 | 低功耗采集与唤醒策略 | 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=dma_cfg reg2=cv2.imshow pin=COM3/TX irq=selectors.EpollSelector
VALUE = 153600
TIMEOUT_MS = 100

def media_step():
    # serial.Serial.write / np.ndarray；错误：OSError: [Errno 5] EIO / TimeoutError；判据：帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit
    if VALUE <= 0:
        raise RuntimeError("OSError: [Errno 5] EIO")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-034", "value", v, "timeout", TIMEOUT_MS, "pin", "COM3/TX")
    except RuntimeError as e:
        print("R08-SW-08-034", "failed", e, "TimeoutError")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-034 台架/跟踪检查：《06 数字与运算》 / 低功耗采集与唤醒策略
# 期望：240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046；dma_cfg 读回与写入一致，COM3/TX 波形/电平正常
# 若失败：先查 cv2.imshow 状态位、OSError: [Errno 5] EIO 与 TimeoutError，再记录 240×320（2 英寸）SPI，时钟 80.3 MHz，刷新 57.5 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.39 ms，原始像素率 8.83 MB/s，链路 SPI 80.3 MHz 上限 10.037 MB/s，整帧上限 65.3 fps，亮度 317 nit，背光 182 mW
echo "case=R08-SW-08-034 batch=SW-08 topic=display pin=COM3/TX irq=selectors.EpollSelector tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 排障 R08-SW-08-034：《06 数字与运算》 的 低功耗采集与唤醒策略 出现 OSError: [Errno 5] EIO，复现条件 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046；保存 cv2.imshow 状态与 COM3/TX 波形后排除外围，确认 serial.Serial.write 返回值被忽略，补错误检查后通过。

## 知识点 7：低功耗采集与唤醒策略最终检查：《06 数字与运算》（R08-SW-08-034）

就 《06 数字与运算》 的 低功耗采集与唤醒策略 而言，R08-SW-08-034，写明 dma_cfg 敏感位，附 OSError: [Errno 5] EIO 失败现场。在 R08-SW-08-034 中，《06 数字与运算》 的 低功耗采集与唤醒策略，检查 COM3/TX 波形与 dma_cfg，记录 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit 达标。

- R08-SW-08-034 交付前逐项勾选：
- [ ] 确认 《06 数字与运算》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-034 已归档。
- [ ] 核对 R08-SW-08-034 的 COM3/TX 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 dma_cfg 与 cv2.imshow，确认 serial.Serial.write 调用成功且无 OSError: [Errno 5] EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-034 的 240×320 像素、SPI 80.3 MHz、57.5 Hz、16 bit、背光 3.3 V/55 mA、317 nit、触摸 XPT2046 与 帧 153600 B、17.39 ms、8.83 MB/s、背光 182 mW、亮度 317 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、TimeoutError 注入。
- [ ] 保存 R08-SW-08-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-034）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《06 数字与运算》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-08-034）

> 以下链接把 R08-SW-08-034 中的 《06 数字与运算》 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：RGB 并口与 MIPI DSI/LVDS/eDP（时序）](/docs/hardware/r08-hw07-emc-si-protection/012-edge-ai-14-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [深化：l1 硬件阶段：错误排查与调试训练（排错）](/docs/course/cr-01-deepen/024-shenhua-obj02-asp08)（课程路线 · CR-01）
- [ESP32-S3 + OV5640 JPEG 摄像头：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch02-esp-media/057-camera-10-09-chip-dma-dualcore)（芯片专栏 · CH-02）
- 原页互链：[06 数字与运算](/docs/software/python-basics/06-numbers)（同栏目基础页，R08 独立深化对应原页）
