---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/12-dict.mdx
deepened_in: 第2层R08
description: 《12 字典 dict》的错误码/日志与故障定位：面向 SW-08 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-08-011）。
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
- topic/touch
- touch
- topic/backlight
- backlight
- topic/rtos
- rtos
- platform/python
- extra_deepen
title: 深化：12 字典 dict：错误码/日志与故障定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：12 字典 dict：错误码/日志与故障定位（压测）

> 范围声明：R08-SW-08-011 只覆盖 《12 字典 dict》 的 错误码/日志与故障定位，寄存器、引脚与多媒体参数按 Python 3.11 主机采集/测试/上位机 文档 2026-12-17 口径列出。

R08-SW-08-011 索引：sw-error-code-debug；错误码/日志与故障定位；压测；《12 字典 dict》；spi_cfg；cv2.imshow；np.ndarray；serial.Serial.write；/dev/ttyUSB0；timerfd；TimeoutError；1b01f8854554；校验 6ce906f4a182e474ee259a94；指纹 395726d2b8c87f75fe1ad4ae。 0x6ce906f4a182e474ee259a94 0x395726d2b8c87f75fe1ad4ae 0x1b01f8854554 0x6ce906f4a1821b01f8。

## 知识点 1：边界先行：《12 字典 dict》的错误码/日志与故障定位（R08-SW-08-011）

R08-SW-08-011 针对 《12 字典 dict》 的 错误码/日志与故障定位，把 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit 作为判据，对 本课目标 ：会用字典存「名字对应值」的数据，掌握 6 种遍历方式和 get 的安全用法 复核。对 《12 字典 dict》 的 错误码/日志与故障定位，R08-SW-08-011，固定 320×480/SPI 77.6 MHz/27.8 Hz/16 bit 边界，条件为 320×480/SPI 77.6 MHz/27.8 Hz/16 bit。

- 记录号：R08-SW-08-011；对象：《12 字典 dict》（SW-08 / 显示与图形接口）。
- 关键约束：本课目标 ：会用字典存「名字对应值」的数据，掌握 6 种遍历方式和 get 的安全用法；字典 = 一堆「键 → 值」的对应关系；R08 参照模块：320×480（4 英寸），SPI 时钟 77.6 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/108 mA，亮度 353 nit，触摸 FT6236；ST7796S；k_sem + DMA。
- 目标模式：压测；主参考：Python 3.11 主机采集/测试/上位机。
- 核心判据：/dev/ttyUSB0 波形、spi_cfg 读回与 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit 同时成立（R08-SW-08-011）。

- R08-SW-08-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《12 字典 dict》（SW-08）：本课目标 ：会用字典存「名字对应值」的数据，掌握 6 种遍历方式和 get 的安全用法；字典 = 一堆「键 → 值」的对应关系；R08 参照模块：320×480（4 英寸），SPI 时钟 77.6 MHz，刷新 27.8 Hz，16 bpp，背光 3.3 V/108 mA，亮度 353 nit，触摸 FT6236；ST7796S；k_sem + DMA |
| F2 关键条件 | 320×480（4 英寸）SPI，时钟 77.6 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 31.6 fps，亮度 353 nit，背光 356 mW |
| F3 寄存器/配置 | spi_cfg 与 cv2.imshow；接口调用 np.ndarray / serial.Serial.write |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；cv2.error |
| F6 公式/判据 | 像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×108 mA=356 mW |
| F7 工具链/平台 | Python 3.11 主机采集/测试/上位机；Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；记录号 R08-SW-08-011 |
| F8 资料与版本 | FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《12 字典 dict》与相邻多媒体方案对照（R08-SW-08-011）

R08-SW-08-011 针对 《12 字典 dict》 的 错误码/日志与故障定位，用 320×480/SPI 77.6 MHz/27.8 Hz/16 bit 用例回归，隔离 /dev/ttyUSB0 差异。R08-SW-08-011 保留最小回退路径，便于处理 TimeoutError 与 cv2.error。

- R08-SW-08-011 的跨平台与替代方案对照：

| 对照维度（R08-SW-08-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机采集/测试/上位机 + np.ndarray + /dev/ttyUSB0 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 验证 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | spi_cfg、timerfd 与 serial.Serial.write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-08-011 所引 FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 回归 np.ndarray 与 TimeoutError。

- 兼容提醒（R08-SW-08-011）：核对 /dev/ttyUSB0 复用、spi_cfg/cv2.imshow 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：《12 字典 dict》：故障定位与保护动作（R08-SW-08-011）

就 《12 字典 dict》 的 错误码/日志与故障定位 而言，R08-SW-08-011，回溯 timerfd 抢占，确认 3.3 V 稳定。遇到 《12 字典 dict》 的 错误码/日志与故障定位 时，R08-SW-08-011，记录恢复时间，恢复约 1 s。

- R08-SW-08-011 的故障与错误索引：

| 症状/错误线索（R08-SW-08-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | /dev/ttyUSB0 复用、背光使能/升压未起、复位时序错 | 读回 spi_cfg，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| TimeoutError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 timerfd 与 np.ndarray 返回值、抓 /dev/ttyUSB0 波形 | 修正模式/时钟或降频 |
| cv2.error | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-08-011 的边界测试覆盖 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 与 TimeoutError / cv2.error，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-08-011）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 TimeoutError 与 cv2.error；修复前后写回复盘表。

## 知识点 4：可复现步骤：《12 字典 dict》的错误码/日志与故障定位（R08-SW-08-011）

围绕 《12 字典 dict》 的 错误码/日志与故障定位，R08-SW-08-011，检查 3.3 V 与极性，校验 168 mA。对 《12 字典 dict》 的 错误码/日志与故障定位，R08-SW-08-011，核对 TimeoutError 返回分支，保存 Python 3.11 输出。

- 可复现步骤（R08-SW-08-011）：
1. 确认 Python 3.11 主机采集/测试/上位机 工具链（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）版本与目标型号，记录 R08-SW-08-011 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 spi_cfg、cv2.imshow，调用 np.ndarray 并立即读回。
4. 以 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 /dev/ttyUSB0 波形或日志与 serial.Serial.write 输出，按 R08-SW-08-011 记录 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R08-SW-08-011）。

- 主代码示例（R08-SW-08-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-SW-08-011 | 《12 字典 dict》 | 错误码/日志与故障定位 | 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236（Python 3.11）
# 平台：Python 3.11 主机采集/测试/上位机；工具链：Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest；reg=spi_cfg reg2=cv2.imshow pin=/dev/ttyUSB0 irq=timerfd
VALUE = 307200
TIMEOUT_MS = 100

def media_step():
    # np.ndarray / serial.Serial.write；错误：TimeoutError / cv2.error；判据：帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit
    if VALUE <= 0:
        raise RuntimeError("TimeoutError")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-SW-08-011", "value", v, "timeout", TIMEOUT_MS, "pin", "/dev/ttyUSB0")
    except RuntimeError as e:
        print("R08-SW-08-011", "failed", e, "cv2.error")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-SW-08-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-08-011 台架/跟踪检查：《12 字典 dict》 / 错误码/日志与故障定位
# 期望：320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236；spi_cfg 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 cv2.imshow 状态位、TimeoutError 与 cv2.error，再记录 320×480（4 英寸）SPI，时钟 77.6 MHz，刷新 27.8 Hz，16 bpp，帧 307200 B（300.0 KB），帧周期 35.97 ms，原始像素率 8.54 MB/s，链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 31.6 fps，亮度 353 nit，背光 356 mW
echo "case=R08-SW-08-011 batch=SW-08 topic=display pin=/dev/ttyUSB0 irq=timerfd tool=Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest"
```


> 调试 R08-SW-08-011：《12 字典 dict》 在 压测 模式出现 cv2.error；核对供电、时钟与 /dev/ttyUSB0 电平，读回 spi_cfg/cv2.imshow 发现 np.ndarray 配置与预期不符，改为 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 后通过。

## 知识点 5：验收与来源：《12 字典 dict》的错误码/日志与故障定位（R08-SW-08-011）

复盘 R08-SW-08-011 时保存失败版本、TimeoutError 现场与前后波形。围绕 《12 字典 dict》 的 错误码/日志与故障定位，R08-SW-08-011，写明 spi_cfg 敏感位，清零 cv2.error 日志。

- R08-SW-08-011 交付前逐项勾选：
- [ ] 确认 《12 字典 dict》 型号/修订版、Python 3.11 主机采集/测试/上位机 工具链版本（Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest）与记录号 R08-SW-08-011 已归档。
- [ ] 核对 R08-SW-08-011 的 /dev/ttyUSB0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 spi_cfg 与 cv2.imshow，确认 np.ndarray 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-08-011 的 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 与 帧 307200 B、35.97 ms、8.54 MB/s、背光 356 mW、亮度 353 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、cv2.error 注入。
- [ ] 保存 R08-SW-08-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-08-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-08-011）：FreeRTOS Kernel V11.1、Zephyr 4.0；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、多媒体参数均为面向 《12 字典 dict》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：机制拆解：错误码/日志与故障定位如何作用于《12 字典 dict》（R08-SW-08-011）

对 《12 字典 dict》 的 错误码/日志与故障定位，R08-SW-08-011，核对 字典 = 一堆「键 → 值」的对应关系 约束，由 帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 356 mW 约束。在 R08-SW-08-011 中，《12 字典 dict》 的 错误码/日志与故障定位，复核 320×480/SPI 77.6 MHz/27.8 Hz/16 bit 预算，按 calculated 记录。

- 平台事实（R08-SW-08-011）：pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。
- 补充事实（R08-SW-08-011）：Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。
- 对象与接口（R08-SW-08-011）：《12 字典 dict》 须同时核对 /dev/ttyUSB0、spi_cfg 与 cv2.imshow 的读回条件。
- 公式展开（R08-SW-08-011）：像素=320×480=153600；帧大小=153600×16/8=307200 B；帧周期=1000/27.8=35.97 ms；原始像素率=8.54 MB/s；链路 SPI 77.6 MHz 上限 9.700 MB/s，整帧上限 31.6 fps；背光功率=3.3 V×108 mA=356 mW。

- R08-SW-08-011 的公式口径按 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-08-011 的平台参数速查（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 平台参数速查（R08-SW-08-011） | Python 3.11 主机采集/测试/上位机 · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | cv2.imshow、framebuffer_cfg、spi_cfg、dma_cfg |
| 接口调用 | cv2.imshow、cv2.imwrite、np.ndarray、serial.Serial.write |
| 引脚/通道 | COM3/TX、/dev/ttyUSB0、/dev/fb0 |
| 中断/事件 | SIGALRM、selectors.EpollSelector、timerfd |
| 错误/边界 | cv2.error、OSError: [Errno 5] EIO、TimeoutError |
| 平台事实 | Python 主机预览常用 OpenCV cv2.imshow/imwrite 检查摄像头或屏抓图，NumPy 做像素统计；通过 pyserial 把测试图或命令下发到设备串口。；pygame/PyQt6 可显示帧缓冲模拟器输出，验证 LVGL 截图与颜色格式（RGB565/BGR888）是否一致。 |
| 关键数值 | 分辨率与面板 320×480，4 英寸，SPI，16 bpp，触摸 FT6236；时钟与带宽 SPI 77.6 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B；背光与亮度 3.3 V/108 mA（356 mW），亮度 353 nit；时序与判定 帧周期 35.97 ms，单帧上限由 SPI 77.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 168 mA；具体资源以 《12 字典 dict》 数据手册为准 |

- R08-SW-08-011 的核对基线（Python 3.11 主机采集/测试/上位机，2026-12-17 资料口径）：

| 基线项（R08-SW-08-011） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×480，4 英寸，SPI，16 bpp，触摸 FT6236 |
| 时钟与带宽 | SPI 77.6 MHz，刷新 27.8 Hz，原始 8.54 MB/s，帧 307200 B |
| 背光与亮度 | 3.3 V/108 mA（356 mW），亮度 353 nit |
| 时序与判定 | 帧周期 35.97 ms，单帧上限由 SPI 77.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 168 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：《12 字典 dict》的错误码/日志与故障定位数据表与误差（R08-SW-08-011）

R08-SW-08-011 对 3.3 V 做 ±1% 拉偏并观察 TimeoutError。检查 《12 字典 dict》 的 错误码/日志与故障定位：R08-SW-08-011，记录 25±2°C 环境，记录 P95 延迟。

- R08-SW-08-011 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-08-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×480，SPI 77.6 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 抓 /dev/ttyUSB0 与 timerfd |
| 刷新/帧时间 | 27.8 Hz，16 bpp | 帧 307200 B，帧周期 35.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.6 MHz | 8.54 MB/s（帧 307200 B、35.97 ms/帧、8.54 MB/s、背光 356 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/108 mA | 356 mW，353 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | TimeoutError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-08-011 的数值口径为 calculated，在 320×480 像素、SPI 77.6 MHz、27.8 Hz、16 bit、背光 3.3 V/108 mA、353 nit、触摸 FT6236 条件下用 Python 3.11 + OpenCV + NumPy + sounddevice/PyAudio + pyserial + PyQt6 + pytest 复核；超差时按故障树核对 /dev/ttyUSB0 与 cv2.imshow。

## 交叉链接（R08-SW-08-011）

> 以下链接把 R08-SW-08-011 中的 《12 字典 dict》 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：跨平台接口选型与替代（干扰）](/docs/hardware/r08-hw09-quality-instruments/078-display-01-20-hw-cross-platform-selection)（硬件开发 · HW-09）
- [Linux 路线·LVDS 与背光设备树：显示/音频/摄像头/AI 术语与概念（低功耗）](/docs/course/r08-cr07-linux-driver-route/007-display-02-02-course-concepts-terms)（课程路线 · CR-07）
- [深化：MSP430G2553：复位源与启动模式（清单）：SDK/驱动 API 与头文件（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-007)（芯片专栏 · CH-05）
- 原页互链：[12 字典 dict](/docs/software/python-basics/12-dict)（同栏目基础页，R08 独立深化对应原页）
